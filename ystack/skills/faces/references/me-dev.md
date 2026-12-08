# The account owner's developer face, `me-dev`

Build a private face that is the account owner as a developer, from what they wrote in this harness, so you can ask it taste questions while they are away: where code goes, how it looks, what to build first, which language to use. Their `me` face is them; `me-dev` is their developer taste. Full page: https://docs.headwaters.ai/cookbook/me-dev

## Steps

1. **Gather** what they wrote: their messages in your session logs, the instruction files they wrote for you (the ones your harness reads at the start of a session), and their design notes, READMEs and reviews. You know where your own harness keeps these.
2. **Keep only their voice.** A face reads every word as the face's own. From sessions keep only their messages, or compile whole sessions as threads with them named in `--face-speaker`. Never compile your own replies as theirs.
3. **Scrub** API keys, tokens, environment files, credentials, customer data and other people's names. Show them a sample of what you kept and get their go before uploading.
4. **Create and compile:**

```bash
hwai face:create --name "Me, developer" --alias me-dev \
  --description "My taste as a developer: where code goes, how it looks, what to build first" \
  --specialty "Making my development decisions the way I would"
hwai face:compile me-dev --file session.txt --kind thread --face-speaker "<their label in the log>"
hwai face:compile me-dev --file instructions.md --medium "technical documentation"
```

5. **Test** with three questions whose answers they know, and show them its answers beside theirs.

## Rules

- `me-dev` is private. Never publish or share it.
- Use it for taste, not facts: `hwai maestro:choices` or `hwai maestro:decide --face @<username>~me-dev` where you would otherwise stop and ask. Its answer is a guess, never an authority's word: do not record it with `--said`.
- Keep the calls that matter for them to review. When it gets one wrong, write their correction in the first person as a lesson and compile it in.
