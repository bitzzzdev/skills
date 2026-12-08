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

export interface CIRun {
  id: number
  runNumber: number
  headSha: string
  headBranch: string
  status: string
  conclusion: string | null
  url: string
}

export interface CIState {
  lastRunId: number | undefined
  lastConclusion: string | null | undefined
  failing: boolean
}

export interface CIFailedJob {
  name: string
  conclusion: string | null
}

const GITHUB_API = "https://api.github.com"

export function repositoryOwnerRepo(remoteUrl: string): { owner: string; repo: string } | undefined {
  const remote = normalizeRemote(remoteUrl)
  const match = remote.match(/^https:\/\/github\.com\/([^/]+)\/([^/]+)$/)
  if (!match) return undefined
  return { owner: match[1], repo: match[2] }
}

export async function fetchJSON(input: string): Promise<unknown> {
  const response = await fetch(input, {
    headers: { "User-Agent": "opencode-agent-skills-sync" },
  })
  if (!response.ok) throw new Error(`GitHub API ${response.status}: ${response.statusText}`)
  return response.json()
}

export async function fetchLatestCIRun(owner: string, repo: string, branch: string): Promise<CIRun | undefined> {
  const data = await fetchJSON(
    `${GITHUB_API}/repos/${owner}/${repo}/actions/runs?branch=${encodeURIComponent(branch)}&per_page=1`
  )
  const runs = (data as { workflow_runs?: unknown[] }).workflow_runs
  if (!Array.isArray(runs) || runs.length === 0) return undefined
  const run = runs[0] as Record<string, unknown>
  return {
    id: Number(run.id),
    runNumber: Number(run.run_number),
    headSha: String(run.head_sha ?? ""),
    headBranch: String(run.head_branch ?? ""),
    status: String(run.status ?? ""),
    conclusion: run.conclusion === null || run.conclusion === undefined ? null : String(run.conclusion),
    url: String(run.html_url ?? ""),
  }
}

export async function fetchCIJobs(
  owner: string,
  repo: string,
  runId: number
): Promise<CIFailedJob[]> {
  const data = await fetchJSON(`${GITHUB_API}/repos/${owner}/${repo}/actions/runs/${runId}/jobs`)
  const jobs = (data as { jobs?: unknown[] }).jobs
  if (!Array.isArray(jobs)) return []
  return jobs.map((job: unknown) => ({
    name: String((job as Record<string, unknown>).name ?? ""),
    conclusion:
      (job as Record<string, unknown>).conclusion === null ||
      (job as Record<string, unknown>).conclusion === undefined
        ? null
        : String((job as Record<string, unknown>).conclusion),
  }))
}

export interface CIRunStatus {
  status: string
}

export interface CIRunConclusion {
  status: string
  conclusion: string | null
}

export function isCICompleted(run: CIRunStatus): boolean {
  return run.status === "completed"
}

export function isCIFailed(run: CIRunConclusion): boolean {
  return run.status === "completed" && run.conclusion === "failure"
}

export function isCISuccess(run: CIRunConclusion): boolean {
  return run.status === "completed" && run.conclusion === "success"
}

export function ciNotificationKey(sessionID: string, runId: number): string {
  return `${sessionID}:ci:${runId}`
}

export function buildCIFailurePrompt(run: CIRun, failedJob: CIFailedJob | undefined): string {
  const jobLine = failedJob
    ? `Failed job: ${failedJob.name} (conclusion: ${failedJob.conclusion ?? "unknown"})`
    : "Failed job: could not read job details"
  return [
    "[SHARED SKILLS CI FAILURE]",
    "GitHub Actions CI is failing on the shared skills repository dev branch.",
    `Run: ${run.url}`,
    `Commit: ${run.headSha} (run ${run.runNumber}, branch ${run.headBranch}).`,
    jobLine,
    "Required recovery:",
    "1. Stop pushing new work to dev while CI is red.",
    "2. Read the failing CI job logs using error-docs-lookup and the exact failure text.",
    "3. Use debug-and-fix and issue-research to find the root cause.",
    "4. Use systematic-issue-sweep to check the same defect pattern does not recur elsewhere.",
    "5. Use testing-strategy to add regression coverage that fails before the fix and passes after.",
    "6. Use code-review to review the fix before pushing.",
    "7. Fix on dev, push to dev, then watch GitHub Actions for the exact SHA until CI passes.",
    "8. Promote to prod (main) only after CI passes and deploy-checklist is complete.",
    "Do not change production branches while CI is failing.",
    "[/SHARED SKILLS CI FAILURE]",
  ].join("\n")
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

export async function interruptAndPromptCI(
  session: SessionPromptClient,
  sessionID: string,
  run: CIRun,
  failedJob: CIFailedJob | undefined,
): Promise<boolean> {
  const result = await session.interrupt({ sessionID, resume: false })
  if (!result.interrupted) return false
  await session.wait({ sessionID })
  await session.prompt({
    sessionID,
    text: buildCIFailurePrompt(run, failedJob),
    metadata: {
      source: "agent-skills-sync",
      remoteSha: run.headSha,
    },
  })
  return true
}
