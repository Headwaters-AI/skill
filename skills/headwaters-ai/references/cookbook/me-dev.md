# Cookbook: the user's developer face, `me-dev`

Build a private face that is the user as a developer, from what they wrote in this harness, so you can ask it taste questions while they are away: where code goes, how it looks, what to build first, which language to use. Their `me` face is them; `me-dev` is their developer taste. Full page: https://docs.headwaters.ai/cookbook/me-dev

## Steps

1. **Gather** what the user wrote: their messages in your session logs, the instruction files they wrote for you (CLAUDE.md, AGENTS.md, rules files), and their design notes, READMEs and reviews. You know where your own harness keeps these.
2. **Keep only the user's voice.** A face learns every word it reads as the face's own. From sessions keep only the user's messages, or compile whole sessions as threads with the user named in `--face-speaker`. Never compile your own replies as theirs.
3. **Scrub** API keys, tokens, `.env` contents, credentials, customer data and other people's names. Show the user a sample of what you kept and get their go before uploading.
4. **Create and compile:**

```bash
hwai face:create --name "Me, developer" --alias me-dev \
  --description "My taste as a developer: where code goes, how it looks, what to build first" \
  --specialty "Making my development decisions the way I would"
hwai face:compile me-dev --file session.txt --kind thread --face-speaker "<the user's name in the log>"
hwai face:compile me-dev --file CLAUDE.md --medium "technical documentation"
```

5. **Test** with three questions whose answers the user knows, and show them its answers beside theirs.

## Rules

- `me-dev` is private. Never publish or share it.
- Use it for taste, not facts: ask with `maestro:choices` or `maestro:decide --face @<user>~me-dev` where you would otherwise stop and ask the user.
- Keep the calls that matter for the user to review. When it gets one wrong, write the user's correction in the first person as a lesson and compile it in.
