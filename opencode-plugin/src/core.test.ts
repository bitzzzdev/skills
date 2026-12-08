import assert from "node:assert/strict"
import {
  buildUpdatePrompt,
  buildCIFailurePrompt,
  ciNotificationKey,
  interruptAndPrompt,
  interruptAndPromptCI,
  inspectRepository,
  isCICompleted,
  isCIFailed,
  isCISuccess,
  isOutdated,
  isSessionRunning,
  isSkillsRepositoryRemote,
  notificationKey,
  normalizeRemote,
  parseAheadBehind,
  parseIntervalSeconds,
  type CIRun,
} from "./core"

type Test = { name: string; run: () => void | Promise<void> }
const tests: Test[] = []

function test(name: string, run: Test["run"]) {
  tests.push({ name, run })
}

test("parses ahead and behind counts from git rev-list", () => {
  assert.deepEqual(parseAheadBehind("2\t5\n"), { ahead: 2, behind: 5 })
  assert.deepEqual(parseAheadBehind("0 0"), { ahead: 0, behind: 0 })
})

test("rejects malformed revision counts", () => {
  assert.throws(() => parseAheadBehind("unknown"), /Unexpected git rev-list output/)
  assert.throws(() => parseAheadBehind("-1 2"), /Unexpected git rev-list output/)
})

test("treats only missing remote commits as outdated", () => {
  assert.equal(isOutdated({ behind: 1 }), true)
  assert.equal(isOutdated({ behind: 0 }), false)
})

test("detects active sessions from numeric and ISO timestamps", () => {
  assert.equal(isSessionRunning({ time: { busy: 200, idle: 100 } }), true)
  assert.equal(isSessionRunning({ time: { busy: "2026-12-08T10:00:00Z", idle: "2026-12-08T09:00:00Z" } }), true)
  assert.equal(isSessionRunning({ time: { busy: 100, idle: 200 } }), false)
  assert.equal(isSessionRunning({ time: { idle: 200 } }), false)
})

test("normalizes HTTPS and SSH remotes without accepting unrelated repositories", () => {
  assert.equal(normalizeRemote("git@github.com:bitzzzdev/skills.git"), "https://github.com/bitzzzdev/skills")
  assert.equal(isSkillsRepositoryRemote("https://github.com/bitzzzdev/skills.git"), true)
  assert.equal(isSkillsRepositoryRemote("git@gitlab.com:bitzzdev/skills.git"), true)
  assert.equal(isSkillsRepositoryRemote("https://github.com/someone/other.git"), false)
})

test("clamps the polling interval to a safe range", () => {
  assert.equal(parseIntervalSeconds(undefined), 120)
  assert.equal(parseIntervalSeconds(5), 30)
  assert.equal(parseIntervalSeconds(180), 180)
  assert.equal(parseIntervalSeconds(9000), 3600)
})

test("keys notifications by both session and remote commit", () => {
  assert.notEqual(notificationKey("session-a", "sha-a"), notificationKey("session-a", "sha-b"))
  assert.notEqual(notificationKey("session-a", "sha-a"), notificationKey("session-b", "sha-a"))
})

test("update prompt preserves the original task and warns against discarding work", () => {
  const prompt = buildUpdatePrompt({
    root: "/workspace/skills",
    branch: "dev",
    currentBranch: "dev",
    localSha: "local-sha",
    remoteSha: "remote-sha",
    ahead: 1,
    behind: 3,
    dirty: true,
  })
  assert.match(prompt, /SHARED SKILLS UPDATE REQUIRED/)
  assert.match(prompt, /Remote commits missing locally: 3/)
  assert.match(prompt, /working tree has uncommitted changes/)
  assert.match(prompt, /Never reset, clean, force-pull, overwrite, or discard/)
  assert.match(prompt, /resume it from the last safe checkpoint/)
})

test("repository inspection fetches only into the plugin-owned ref", async () => {
  const calls: string[] = []
  const runGit = async (_cwd: string, args: readonly string[]) => {
    calls.push(args.join(" "))
    if (args[0] === "rev-parse" && args[1] === "--show-toplevel") return "/workspace/skills"
    if (args[0] === "remote") return "https://github.com/bitzzzdev/skills.git"
    if (args[0] === "rev-parse" && args[1] === "--verify" && args[2]?.includes("refs/heads/")) return "local-sha"
    if (args[0] === "rev-parse" && args[1] === "--verify" && args[2]?.includes("refs/agent-skills-sync/")) return "remote-sha"
    if (args[0] === "branch") return "dev"
    if (args[0] === "status") return " M README.md"
    if (args[0] === "fetch") return ""
    if (args[0] === "rev-list") return "1 4"
    if (args[0] === "check-ref-format") return ""
    throw new Error(`Unexpected git call: ${args.join(" ")}`)
  }
  const status = await inspectRepository({
    repositoryPath: "/workspace/skills",
    branch: "dev",
    remoteUrl: "https://github.com/bitzzzdev/skills.git",
  }, runGit)

  assert.equal(status.localSha, "local-sha")
  assert.equal(status.remoteSha, "remote-sha")
  assert.equal(status.ahead, 1)
  assert.equal(status.behind, 4)
  assert.equal(status.dirty, true)
  assert.ok(calls.some((call) => call.includes("refs/agent-skills-sync/dev")))
  assert.ok(!calls.some((call) => call.includes("reset") || call.includes("checkout")))
})



