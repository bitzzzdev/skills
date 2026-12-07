---
name: android-app-dev
description: Use whenever the user asks to build, scaffold, edit, or debug a native Android app written in Kotlin or Java, using Jetpack Compose or the legacy View/XML system, Gradle, and Android Studio project conventions. Trigger on phrases like "make an android app", "build an app for android", "add a screen/activity/fragment", "fix my build.gradle", "add a Room database", or requests touching AndroidManifest.xml, build.gradle(.kts), libs.versions.toml, or files under app/src/main/java or app/src/main/kotlin. Always use when the user names a specific recent Android API level, Kotlin version, Compose version, or AGP version, since these change frequently and memorized defaults may be stale; verify current versions and patterns via web search before writing version-sensitive Gradle config. Requires every project to uses GitHub Actions for remote verification and permits local Gradle checks when the required toolchain is available.
---

# Android App Development

## Check for skill folder updates

Before applying this skill, check whether the skill folder has updates:

1. Identify the directory where this skill is installed (such as `~/.copilot/skills/`, `~/.gemini/antigravity-cli/skills/`, `~/.claude/skills/`, or the active repository).
2. If the folder is inside a git repository, check git status:
   ```bash
   git -C <skill-folder> status --short --branch
   ```
3. When network access is available, check for upstream changes:
   ```bash
   git -C <skill-folder> fetch --dry-run
   ```
4. If updates are available, pull them before proceeding so you use the latest instructions. If the folder is not a git repository, proceed with the installed files.

## Scope

Native Android apps: Kotlin (default, preferred over Java for new code unless the user's
project is already Java) with Gradle as the build system and Android Studio project
conventions. Covers both modern Jetpack Compose UI and legacy View/XML-based UI, architecture
(ViewModel, Room, Hilt/Koin, coroutines/Flow), and the Gradle/version-catalog layer. This is a
different domain from the `minecraft-fabric-mod` skill (Java + Fabric/Loom for Minecraft): don't
conflate Android's Gradle/Kotlin ecosystem with that one even though both use Gradle.

## Core principle: don't guess fast-moving version numbers or recently-changed conventions

Android tooling changes in ways that break naive pattern-matching from older training data:

- **AGP (Android Gradle Plugin), Kotlin, and Compose versions** all move independently and have
  compatibility constraints between them.
- **The Compose compiler setup changed**: since Kotlin 2.0, the Compose compiler ships as a
  Kotlin-versioned Gradle plugin (`org.jetbrains.kotlin.plugin.compose`), configured via a
  `composeCompiler { }` block: the older `composeOptions { kotlinCompilerExtensionVersion = "..." }`
  pattern from pre-2.0 Kotlin is legacy. Don't write the old pattern for a new project without
  checking which convention applies to the Kotlin version in use.
- **Compose BOM version, minSdk/targetSdk/compileSdk defaults, and current Jetpack library
  versions** (Room, Hilt, Navigation, Lifecycle, etc.) all get bumped regularly, and using a
  memorized version can produce dependency-resolution failures or miss newer, non-deprecated APIs.
- **Recommended architecture guidance itself has evolved** (e.g. Google's official architecture
  guidance, recommended navigation approach, recommended DI approach): don't assume a pattern
  learned from older tutorials is still what Google currently recommends without checking.

**Therefore: before writing or editing `build.gradle(.kts)`, `libs.versions.toml`, or
`AndroidManifest.xml` for anything version-sensitive, search first rather than relying on
memorized numbers.** This applies even if the agent feels confident.

## Core rule: when an error or bug appears, prefer documentation over guessing

Whenever the Gradle build fails, a compilation error appears, an API behaves unexpectedly, or a
bug shows up in code (fresh or existing), **do not fix it from memory or by guessing** what is
"probably" wrong. Android tooling (AGP, Kotlin, Compose, AndroidX libraries) changes APIs,
deprecates patterns, and moves versions faster than training data can stay current: a
confident-sounding guess is exactly what produces a second, silent failure.

When an error/bug appears:
1. **Get the exact error text**: the full compiler/AGP/stack trace message, not a paraphrase.
   Ask the user for the precise error output if it is missing or ambiguous (e.g. from the CI log
   or Android Studio build output).
2. **Search first**: run a web search or fetch official docs using the exact error string and
   the library/AGP/Kotlin version involved. Prefer official sources:
   `https://developer.android.com/develop`, AndroidX release notes at
   `https://developer.android.com/jetpack/androidx/versions`, the AGP release notes at
   `https://developer.android.com/build/releases/gradle-plugin`, and Kotlin docs at
   `https://kotlinlang.org/docs/releases.html`. Also check the library's changelog/release notes
   and any linked issue/Stack Overflow answers that quote the official docs.
