# Challenge a reading

A test you design to confirm your own reading can only confirm it. A challenge is a test your reading can lose: it names the rivals, says what each predicts on a real case, and then runs. The state chooses what to challenge, so you do not get to pick the easy one. It costs nothing.

## When

- A write or `hwai state:get` ends with **Challenge due: ... Challenge [[key]] head to head**. The state found it from its own shape: a choice settled without a test that compares its readings, a requirement or test rewritten after it was written, or many premises verified with no head-to-head test since. Take the premise it names, not another one.
- You are about to settle a choice between readings (an OR premise).
- You are about to mark verified something you inferred.

## The five steps

1. **Name the rivals.** The claim, and at least one reading that would make it false. Use the OR siblings when they exist; otherwise write the strongest rival yourself. A rival you would never pick is not a rival.
2. **Find cases that separate them, in the given input.** Real rows, files, records or examples that came with the task, never fixtures you wrote. A case counts only if the rivals predict different outputs on it. Prefer cases that describe themselves (labels, examples, stated totals), from every kind of input the claim covers.
3. **Write each rival's prediction before you run anything,** in the test premise's value: the case, and what each rival says the output will be. Never edit these after the run.
4. **Run the real build on those cases.** Record the exact command and its unedited output, or the path of a file that holds it, as the evidence. A summary of what you saw is not evidence.
5. **Read the verdict.** One of three:
   - **Matches exactly one rival:** verified for that rival, refuted for the others. If the winner is not your code's reading, change the code and run the challenge again.
   - **Matches none:** your build is wrong. Fix it and run again.
   - **Inconclusive:** no real case separates them, or the output fits more than one. Nothing is settled. Say which case would settle it, look for it in the input once more, and ask an authority if it is not there.

Record it as a test that reads every rival, so the state can see it was head to head:

```sh
hwai state:add "challenge: <claim, in a few words>" "<case: what rival A predicts; what rival B predicts>" --kind test --reads "<rival A>" --reads "<rival B>"
hwai state:edit "challenge: <claim, in a few words>" --status verified --tested "<winning rival>" --evidence "<command> -> <path of the raw output>"
```

Put the verdict on each loser as a test under it (`--and "<rival B>"`) with `--status refuted`. An inconclusive challenge gets no result: leave it open, and the state keeps saying the challenge is due.

## What never counts

- **Finding no rule against you.** "Nothing in the spec contradicts my reading" refutes no rival: it is inconclusive.
- **A case you made.** A fixture built from your own reading agrees with your reading.
- **A face's agreement.** A reply from a face or a ranking is a lead to check, never a result.
- **Moving the goalposts.** Changing the claim, the cases or the predictions after the run, or dropping a case that disagreed.

## What to report

For each challenge: the claim, the rivals, the cases, the verdict and the code change it caused. Say plainly when one was inconclusive and is still open.
