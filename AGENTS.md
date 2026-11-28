# Repository operating rules

## Sanitised public distribution

- This repository is the public, free lead-magnet library of sanitised skill editions sourced from `elisaelixir/elisa-ai-skills-private`.
- Do not make an independent skill edit here first. Update the canonical skill, produce an approved sanitised public edition, and review the complete resulting folder before synchronising it here.
- Skill folders belong only under `skills/public/` and must be registered in `skills-manifest.json`.
- The folder name must exactly match the `name` in `SKILL.md` frontmatter.
- Do not add copy-suffixed folders or committed ZIP archives.
- Never copy a private skill into `skills/public/` without creating and reviewing a sanitised edition.
- Never add `skills/private/`, proprietary context, private assets, account-specific links, internal metrics, or unsanitised skill editions.
- Elisa approved making this repository public on 27 November 2026, with only `x-video-clipping` in it. Add another skill only after she approves that skill for public release.
- Never add an AI Library member-pack file (listed in `elisa-ai-agents-private/community/MAPPING.csv`). Public skills are separate, narrower builds.

## Before pushing

1. Inspect `git status --short --branch`.
2. Review all changes for secrets, private links, personal data, and machine-specific paths.
3. Run `python scripts/audit_skills.py`.
4. Confirm `skills/private/` is absent and scan all retained files for private identifiers, links, paths, and context.
5. Commit only reviewed files, push, and confirm the local and remote branch SHAs match.

## Building a skill (any AI: Claude, ChatGPT, Codex, Cursor, Grok Bot)

Every skill here follows the same rules Grok Bot's Builder follows, from `skills/private/in-chat-guided-setup/SKILL.md` in the canonical repository. When it is imported, the skill walks a new person through setup step by step inside the chat:

- trigger phrases in the description, including "set up", "run" and "continue"
- a Ways in table, a First message block that starts setup whatever they typed, and an Opening message
- one question per message with a Step X of N marker, a good-enough bar and an example for each
- a Connections step for Grok Bot, Claude, ChatGPT and Cursor, with a paste fallback and no tokens in chat
- a gap interview with worked examples, a plain-English goal check, a recap, a saved setup note under `.ai-skill-profiles/<name>.md` (or a paste-ready block), and a continue phrase
- a Mermaid workflow diagram near the top
- skill titles in Title Case (for example "X Video Clipping"); the folder and frontmatter `name` stay lowercase with hyphens
- the intro diagram shows the house-style image, with its Mermaid source under it in a collapsed "Diagram source (Mermaid)" block
- no person names, handles, private links, prices, client details or brand calls to action inside the setup

Run the canonical repository's `python scripts/check_guided_setup.py` on the skill before it is copied here.

