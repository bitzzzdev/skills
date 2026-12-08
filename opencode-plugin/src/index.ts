import { execFile } from "node:child_process"
import { readFile } from "node:fs/promises"
import { homedir } from "node:os"
import { dirname, resolve } from "node:path"
import { fileURLToPath } from "node:url"
import { promisify } from "node:util"
import { Plugin } from "@opencode/plugin"
import {
  buildUpdatePrompt,
  inspectRepository,
  interruptAndPrompt,
  isOutdated,
  isRepositoryStatus,
  isSessionRunning,
  isSkillsRepositoryRemote,
  notificationKey,
  parseIntervalSeconds,
  type RepositoryStatus,
} from "./core"

type PluginContext = import("@opencode/plugin").Plugin.Context

const execFileAsync = promisify(execFile)
const DEFAULT_REMOTE = "https://github.com/bitzzzdev/skills.git"
const DEFAULT_BRANCH = "dev"
const INTERNAL_MARKER = "[SHARED SKILLS UPDATE REQUIRED]"

async function runGit(cwd: string, args: readonly string[]): Promise<string> {
  const result = await execFileAsync("git", ["-C", cwd, ...args], {
    encoding: "utf8",
    timeout: 30_000,
    maxBuffer: 1024 * 1024,
    windowsHide: true,
  })
  return result.stdout.trim()
}

function expandPath(value: string): string {
  if (value === "~") return homedir()
  if (value.startsWith("~/")) return resolve(homedir(), value.slice(2))
  return resolve(value)
}

async function installedRepositoryPath(): Promise<string | undefined> {
  try {
    const pluginDirectory = resolve(dirname(fileURLToPath(import.meta.url)), "..")
    const configuredPath = (await readFile(resolve(pluginDirectory, ".agent-skills-repo"), "utf8")).trim()
    return configuredPath ? expandPath(configuredPath) : undefined
  } catch {
    return undefined
  }
}

async function findRepositoryPath(
  directory: string,
  configured: unknown,
): Promise<string | undefined> {
  if (typeof configured === "string" && configured.trim()) return expandPath(configured.trim())
  const environmentPath = process.env.AGENT_SKILLS_REPO
  if (environmentPath?.trim()) return expandPath(environmentPath.trim())
  const installedPath = await installedRepositoryPath()
  if (installedPath) return installedPath

  try {
    const root = await runGit(directory, ["rev-parse", "--show-toplevel"])
    const origin = await runGit(root, ["remote", "get-url", "origin"])
    if (isSkillsRepositoryRemote(origin)) return root
  } catch {
    return undefined
  }
  return undefined
}

async function listActiveSessions(ctx: PluginContext, directory: string) {
  const active = new Map<string, { id: string }>()
  let cursor: string | undefined

  for (let pageNumber = 0; pageNumber < 10; pageNumber += 1) {
    const page = cursor
      ? await ctx.session.list({ cursor, limit: 100 })
      : await ctx.session.list({ directory, archived: false, limit: 100 })
    for (const session of page.data) {
      if (isSessionRunning(session)) active.set(session.id, { id: session.id })
    }
    cursor = page.cursor?.next ?? undefined
    if (!cursor) break
  }

  return [...active.values()]
}

function storedNotificationKeys(value: unknown): string[] {
  return Array.isArray(value) && value.every((item) => typeof item === "string") ? value : []
}

export default Plugin.define({
  id: "agent-skills-sync",
  async setup(ctx) {
    const options = ctx.options as Record<string, unknown>
    const repositoryPath = await findRepositoryPath(ctx.location.directory, options.repositoryPath)
    if (!repositoryPath) {
      console.warn(
        "[agent-skills-sync] Set plugins[].options.repositoryPath or AGENT_SKILLS_REPO to the local shared skills clone.",
      )
      return
    }

    const branch = typeof options.branch === "string" && options.branch.trim()
      ? options.branch.trim()
      : DEFAULT_BRANCH
    const repositoryOptions = { repositoryPath, branch, remoteUrl: DEFAULT_REMOTE }
    let pendingUpdate: RepositoryStatus | undefined
    let checkPromise: Promise<void> | undefined
    let initialCheck: Promise<void> = Promise.resolve()
    const inFlight = new Set<string>()
    const prompting = new Set<string>()
    const notified = new Set<string>(
      storedNotificationKeys(await ctx.storage.get("notified-sessions")),
    )

    const savedPending = await ctx.storage.get("pending-update")
    const decodedPending = typeof savedPending === "string"
      ? (() => {
          try { return JSON.parse(savedPending) as unknown } catch { return undefined }
        })()
      : savedPending
    if (isRepositoryStatus(decodedPending) && isOutdated(decodedPending)) pendingUpdate = decodedPending

    const persistNotified = async (key: string) => {
      notified.add(key)
      while (notified.size > 1000) {
        const oldest = notified.values().next().value
        if (oldest === undefined) break
        notified.delete(oldest)
      }
      await ctx.storage.set("notified-sessions", [...notified])
    }

    const notifySession = async (sessionID: string, status: RepositoryStatus) => {
      const key = notificationKey(sessionID, status.remoteSha)
      if (notified.has(key) || inFlight.has(key) || prompting.has(sessionID)) return
      inFlight.add(key)
      try {
        const delivered = await interruptAndPrompt(ctx.session, sessionID, status)
        if (!delivered) return
        await persistNotified(key)
      } catch (error) {
        console.warn("[agent-skills-sync] Could not deliver the skills update prompt:", error)
      } finally {
        inFlight.delete(key)
      }
    }

    const refresh = async () => {
      if (checkPromise) return checkPromise
      const current = (async () => {
        try {
          const status = await inspectRepository(repositoryOptions, runGit)
          if (!isOutdated(status)) {
            pendingUpdate = undefined
            await ctx.storage.remove("pending-update")
            return
          }

          pendingUpdate = status
          await ctx.storage.set("pending-update", JSON.stringify(status))
          const sessions = await listActiveSessions(ctx, ctx.location.directory)
          for (const session of sessions) await notifySession(session.id, status)
        } catch (error) {
          console.warn("[agent-skills-sync] Update check failed; it will retry:", error)
        }
      })()
      checkPromise = current
      try {
        await current
      } finally {
        if (checkPromise === current) checkPromise = undefined
      }
    }

    await ctx.session.hook("prompt", async (event) => {
      if (
        event.prompt.text.includes(INTERNAL_MARKER) ||
        event.metadata?.source === "agent-skills-sync"
      ) return

      prompting.add(event.sessionID)
      try {
        await initialCheck
        if (checkPromise) await checkPromise
        const status = pendingUpdate
        if (!status) return

        const key = notificationKey(event.sessionID, status.remoteSha)
        if (notified.has(key) || inFlight.has(key)) return

        inFlight.add(key)
        try {
          event.prompt.text = `${buildUpdatePrompt(status)}\n\nOriginal user request:\n${event.prompt.text}`
          event.metadata = {
            ...event.metadata,
            source: "agent-skills-sync",
            remoteSha: status.remoteSha,
          }
          await persistNotified(key)
        } finally {
          inFlight.delete(key)
        }
      } finally {
        prompting.delete(event.sessionID)
      }
    })

    const timer = setInterval(() => {
      void refresh()
    }, parseIntervalSeconds(options.intervalSeconds) * 1000)
    timer.unref?.()

    initialCheck = refresh()

    console.info(
      `[agent-skills-sync] Watching GitHub ${branch} from ${repositoryPath} every ${parseIntervalSeconds(options.intervalSeconds)}s.`,
    )

    return () => clearInterval(timer)
  },
})
