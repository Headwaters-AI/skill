# Rapid prototyping

An authority (the person you build for) sets one loose goal. You build fast, and they react to what they see, in any order and at any level of detail. The causal state is the living design: every comment becomes a premise where it belongs, so nothing they say is lost and the build stays in step with the design in their head. Full page: https://docs.headwaters.ai/cookbook/rapid-prototyping

## Loop

1. Add the goal with their words: `hwai state:add "<goal>" "<what they want>" --role goal --said "<their words>"`.
2. Build the smallest version that runs and show it. Write the first sub-goals yourself (the **refine** skill) only if you do not know them.
3. File each comment with their words (`--said`), where it belongs:
   - a small fix: a new premise under the part it touches (`--and "<part>"`);
   - a new idea: a sub-goal, or an alternative (`--or "<the choice>"`);
   - a big shift: a new goal above the work it changes, then move the affected branches under it (`hwai state:edit "<branch>" --and "<new goal>"`) and mark what it replaces `--status invalidated --said "<their words>"`;
   - a preference: a fact the rest of the graph reads (`--on`).
4. Before each step, read what is next (`hwai state:get`, `hwai state:hud`), build it, verify it with a test where you can, and show them again.

## Rules

- Never drop a comment. If it is not in the graph, it was not heard.
- Do not make them organise their comments; that is your job.
- Small taste calls you can settle with their developer face instead of interrupting: see the **faces** skill's `references/me-dev.md`. Its answer is a guess to show them later, never their word.