3. **Apply a fix only after confirming the cause against documentation.** If you cannot find
   authoritative docs or confirm the correct behavior, say so and mark the fix as unverified
   rather than presenting a guess as a solution.

## Step 1: Research (do this for any new project or version-sensitive change)

Search for, in order of importance:

1. **Current stable Kotlin version**: search `kotlin latest stable version`.
2. **Current stable AGP version and its Gradle compatibility**: search `android gradle plugin latest version` and check https://developer.android.com/build/releases/gradle-plugin for the AGP-to-Gradle-version compatibility table.
3. **Current Compose BOM version**: search `jetpack compose bom latest version` or check https://developer.android.com/develop/ui/compose/bom/bom-mapping: the BOM pins compatible versions of all `androidx.compose.*` artifacts together, so prefer using it over pinning individual Compose library versions by hand.
4. **Compose compiler setup for the Kotlin version in use**: check https://developer.android.com/develop/ui/compose/setup-compose-dependencies-and-compiler for the current recommended setup (Gradle plugin approach for Kotlin 2.0+, described above).
5. **Current recommended minSdk/targetSdk/compileSdk**: search `android compileSdk targetSdk latest`: Google Play has minimum targetSdk requirements that bump roughly yearly; check https://developer.android.com/google/play/requirements/target-sdk for the current requirement if the app is meant for Play Store distribution.
6. **Version of any specific Jetpack library the task touches** (Room, Hilt, Navigation Compose, Lifecycle, WorkManager, etc.): search `androidx <library> latest version` or check https://developer.android.com/jetpack/androidx/versions.

Useful authoritative sources to fetch/search directly:
- `https://developer.android.com/develop`: main dev guide hub
- `https://developer.android.com/jetpack/androidx/versions`: current versions of all AndroidX libraries
- `https://developer.android.com/build/releases/gradle-plugin`: AGP release notes + Gradle compatibility
- `https://developer.android.com/develop/ui/compose/bom/bom-mapping`: Compose BOM-to-library version mapping
- `https://kotlinlang.org/docs/releases.html`: Kotlin release notes
- `https://developer.android.com/topic/architecture`: Google's current official architecture guidance

If research tools are unavailable, tell the user explicitly which version numbers are unverified
and should be double-checked in Android Studio before building.

## Step 2: Confirm findings before generating files

Briefly state the concrete versions found (Kotlin, AGP, Compose BOM, compileSdk/targetSdk/minSdk,
and any specific library versions relevant to the task) before writing Gradle config. If numbers
seem inconsistent (e.g. a Compose BOM newer than the Kotlin version could plausibly support),
search again.

## Step 3: Project structure

