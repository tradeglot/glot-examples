# Contributing to Glot Examples

This project is in development. Every interface may still change before 1.0.

## Ways to help

| You want to | Do this |
| --- | --- |
| Ask a question or share an idea | Start a thread in [Discussions](https://github.com/tradeglot/glot-examples/discussions). |
| Find a first task | Pick an issue labeled [good first issue](https://github.com/tradeglot/glot-examples/labels/good%20first%20issue) and say in it that you are taking it. |
| Report a bug or an unclear text | Open an issue. Quote the file and, for code, the smallest input that shows the problem. |
| Fix a typo, a broken link or a small bug | Open a pull request directly. |
| Propose a larger change | Open an issue first so the maintainers can say whether it fits. |

## Rules for every pull request

- Sign the [CLA](CLA.md) once.
- Run `just check` before you push; CI runs the same checks.
- Write in standard English (US spelling). Numbers use the international format (4,116.40).
- One topic per pull request. Files under 400 lines, functions under about 80 lines.
- Trading content: no profit promises, and every statement about performance carries the risk. Nothing here lets AI place a real-money order or puts a language model in the real-time decision loop; changes that do are out of scope.

## Adding an example

1. Put the file in the folder of its category (`indicators/<category>/`, `strategies/<category>/` or `experts/`). A new category goes into `SECTIONS` in `scripts/examples_meta.py`.
2. Start it with the standard header: `glot 0.3`, a `///` description whose first sentence says what the script shows, then `/// Category:`, `/// Level:` (Beginner, Intermediate or Advanced) and `/// Features:` lines. Strategies and experts also say they are an example, not a recommendation, and that trading involves risk of loss.
3. Write the technique from its published formula, in your own words and code. Do not copy or translate code or text from other script libraries unless its license allows it and you keep the attribution.
4. Use only features defined in the public language specification.
5. Run `python3 scripts/build_index.py` to add it to the README index, then `just check`.

## Code of conduct

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md). In short: be respectful and specific, criticize designs, not people. Maintainers may hide or lock comments that are abusive, off topic or promotional (including signal selling and profit claims).
