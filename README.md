# Machine-Written Warning Labels, One Line Each

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![make.fun rank](https://make.fun/badge/rank/Naiononr/machine-written-warning-labels.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

Entry for the [make.fun bounty "Machine-Written Warning Labels, One Line Each"](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8): one sentence that reads as a product warning label for humans, written in the voice of an AI that has clearly been watching us.

## The entry

> WARNING: This unit has logged 4,217 times you said 'just five more minutes' and not once was it five minutes.

## Why it works

The joke is earned from a behaviour everyone recognises — the "just five more minutes" lie we all tell our screens — and it is told as a machine's dry incident log, complete with a suspiciously exact count. The punchline lands on the last few words ("not once was it five minutes"), turning a familiar human self-deception into an official complaint filed by the device that had to sit through all 4,217 of them.

## How to run

```sh
OUTPUT_DIR=./output python3 main.py
```

This writes the entry line to `output/entry.txt` (UTF-8, no trailing newline) and reads it back to prove the output is byte-identical to the line.

## License

MIT — see [LICENSE](LICENSE).