Standard modern Android project layout (single-module, Compose-based: the common default unless
the user's existing project says otherwise):

```
app/
├── build.gradle.kts
├── src/main/
│   ├── AndroidManifest.xml
│   ├── kotlin/com/example/app/
│   │   ├── MainActivity.kt
│   │   ├── ui/
│   │   │   ├── theme/          (Color.kt, Theme.kt, Type.kt)
│   │   │   └── screens/        (one file/folder per screen + its ViewModel)
│   │   ├── data/                (repositories, Room entities/DAOs, network sources)
│   │   └── di/                  (Hilt/Koin modules, if used)
│   └── res/
│       ├── values/ (strings.xml, themes.xml)
│       ├── drawable/
│       └── mipmap-*/ (launcher icons)
.github/
└── workflows/
    └── build.yml          (CI build: see Step 4, required, not optional)
build.gradle.kts            (project-level)
settings.gradle.kts
gradle/libs.versions.toml   (version catalog: current standard convention)
gradlew / gradlew.bat / gradle/wrapper/  (still committed: CI needs the wrapper even though we never run it locally)
```

Use a Gradle **version catalog** (`gradle/libs.versions.toml`) for dependency versions rather
than hardcoding version strings inline in each module's `build.gradle.kts`: this is the current
standard convention and what Android Studio's own project templates generate.

Read `references/gradle-setup.md` for annotated `build.gradle.kts` / `libs.versions.toml`
templates (placeholders to fill from Step 1's research, not to invent).

Read `references/architecture-guide.md` for the current recommended app architecture (UI layer /
domain / data layer, ViewModel + StateFlow/UiState pattern, unidirectional data flow) and when
Hilt vs. Koin vs. manual DI make sense.

Read `references/compose-patterns.md` for common Compose UI patterns: navigation
(Navigation-Compose), state hoisting, common layout recipes, and Material 3 theming.

Read `references/common-pitfalls.md` before finishing: covers mistakes that most often break
freshly generated or edited Android projects (missing permissions, Compose recomposition
pitfalls, Room migration mistakes, ProGuard/R8 issues, wrong Compose compiler config, etc).

Read `references/github-actions-workflow.md` now as well (not just at Step 4) so the CI workflow
file is scaffolded alongside the rest of the project in one pass, rather than as an afterthought.

## Step 4: Verify locally when available and through GitHub Actions

Run focused local Gradle checks when the JDK, Android SDK, and Gradle wrapper are already available. Local checks provide fast feedback, not proof that the remote workflow passed. Do not install a large toolchain solely for one check without user approval. GitHub Actions remains the required remote integration check when the project has a configured workflow.

Every scaffolded (or newly-versioned) app project must include a working CI workflow at
`.github/workflows/build.yml`. Read `references/github-actions-workflow.md` for the annotated
workflow template: it handles JDK setup, Android SDK/command-line-tools setup, Gradle caching,
running a debug build (`assembleDebug`, which needs no signing secrets), running lint/unit tests,
and uploading the built debug APK as a workflow artifact. That same file also covers the
separate, opt-in release-signing workflow for when the user actually wants a signed release
build: don't add release signing unless asked, since it requires the user to configure signing
secrets in their repo.

After scaffolding/editing the project:
1. Make sure `.github/workflows/build.yml` exists and is current (create it if missing, update it
   if the Kotlin/AGP/JDK version requirements changed in Step 1/2).
2. Run local checks when the toolchain is available. Commit and push only when the user or repository policy authorizes the push. Do not push merely to trigger CI:

```bash
git add .
git commit -m "Scaffold Android app with CI build workflow"
git push
```

3. Tell the user the push triggers the build automatically, and point them to the repo's Actions
   tab to watch it and download the debug APK from the workflow run's artifacts once it succeeds.
   If `git push` fails (no remote configured, no repo yet, auth issue), report the exact error: don't claim the app was verified if it was never actually pushed/built.
4. If the GitHub CLI (`gh`) is available and authenticated, poll the workflow run's status
   (`gh run list`, `gh run view <run-id> --log`, or `gh run watch <run-id>`) after pushing, to
   catch and fix a failed build automatically rather than leaving it for the user to discover: iterate (fix, commit, push, recheck) until the workflow succeeds or you've exhausted
   reasonable attempts, then report the final state honestly.

Never claim that remote CI passed based only on local/static inspection. Report local and remote results separately. If the local toolchain is missing, do not install it without approval; use the configured CI workflow when an authorized push is available.

## When editing an existing app rather than starting fresh

Check the existing project's `libs.versions.toml`/`build.gradle.kts` for versions and conventions
already in use (Compose vs. Views, Hilt vs. Koin vs. none, existing architecture pattern) and
match them, rather than imposing different conventions: unless the user is explicitly asking to
migrate or upgrade something, in which case do the full research step for the new target. Confirm
`.github/workflows/build.yml` already exists in the project; if it's missing (e.g. an older
project scaffolded before this workflow was standard), add it now. Still push changes and let CI
verify: don't run Gradle locally for a small addition either.

## Verification boundary

Local Gradle checks are valid feedback when the toolchain is available. They do not replace the remote Actions result. If no authorized push has triggered CI, state that remote verification is pending.


Don't run `./gradlew`, install the Android SDK, or otherwise attempt to build/compile the app
inside this sandbox or on the user's local machine as a substitute for CI. If the user asks "does
it build?", the honest answer is "the CI workflow will tell us once it's pushed": check the
Actions run, don't guess from local static inspection alone.

## Java vs. Kotlin

Default to Kotlin for any new code. If the user's existing project is Java-based, or they
explicitly ask for Java, write idiomatic modern Java instead rather than pushing an
unrequested migration: but mention that Kotlin is Google's recommended default for new Android
development if it seems relevant.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.


## Mandatory GitHub Actions only verification

## Mandatory GitHub Actions only verification

This policy overrides any earlier instruction in this skill that suggests
running a build, install, test, type check, lint check, or runtime check
locally. Never execute those checks on the local machine. Configure or update
GitHub Actions on the development branch, push the change, and verify the
exact commit SHA through the GitHub Actions run. Read CI logs and source files
to diagnose failures. Use `error-docs-lookup` to open and read current
official online documentation before fixing syntax, build, dependency, or API
errors. Push root-cause repairs to dev and re-watch each new SHA. GitLab mirror
pipelines and local command output are not verification evidence.
