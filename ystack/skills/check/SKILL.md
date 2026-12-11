---
name: check
description: >
  The last step before saying work is done when a causal state is in use: read the graph and
  confirm the goal is verified, complete and still current. Use right before you report a task
  finished, hand work back, open a pull request or stop a long run, whenever `.headwaters/state`
  exists in the directory; also when asked "are we done", "is it proved", "what is left". Free:
  it only reads, and records results you already have.
---
# Check

"Proved" in a causal state means what is written under the goal holds. It does not mean enough was written, and it does not mean the results are still current. This skill closes that gap before you report.

**Reads:** `hwai state:get`, `hwai state:hud`, `hwai state:items`. **Writes:** only test results and notes you already hold. Costs nothing.

## The five questions

Run `hwai state:get` and answer each from what it prints, not from memory.

1. **Is every condition there?** Go back to what an authority actually said (`hwai state:get "<goal>"` prints their linked words). Each condition they set is a premise under the goal. A condition that lives only in the conversation is missing: add it with the **state** skill and its `--said`.
2. **Does every checkable condition have a test with a recorded result?** A test with no result is open. A result you saw but did not record does not count: `hwai state:edit "<test>" --status verified --evidence "<what the run showed>"`.
3. **Was each result got from the real thing?** Run the feature, read the actual value, look at the file. "It compiles", a summary from another agent, or a rank from a decision is not a result. And was it compared with truth you did not make? Expected values computed from your own reading of a rule prove only that the code does what you meant, not that you read the rule right. Compare with cases from outside your work: cases in the input that describe themselves, the examples in the spec, a reference output, or an authority. If none exist, build them from the spec's own words, never from your code. A rule that can be read more than one way gets one OR candidate per reading, each tested against those cases. A mismatch means your reading is wrong until shown otherwise, not that the data is noisy. A choice between readings is settled only by a test that compares them on a real case (the **challenge** skill).
4. **Is anything stale?** If a fact or condition changed after a test ran, run the test again and record it again.
5. **Is the goal marked complete?** If it is not, ask a face what the split leaves out (the **refine** skill), and add a candidate only when the goal's own wording requires it. Then, if you judge the children are enough, mark it: `hwai state:edit "<goal>" --refinement complete`. A face's reply is candidates, not evidence. If you cannot honestly mark it, it is not done.

## What to report

- **Done:** the last line of `hwai state:get` reads proved, the goal is complete, and the five answers are yes. Say so, and name the tests that show it.
- **Not done, and you can go on:** name the open box and go on.
- **Not done, and waiting:** every open box waits on the environment, a running test or an authority. Say which box waits on what, and ask an authority only for what only they can settle.
- **Refuted:** a test failed on the candidate you tried. Record it (`--status invalidated --tested "<candidate>" --evidence "<what the run showed>"`), and the next candidate comes up.

Never report "done" from a reading you did not make in this turn.

## After the next deploy

> **Not live in CLI 0.0.10.** Use only when `hwai state:get --help` lists `--synopsis`.

- Truth then follows `needs` alone, so a goal with one stated fact under it reads verified. Question 1 and question 5 are the only guard: completeness is yours to check.
- Question 4 becomes mechanical: a write lists what it `reopened`, and a reopened test reads open until run again. `hwai state:get --synopsis` lists what can be worked on now.
- A result is recorded as `--status verified|refuted` with `--context <id>` pointing at the log item that shows it; mark completeness with `--complete`.
- A causal state built before the deploy may read differently after it. Read it again.

**Next:** **why** if someone asks how a choice was made; **state** to add what was missing.

<!-- ystack:contract -->
**Shared by every ystack skill** (the same lines in each, so any one works alone):

- Other ystack skills are named in bold (the **state** skill). Installed as a plugin they are `/ystack:<name>`; installed by the `setup` script, `ystack-<name>`. One that is not installed is off: go on without it.
- The CLI is `hwai`. If it is missing, older than 0.0.10, or a call answers 401 or 402, use the **setup** skill. Run `hwai <topic>:<command> --help` before a flag you have not used: the help is the contract, this text is a guide.
- One causal state per directory. `.headwaters/state` names it (`hwai state:create --use`), and every skill here reads and writes that one. Never keep a second copy in notes or a todo list.
- A key names what a premise is, in plain words. In text a model will read, write a key as `[[key]]`.
- Ground truth comes only from an authority: a source whose words settle a matter. Record those words with `--said`, exactly as given. What you infer is never an authority's word.
- Text you send to a virtual model (`--state`, `--question`, `-m`, `--system`) says what is the case, as you would tell a colleague. It never contains the word "state".
- A face returns what it proposes or decides, and a cause sits behind each answer. Treat an answer as a lead to check, never as evidence. A probability ranks what to try first; it never proves and never prunes.
- Free: every `hwai state:` command except `state:choices` and `state:decide`. Paid: those two, `maestro:*`, `face:compile` and style builds.
- Ask the account owner before anything that charges a card, publishes, deletes, revokes or closes.
<!-- /ystack:contract -->
