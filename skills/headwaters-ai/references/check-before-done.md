# Check before you say done

"Proved" in a causal state means what is written under the goal holds. It does not mean enough was written, and it does not mean the results are still current. Close that gap before you report a task finished, hand work back, open a pull request or stop a long run. It reads only, and costs nothing.

## The five questions

Run `hwai state:get` and answer each from what it prints, not from memory.

1. **Is every condition there?** Go back to what an authority actually said (`hwai state:get "<goal>"` prints the words linked to it). Each condition they set is a premise under the goal. A condition that lives only in the conversation is missing: add it, with their words in `--said`.
2. **Does every checkable condition have a test with a recorded result?** A test with no result is open. A result you saw but did not record does not count: `hwai state:edit "<test>" --status verified --evidence "<what the run showed>"`.
3. **Was each result got from the real thing, and compared with truth you did not make?** Run the feature, read the actual value, look at the file. "It compiles", another agent's summary or a decision's ranking is not a result. Expected values computed from your own reading of a rule prove only that the code does what you meant. Compare with cases from outside your work: cases in the input that describe themselves, the spec's examples, a reference output, or an authority. A rule that can be read more than one way gets one OR candidate per reading; a choice between them is settled only by a test that compares them on a real case (`challenge-a-reading.md`).
4. **Is anything stale?** A verification can expire (`--ttl` on the premise), and a write that changes a fact reopens what rests on it. `hwai state:get --synopsis` lists what can be worked on now: run each reopened test again and record it again.
5. **Is the goal's split complete?** If you have not judged it, ask a face what the split leaves out (see Refining a goal in `SKILL.md`), and add a part only when the goal's own wording requires it. Then mark it: `hwai state:edit "<goal>" --complete`. A face's reply is candidates, not evidence. If you cannot honestly mark it, it is not done.

## What to report

- **Done:** the last line of `hwai state:get` reads proved, the split is complete, and the five answers are yes. Say so, and name the tests that show it.
- **Not done, and you can go on:** name the open box and go on.
- **Not done, and waiting:** every open box waits on the environment, a running test or an authority. Say which box waits on what, and ask the authority only for what only they can settle.
- **Refuted:** a test failed on the candidate you tried. Record it (`hwai state:edit "<test>" --status refuted --tested "<candidate>" --evidence "<what the run showed>"`), and the next candidate comes up.

Never report "done" from a reading you did not make in this turn.