test("interrupts an active session, waits, then sends the refresh prompt", async () => {
  const calls: string[] = []
  let promptText = ""
  let promptSource = ""
  const status = {
    root: "/workspace/skills",
    branch: "dev",
    currentBranch: "dev",
    localSha: "local-sha",
    remoteSha: "remote-sha",
    ahead: 0,
    behind: 2,
    dirty: false,
  }
  const delivered = await interruptAndPrompt({
    interrupt: async (input) => {
      calls.push(`interrupt:${input.resume}`)
      return { interrupted: true }
    },
    wait: async () => {
      calls.push("wait")
    },
    prompt: async (input) => {
      calls.push("prompt")
      promptText = input.text
      promptSource = input.metadata.source
    },
  }, "session-a", status)

  assert.equal(delivered, true)
  assert.deepEqual(calls, ["interrupt:false", "wait", "prompt"])
  assert.match(promptText, /SHARED SKILLS UPDATE REQUIRED/)
  assert.equal(promptSource, "agent-skills-sync")
})

test("does not send a refresh prompt when the session already stopped", async () => {
  const calls: string[] = []
  const delivered = await interruptAndPrompt({
    interrupt: async () => {
      calls.push("interrupt")
      return { interrupted: false }
    },
    wait: async () => {
      calls.push("wait")
    },
    prompt: async () => {
      calls.push("prompt")
    },
  }, "session-a", {
    root: "/workspace/skills",
    branch: "dev",
    currentBranch: "dev",
    localSha: "local-sha",
    remoteSha: "remote-sha",
    ahead: 0,
    behind: 1,
    dirty: false,
  })

  assert.equal(delivered, false)
  assert.deepEqual(calls, ["interrupt"])
})

test("detects CI completed, failed, and success states", () => {
  assert.equal(isCICompleted({ status: "completed" }), true)
  assert.equal(isCICompleted({ status: "queued" }), false)
  assert.equal(isCIFailed({ status: "completed", conclusion: "failure" }), true)
  assert.equal(isCIFailed({ status: "completed", conclusion: "success" }), false)
  assert.equal(isCIFailed({ status: "in_progress", conclusion: null }), false)
  assert.equal(isCISuccess({ status: "completed", conclusion: "success" }), true)
  assert.equal(isCISuccess({ status: "completed", conclusion: "failure" }), false)
})

test("builds the CI failure prompt with run and failed job", () => {
  const prompt = buildCIFailurePrompt(
    {
      id: 42,
      runNumber: 7,
      headSha: "abc123def456",
      headBranch: "dev",
      status: "completed",
      conclusion: "failure",
      url: "https://github.com/bitzzzdev/skills/actions/runs/42",
    },
    {
      name: "validate (3.12)",
      conclusion: "failure",
    }
  )
  assert.match(prompt, /SHARED SKILLS CI FAILURE/)
  assert.match(prompt, /validate \(3\.12\)/)
  assert.match(prompt, /GitHub Actions CI is failing/)
  assert.match(prompt, /actions\/runs\/42/)
  assert.match(prompt, /Commit: abc123def456/)
  assert.match(prompt, /Stop pushing new work to dev while CI is red/)
  assert.match(prompt, /error-docs-lookup/)
  assert.match(prompt, /promote to prod \(main\) only after CI passes/i)
})

test("keys CI notifications by session and run id", () => {
  assert.notEqual(ciNotificationKey("session-a", 1), ciNotificationKey("session-a", 2))
  assert.notEqual(ciNotificationKey("session-a", 1), ciNotificationKey("session-b", 1))
})

test("interrupts an active session for CI failure, waits, then sends the CI prompt", async () => {
  const calls: string[] = []
  let promptText = ""
  const run: CIRun = {
    id: 9,
    runNumber: 3,
    headSha: "remote-sha",
    headBranch: "dev",
    status: "completed",
    conclusion: "failure",
    url: "https://github.com/bitzzzdev/skills/actions/runs/9",
  }
  const delivered = await interruptAndPromptCI({
    interrupt: async (input) => {
      calls.push(`interrupt:${input.resume}`)
      return { interrupted: true }
    },
    wait: async () => {
      calls.push("wait")
    },
    prompt: async (input) => {
      calls.push("prompt")
      promptText = input.text
    },
  }, "session-a", run, { name: "validate", conclusion: "failure" })

  assert.equal(delivered, true)
  assert.deepEqual(calls, ["interrupt:false", "wait", "prompt"])
  assert.match(promptText, /SHARED SKILLS CI FAILURE/)
})

test("does not send CI prompt when the session already stopped", async () => {
  const calls: string[] = []
  const delivered = await interruptAndPromptCI({
    interrupt: async () => {
      calls.push("interrupt")
      return { interrupted: false }
    },
    wait: async () => {
      calls.push("wait")
    },
    prompt: async () => {
      calls.push("prompt")
    },
  }, "session-a", {
    id: 9,
    runNumber: 3,
    headSha: "remote-sha",
    headBranch: "dev",
    status: "completed",
    conclusion: "failure",
    url: "https://github.com/bitzzzdev/skills/actions/runs/9",
  }, undefined)

  assert.equal(delivered, false)
  assert.deepEqual(calls, ["interrupt"])
})

let failures = 0
for (const item of tests) {
  try {
    await item.run()
    console.log(`PASS ${item.name}`)
  } catch (error) {
    failures += 1
    console.error(`FAIL ${item.name}`, error)
  }
}

console.log(`Completed ${tests.length} test(s), ${failures} failure(s).`)
if (failures > 0) process.exitCode = 1