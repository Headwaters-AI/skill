# Headwaters skill

The agent skill for Headwaters: tools for working in causal space.

- **Causal state** (`hwai state:*`): turn a task into a proof you can check at any moment.
- **Maestro** (`hwai maestro:*`): an upstream encoder that reads a state through a face and steers any decoder: choices, a decision model or a chat model.
- **Faces** (`hwai face:*`): masks on causal space, compiled from source texts, each encoding a taste and judgement.

The skill is in `skills/headwaters-ai/`. The repo is a plugin in two formats: `plugin.json` at the root follows the open [Agent Plugins](https://agent-plugins.org) 1.0 spec (the skill), and `.claude-plugin/` is Claude Code's (the skill and the hooks). Keep their `name` and `version` the same. The hooks in `hooks/` keep the directory's causal state in view (Claude Code through the plugin, Codex through `hooks/codex.toml`). `drafts/` holds working drafts of the skill; they are not loaded.

Install it:

- **Claude Code**, the skill and its hooks: `claude plugin marketplace add Headwaters-AI/skill`, then `claude plugin install headwaters-ai@headwaters-skill`.
- **Any other agent**, the skill only: `npx skills add headwaters-ai/skill`. For Codex's hooks, see `hooks/codex.toml`.

Install the CLI with `npm install -g @headwaters-ai/cli` (the command is `hwai`), then start from `skills/headwaters-ai/references/QUICKSTART.md`.
