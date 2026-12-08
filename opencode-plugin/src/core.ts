export interface RepositoryStatus {
  root: string
  branch: string
  currentBranch: string
  localSha: string
  remoteSha: string
  ahead: number
  behind: number
  dirty: boolean
}

export interface GitRunner {
  (cwd: string, args: readonly string[]): Promise<string>
}

export interface RepositoryOptions {
  repositoryPath: string
  branch: string
  remoteUrl: string
}

export interface SessionTiming {
  time?: {
    busy?: number | string | Date
    idle?: number | string | Date
  }
}

function timestamp(value: number | string | Date | undefined): number | undefined {
  if (value === undefined) return undefined
  const result = value instanceof Date ? value.getTime() : new Date(value).getTime()
  return Number.isFinite(result) ? result : undefined
}

export function isSessionRunning(session: SessionTiming): boolean {
  const busy = timestamp(session.time?.busy)
  const idle = timestamp(session.time?.idle)
  return busy !== undefined && (idle === undefined || busy > idle)
}

export function parseAheadBehind(output: string): { ahead: number; behind: number } {
  const values = output.trim().split(/\s+/).map(Number)
  if (values.length !== 2 || values.some((value) => !Number.isSafeInteger(value) || value < 0)) {
    throw new Error(`Unexpected git rev-list output: ${output.trim()}`)
  }
  return { ahead: values[0], behind: values[1] }
}

export function isOutdated(status: Pick<RepositoryStatus, "behind">): boolean {
  return status.behind > 0
}

export function notificationKey(sessionID: string, remoteSha: string): string {
  return `${sessionID}:${remoteSha}`
}

export function parseIntervalSeconds(value: unknown): number {
  if (typeof value !== "number" || !Number.isFinite(value)) return 120
  return Math.min(3600, Math.max(30, Math.floor(value)))
}

export function normalizeRemote(value: string): string {
  return value
    .trim()
    .replace(/^git@github\.com:/i, "https://github.com/")
    .replace(/^ssh:\/\/git@github\.com\//i, "https://github.com/")
    .replace(/^git@gitlab\.com:/i, "https://gitlab.com/")
    .replace(/^ssh:\/\/git@gitlab\.com\//i, "https://gitlab.com/")
    .replace(/\.git$/i, "")
    .replace(/\/$/, "")
    .toLowerCase()
}

export function isSkillsRepositoryRemote(value: string): boolean {
  const remote = normalizeRemote(value)
  return remote === "https://github.com/bitzzzdev/skills" ||
    remote === "https://gitlab.com/bitzzdev/skills"
}

export async function inspectRepository(
  options: RepositoryOptions,
  runGit: GitRunner,
): Promise<RepositoryStatus> {
  const root = (await runGit(options.repositoryPath, ["rev-parse", "--show-toplevel"])).trim()
  if (!root) throw new Error("Git did not return a repository root")

  const origin = (await runGit(root, ["remote", "get-url", "origin"])).trim()
  if (!isSkillsRepositoryRemote(origin)) {
    throw new Error("The configured path is not a clone of the shared skills repository")
  }

  await runGit(root, ["check-ref-format", "--branch", options.branch])
  const localSha = (await runGit(root, ["rev-parse", "--verify", `refs/heads/${options.branch}^{commit}`])).trim()
  const currentBranch = (await runGit(root, ["branch", "--show-current"])).trim() || "detached"
  const dirty = (await runGit(root, ["status", "--porcelain", "--untracked-files=normal"])).trim().length > 0

  const remoteRef = `refs/agent-skills-sync/${options.branch}`
  await runGit(root, [
    "fetch",
    "--quiet",
    "--no-tags",
    options.remoteUrl,
    `+refs/heads/${options.branch}:${remoteRef}`,
  ])

  const remoteSha = (await runGit(root, ["rev-parse", "--verify", `${remoteRef}^{commit}`])).trim()
  const counts = await runGit(root, ["rev-list", "--left-right", "--count", `${localSha}...${remoteRef}`])
  const { ahead, behind } = parseAheadBehind(counts)

  return {
    root,
    branch: options.branch,
    currentBranch,
    localSha,
    remoteSha,
    ahead,
    behind,
    dirty,
  }
}

export function buildUpdatePrompt(status: RepositoryStatus): string {
  const workingTree = status.dirty ? "has uncommitted changes" : "is clean"
  const divergence = status.ahead > 0
    ? `The local branch also has ${status.ahead} commit(s) not present on the remote.`
    : "The local branch has no commits ahead of the remote."
  return [
    "[SHARED SKILLS UPDATE REQUIRED]",
    "Pause the current task now. The shared agent skills repository is behind its authoritative remote, so the instructions and skills currently available to you may be outdated.",
    `Source of truth: ${status.remoteSha} on GitHub branch ${status.branch} (${status.remoteSha.slice(0, 12)}).`,
    `Local branch commit: ${status.localSha} (${status.localSha.slice(0, 12)}).`,
    `Remote commits missing locally: ${status.behind}. Current checkout branch: ${status.currentBranch}. The working tree ${workingTree}.`,
    divergence,
    "Required recovery:",
    "1. Stop implementation and inspect the skills repository status, branch, recent history, and complete local diff.",
    "2. Fetch the latest GitHub development branch. GitHub is authoritative; GitLab is a mirror only.",
    "3. Preserve every local modification. Never reset, clean, force-pull, overwrite, or discard another session's work. Fast-forward only when the local branch is clean and the remote is a descendant. If the tree is dirty or histories diverge, preserve the work and resolve the state deliberately before updating.",
    "4. Refresh the installed skills and agent instructions from the updated checkout using the repository's documented installer.",
    "5. Re-run skill-router, update the skill-recall state, and read the complete current instructions for every selected skill, including mandatory references.",
    "6. Re-evaluate the original user request against the new rules, then resume it from the last safe checkpoint. Do not silently abandon the original objective.",
    "Do not ask the user whether to fetch or refresh the shared skills. Do not change production branches, rewrite history, or claim the skills are current until the local development branch is verified against the remote commit.",
    "[/SHARED SKILLS UPDATE REQUIRED]",
  ].join("\n")
}

export function isRepositoryStatus(value: unknown): value is RepositoryStatus {
  if (!value || typeof value !== "object") return false
  const item = value as Record<string, unknown>
  return typeof item.root === "string" &&
    typeof item.branch === "string" &&
    typeof item.currentBranch === "string" &&
    typeof item.localSha === "string" &&
    typeof item.remoteSha === "string" &&
    typeof item.ahead === "number" &&
    typeof item.behind === "number" &&
    typeof item.dirty === "boolean"
}


export interface SessionPromptClient {
  interrupt(input: { sessionID: string; resume: false }): Promise<{ interrupted: boolean }>
  wait(input: { sessionID: string }): Promise<unknown>
  prompt(input: {
    sessionID: string
    text: string
    metadata: { source: "agent-skills-sync"; remoteSha: string }
  }): Promise<unknown>
}

export async function interruptAndPrompt(
  session: SessionPromptClient,
  sessionID: string,
  status: RepositoryStatus,
): Promise<boolean> {
  const result = await session.interrupt({ sessionID, resume: false })
  if (!result.interrupted) return false
  await session.wait({ sessionID })
  await session.prompt({
    sessionID,
    text: buildUpdatePrompt(status),
    metadata: {
      source: "agent-skills-sync",
      remoteSha: status.remoteSha,
    },
  })
  return true
}
