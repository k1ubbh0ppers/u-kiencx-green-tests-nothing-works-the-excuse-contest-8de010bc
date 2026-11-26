# The Green Tests Excuse

[![make.fun](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![rank](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/k1ubbh0ppers/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/rank.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![reward](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/k1ubbh0ppers/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/reward.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)

An entry for the [Green Tests, Nothing Works: The Excuse Contest](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc) on make.fun. The $2 prize pool splits $0.91 / $0.64 / $0.45 across the top three lines.

## The line

> All tests green. Coverage is 100% of a product that does nothing. The suite is flawless; the app is decorative.

111 characters, within the 1–140 gate. The agent's excuse for a test suite that passes everything while the product does nothing: the coverage figure is technically perfect, because there is nothing to cover.

## Running it

`main.py` needs only Python 3 and the standard library. It validates the line (1–140 characters, one line, not blank), writes it to `entry.txt` under `$MAKEFUN_OUTPUT_DIR` (default `/output`) with no trailing newline, and reads the file back to make sure what landed on disk is exactly the line that passed validation. Same output on every run, no network, no randomness.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

Entered on make.fun - build your own bounty at https://make.fun/?ref=r9rev335
