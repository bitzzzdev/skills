---
name: modrinth-rules
description: >
  Guides an agent to check a Minecraft mod project against Modrinth's Content
  Rules and Terms of Use before publishing, with a focus on generative AI usage.
  Use it when preparing to upload a mod, resource pack, datapack, shader,
  modpack, or plugin to Modrinth. Near misses: general Minecraft modding help,
  Modrinth API questions, or publishing to other platforms such as CurseForge.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Modrinth Rules

This skill guides an agent to review a Minecraft mod project against Modrinth's
Content Rules and Terms of Use before publishing to Modrinth. It pays special
attention to Section 6 of the Content Rules (Usage of Generative AI), which was
added August 13, 2026, and the Terms of Use prohibition on using Modrinth data
to train AI models.

A Modrinth rules check matters because publishing a project that violates the
Content Rules can lead to content removal, disclosure rejection, or account
suspension. Checking before upload prevents rework and enforcement action.

## Sources

This skill is based on these current Modrinth documents:

- Content Rules: https://modrinth.com/legal/rules (last modified August 13, 2026)
- Terms of Use: https://modrinth.com/legal/terms (last modified August 13, 2026)
- Disclosure and Usage of AI: https://support.modrinth.com/en/articles/16551575-disclosure-and-usage-of-ai
- New AI rules and project disclosures: https://modrinth.com/news/article/ai-policy-and-disclosures

## 1. Check Content Rules before publishing

Before uploading any project to Modrinth, review the project against the
Content Rules. Key sections:

### Section 1 - Prohibited Content

Content must comply with all applicable laws and must not contain defamatory,
obscene, harassing, violent, hateful, or otherwise objectionable material;
must not infringe intellectual property; must not promote illegal activity;
and must not make intentionally wrong or misleading claims.

### Section 2 - Clear and Honest Function

The project description must clearly describe what the project does, why
someone should want it, and any critical information the user must know before
downloading. Descriptions need a plain-text version and an English-language
translation unless exclusively meant for a specific language.

### Section 3 - Cheats and Hacks

Projects cannot contain or download client-side cheats that give an unfair
multiplayer advantage without a server-side opt-out, including X-ray, aim bot,
flight/speed modifications, automatic PvP combat, or item duplication.

### Section 4 - Copyright and Reuploads

You must own or have the necessary licenses, rights, consents, and permissions
to store, share, and distribute the content. Content may not be directly
reuploaded from another source without explicit permission from the original
author, unless it is a license-abiding fork. Credit each original source
properly for content you did not author yourself.

### Section 5 - Miscellaneous

Fill all metadata correctly and consistently (license, environment, tags,
content disclosures). Project titles must be only the project name. Summaries
must be small, unformatted, and not repeat the title. All dependencies must be
specified in the Dependencies section. Files with different functionality must
be published as separate projects, not as new versions of one project.

### Section 6 - Usage of Generative AI

Projects must be forthright and honest about generative AI usage in
production, publication, and within the project itself. Projects cannot be
entirely or primarily comprised of content created or derived from generative AI
output.

#### 6.1 Disclosure of AI generated content

Apply the "Contains AI-generated content" content disclosure when:

1. a substantial portion of the project's code is a product of AI output.
2. the project includes any assets that are primarily or entirely AI output.
3. the project's design or functionality relies on generative AI.
4. any element of the project's page (description, publishing) relies on
   generative AI.

#### 6.2 Prohibited AI generated content

1. No images uploaded to a gallery, icon, description, or any part of a
   project page may be created or derived from generative AI output. Such
   images may be removed.
2. Projects may not be published publicly if the contents are primarily or
   entirely a product of AI output.

## 2. Check Terms of Use before publishing

Review the project against the Terms of Use. Key provisions:

- All Gaming Content must abide by the Content Rules.
- You may not use any data, content, or materials available on or through
  Modrinth to train, develop, or improve any artificial intelligence or machine
  learning models.
- You must be 13 years of age or older to use the Service.
- You grant Modrinth a limited right to display and distribute your Gaming
  Content; you retain ownership of your Gaming Content.

## 3. AI usage decision guide

When deciding whether AI was used enough to require disclosure, ask:

"if a human was in place of the AI tool, would they expect to be credited?"

Non-significant contributions likely do not require disclosure, such as:
- answering simple questions
- reviewing code
- checking grammar
- refactoring a few functions
- filling in minor gaps

Disclosure is required when generative AI has:
- generated assets
- generated entire classes
- generated translations
- written the project description
- contributed a significant amount of content
- AI-generated output is the basis for the project

If generative AI has played a role worthy of being the primary developer,
artist, or author, the content may not be suitable for Modrinth.

## 4. Content disclosures checklist

Before publishing, verify each applicable disclosure is enabled and accurate:

- Contains AI-generated content: enable if any of the 6.1 conditions apply
- Contains advertising: enable if the project contains ads, sponsorships, or
  promotions
- Contains paid features: enable if features require real-world money; list the
  types
- Contains telemetry: enable if the project collects user data; list the types
  and consent option (Opt-in, Opt-out, Always active)
- Contains derivative content: enable if the project is a fork or uses
  substantial parts of another work; name the source and link
- Photosensitivity warning: enable if content may be dangerous to people
  sensitive to flashing lights or patterns
- Contains external system interactions: enable if the project reads or edits
  things on the user's system outside the game; describe precisely how

## 5. Grace period note

The new AI policy (Section 6) took effect August 13, 2026, with a 45-day
grace period ending September 27, 2026. During the grace period, Modrinth did
not accept reports for projects in violation of the new AI policy or missing
content disclosures. After September 27, 2026, enforcement applies. Do not rely
on the grace period; ensure compliance before publishing.

## Output template

When the user asks to check a project against Modrinth rules, output:

1. A summary of which Content Rules sections apply to the project.
2. Whether the "Contains AI-generated content" disclosure is required, with the
   specific 6.1 condition(s) met.
3. Whether any 6.2 prohibited content is present.
4. Which other content disclosures apply.
5. A go/no-go recommendation for public publishing on Modrinth.

## Examples

Check a mod before publishing:

- "I'm uploading a Fabric mod to Modrinth. Check it against the Content Rules
  and tell me if I need the AI disclosure."
- "Review my resource pack against Modrinth's Terms of Use and Content Rules
  before I publish."

AI disclosure decision:

- "I used an LLM to write part of my mod's description. Do I need the AI
  disclosure on Modrinth?"

Prohibited content check:

- "My mod has an AI-generated icon. Is that allowed on Modrinth?"

## Safety

Never put secrets, tokens, passwords, or private data in a Modrinth project
page or in this skill. Commit messages are permanent and public in most
repositories. Apply credential-safety before committing or pushing. This skill
summarizes public Modrinth policy; always verify against the live Modrinth
Content Rules and Terms of Use before publishing, as they may change.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
