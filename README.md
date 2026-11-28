# Elisa AI Skills

A few free AI skills for Grok Bot, Claude, ChatGPT and Cursor. Each skill is one folder. When you import it, it walks you through setup step by step in the chat, then does the job.

This repo shares a small selection. My full AI Library of agents, skills and workflows opens soon.
<!-- AI Library link: add the landing page URL here when it is live -->

## Skills

| Skill | What it does |
|---|---|
| [`x-video-clipping`](skills/public/x-video-clipping/) | Turn one long video on X into native clip drafts that credit and link back to the original post, so every clip sends views to the full video |

## How to install a skill

1. Download this repository (green **Code** button, then **Download ZIP**), or clone it.
2. Copy the skill's whole folder, for example `skills/public/x-video-clipping/`. Keep the folder name and every file in it.
3. Add the folder to your AI:
   - **Grok Bot:** add a skill and upload the folder.
   - **Claude:** copy the folder to `~/.claude/skills/` (or your project's `.claude/skills/`), or add it to a Project.
   - **ChatGPT:** add the folder to a project, or upload its files.
   - **Cursor:** copy the folder to `.cursor/skills/` in your project.
4. Start a new chat and say hi. It will walk you through setup.

Your setup answers are saved outside the skill folder, in `.ai-skill-profiles/<skill-name>.md`. Never paste a password or a token into the chat.

More host details are in [PUBLIC-SKILLS-GUIDE.md](PUBLIC-SKILLS-GUIDE.md).

## Licence

© 2026 ELISA COLLETE MARKETING MANAGEMENT SOC LLC. Free for your own use. Please don't resell or repost the files.
