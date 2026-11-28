# Portable public skills

The folders under `skills/public/` follow the open Agent Skills format: one directory with a required `SKILL.md` file and any supporting `references/`, `assets/`, or `scripts/`. Keep the complete folder together when installing a skill.

## Supported hosts

| Host | Personal location | Project or workspace location |
|---|---|---|
| Codex | `~/.agents/skills/<skill-name>/` | `<repo>/.agents/skills/<skill-name>/` |
| Claude Code | `~/.claude/skills/<skill-name>/` | `<repo>/.claude/skills/<skill-name>/` |
| Hermes Agent | `~/.hermes/skills/<skill-name>/` | Add the repository's skill directory as an external skill directory |
| OpenClaw | `~/.agents/skills/<skill-name>/` or `~/.openclaw/skills/<skill-name>/` | `<workspace>/.agents/skills/<skill-name>/` or `<workspace>/skills/<skill-name>/` |

Start a new session after installing or updating a skill if the host does not detect the change immediately. Product-specific interface metadata under `agents/` is optional. Hosts that do not use it should ignore it and continue from `SKILL.md`.

## Personalize a skill

Each public skill works in generic mode and includes:

- `references/personalization.md`, which explains the setup interview and the information that improves that skill;
- `assets/user-profile-template.md`, which is copied and completed for one person, brand, or business.

Ask the agent:

> Use `<skill-name>`. Set up my profile before doing the task.

The agent should offer a short setup when no profile exists, ask only the questions that matter, and save the approved answers outside the installed skill folder. The recommended project-local path is:

```text
.ai-skill-profiles/<skill-name>.md
```

Add `.ai-skill-profiles/` to `.gitignore` when profiles contain private business or personal information. Never put credentials, tokens, cookies, private client data, or secret links in a profile. Use the host's secret or credential system instead.

## Portability boundary

The reasoning, writing, and planning parts of each public skill work without a specific vendor integration. Production steps depend on the tools available in the host. For example, a carousel skill can still produce the strategy, copy, and design specification when Canva is not connected, but it must not claim to have created a Canva design.

Public packages contain no Elisa-specific voice profile, private links, account identifiers, customer data, or internal metrics. Personal or business-specific editions remain only in the separate private source repository.
