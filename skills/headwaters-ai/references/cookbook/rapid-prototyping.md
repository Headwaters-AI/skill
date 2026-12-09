# Cookbook: rapid prototyping

The user sets one loose goal, you build fast, and they react to what they see, in any order and at any level of detail. The causal state is the living design: every comment becomes a premise where it belongs, so nothing they say is lost and the build stays in step with the design in their head. Full page: https://docs.headwaters.ai/cookbook/rapid-prototyping

## Loop

1. Add the goal: `hwai state:add "<goal>" "<their words>" --kind goal --said "<their words>"`.
2. Sketch and build the smallest version that runs (`state:refine` for the first sub-goals), then show it.
3. File each comment with the user's words (`--said`):
   - a small fix: a new premise under the part it touches (`--and "<part>"`);
   - a new idea: a sub-goal, or an alternative (`--or "<choice>"`);
   - a big shift: a new goal above the work it changes, then move the affected branches under it (`state:edit "<branch>" --and "<new goal>"`) and invalidate what it replaces;
   - a preference: a fact the rest of the tree reads (`--on`).
4. Before each step, ask the tree what is next (`hwai state:get`, `hwai state:hud`), build it, verify it with a test where you can, and show the user again.

## Rules

- Never drop a comment. If it is not in the tree, it was not heard.
- Do not make the user organize their comments; that is your job.
- Pair it with `me-dev` (references/cookbook/me-dev.md) to settle small taste calls yourself.
