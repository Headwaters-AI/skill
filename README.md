# Headwaters skill

The agent skill for Headwaters: tools for working in causal space.

- **Causal state** (`hwai state:*`): turn a task into a proof you can check at any moment.
- **Maestro** (`hwai maestro:*`): an upstream encoder that reads a state through a face and steers any decoder: choices, a decision model or a chat model.
- **Faces** (`hwai face:*`): masks on causal space, compiled from source texts, each encoding a taste and judgement.

The skill is in `skills/headwaters-ai/`. One source serves every build: the skill, and `hooks/hud.sh`, the one script every hook runs. The manifests around them are thin:

| build | manifest | what it brings |
|---|---|---|
| Agent Plugins 1.0 (any agent that reads [the open format](https://agent-plugins.org)) | `plugin.json` | the skill |
| Codex | `plugin.json`, its `extensions.com.openai` naming `hooks/codex.json`; `.agents/plugins/marketplace.json` | the skill and the hooks |
| Claude Code | `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`; `hooks/hooks.json` | the skill and the hooks |

The hooks keep the directory's causal state in view: the proof at session start, the HUD on each user message and during long runs, the last line at stop, claims released at session end. They never block, and with no `hwai` on the PATH they print nothing. Both harnesses take the same six events (SessionStart, UserPromptSubmit, PostToolUse, Stop, SubagentStop, SessionEnd); Codex allows SessionEnd 3 seconds at most, and it cannot hand the agent's shell a session name, so claims taken in Codex carry no agent and expire on their own (30 minutes by default). A Codex older than its Agent Plugins support reads `.claude-plugin/` and `hooks/hooks.json` instead, and `hud.sh` still names it Codex. The Agent Plugins format has no hooks, so other agents get the skill only. `hooks/statusline.md` covers Claude Code's status line, which a plugin cannot set.

Keep `name` and `version` the same in every manifest, and run `python3 scripts/check-plugin.py` after any change: it fails if a manifest points at a missing file or the manifests disagree. `drafts/` holds working drafts of the skill; they are not loaded.

Install it:

- **Claude Code**, the skill and its hooks: `claude plugin marketplace add Headwaters-AI/skill`, then `claude plugin install headwaters-ai@headwaters-skill`.
- **Codex**, the skill and its hooks: `codex plugin marketplace add Headwaters-AI/skill`, then `codex plugin add headwaters-ai@headwaters-skill`, then trust the hooks with `/hooks` in Codex.
- **Any other agent**, the skill only: `npx skills add headwaters-ai/skill`, or install the repo as an Agent Plugins plugin.

Install the CLI with `npm install -g @headwaters-ai/cli` (the command is `hwai`), then start from `skills/headwaters-ai/references/QUICKSTART.md`.
