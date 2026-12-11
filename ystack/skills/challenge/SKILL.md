---
name: challenge
description: >
  Put a claim in a causal state head to head with its rivals, on real input, and let the output
  decide. Use when a write or `hwai state:get` prints "Challenge due", before you settle a choice
  between readings of a requirement, and before you mark verified anything you inferred rather
  than were told. Free: it runs your own code and records results with free `state:` commands.
---
# Challenge

A test you design to confirm your own reading can only confirm it. A challenge is a test your reading can lose: it names the rivals, says what each predicts on a real case, and then runs. The state chooses what to challenge, so you do not get to pick the easy one.

**Reads:** `hwai state:get`, the input you were given. **Writes:** one test premise per challenge, its result, and the code change if you lose. Costs nothing.

## When

- A write or `hwai state:get` ends with **Challenge due: ... Challenge [[key]] ...**. The state found it from its own shape: a choice settled without comparing its readings, a requirement or test rewritten after it was written, or many premises verified with no head-to-head test since. Take the premise it names, not another one.
- You are about to settle a choice between readings (an OR premise).
- You are about to mark verified something you inferred.

## The five steps

1. **Name the rivals.** The claim, and at least one reading that would make it false. Use the OR siblings when they exist. Otherwise write the strongest rival yourself: "my reading is wrong here, because ...". A rival you would never pick is not a rival.
2. **Find cases that separate them, in the given input.** Real rows, files, records or examples that came with the task, never fixtures you wrote. A case counts only if the rivals predict different outputs on it. Prefer cases that describe themselves (labels, examples, stated totals), and cases from every kind of input the claim covers, not just the first one you met.
3. **Write each rival's prediction before you run anything.** In the test premise's value: the case, and what each rival says the output will be. Never edit these after the run.
4. **Run the real build on those cases.** Record the exact command and its unedited output, or the path of a file holding it, as the result's evidence. A summary of what you saw is not evidence.
5. **Read the verdict.** It is one of three:
   - **Matches exactly one rival.** Record the test as verified for that rival and refuted for the others. If the winner is not your current code's reading, change the code and run the challenge again.
   - **Matches none.** Your build is wrong. Fix it and run again.
   - **Inconclusive.** No real case separates the rivals, or the output fits more than one. Nothing is settled: the choice stays open. Say which case would settle it, look for it in the input once more, and ask an authority if it is not there.

Record the challenge as a test that reads every rival, so the state can see it was head to head:

```
hwai state:add "challenge: <claim, in a few words>" "<case: what rival A predicts; what rival B predicts>" --kind test --reads "<rival A>" --reads "<rival B>"
hwai state:edit "challenge: <claim, in a few words>" --status verified --evidence "<winning rival> matched: <command> -> <path of the raw output>"
```

Then put the verdict on the losers: a test under each losing rival (`--and "<rival B>"`) with `--status refuted --evidence "challenge: <claim, in a few words>"`. An inconclusive challenge gets no result at all: leave it open, and the state keeps saying the challenge is due.

Run `hwai state:add --help` and `hwai state:edit --help` first: the help is the contract.

## What never counts

- **Finding no rule against you.** "I searched the spec and nothing contradicts my reading" refutes no rival. It is inconclusive.
- **A case you made.** A fixture built from your own reading agrees with your reading.
- **A face's agreement.** A reply from a face, an auditor or a ranking is a lead to check, never a result.
- **Moving the goalposts.** Changing the claim, the cases or the predictions after the run, or dropping a case that disagreed.

## What to report

For each challenge: the claim, the rivals, the cases, the verdict, and the code change it caused. Say plainly when one was inconclusive and is still open.

**Next:** **check** before you say the work is done; **state** to add a rival or an authority's words.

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
