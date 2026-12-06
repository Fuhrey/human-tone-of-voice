# human-tone-of-voice

A Claude skill for writing that doesn't read like a chatbot wrote it.

It covers the obvious tells (delve, tapestry, "it's not X, it's Y", "I hope this helps"), the subtle ones (significance inflation, ", highlighting the importance of..." tails, uniform sentence rhythm, tidy summary endings), and the newer ones people now spot by cadence: staccato one-liners, the "While X, it's important to note Y" seesaw, LinkedIn hook formulas, and Claude's own tics like "load-bearing" and "genuinely".

The main idea is that these tells are symptoms. They show up when there's nothing specific to say. So the skill asks for concrete material first and uses the tell list as a second pass, not as a synonym-swapping exercise.

## What's in here

| Path | What it is |
|---|---|
| `SKILL.md` | The skill itself |
| `references/ai-tells.md` | Full catalogue with sources: Wikipedia's "Signs of AI writing", the COLING 2025 "delve" paper, stylometry research, Hacker News and Reddit discussion |
| `scripts/check_ai_tells.py` | A checker that flags tells in any text: `python3 scripts/check_ai_tells.py draft.txt` |
| `evals/` | Six test cases in the `claude plugin eval` format |
| `eval-results/` | Outputs, grades and benchmarks from two rounds of testing |

## Install

Copy or symlink this folder into `~/.claude/skills/human-tone-of-voice`. It triggers on most prose-writing requests (emails, posts, bios, about pages, speeches, newsletters) and on requests to make text sound more human.

## Does it help?

Round 2 tested six tasks (LinkedIn post, about page, client email rewrite, Slack message, best-man speech, newsletter) on Opus 5.5 and Haiku 5.5, with and without the skill. One run each, so read it as a signal, not a verdict.

| | Opus + skill | Opus alone | Haiku + skill | Haiku alone |
|---|---|---|---|---|
| Checks passed | 98% | 89% | 100% | 93% |
| No invented facts or placeholders | 5/6 | 1/6 | 6/6 | 2/6 |
| Bold spans and headings | 1 | 15 | 1 | 1 |
| Bullet points | 0 | 17 | 0 | 8 |
| [Placeholders] left in | 0 | 8 | 0 | 0 |

Honest findings:

- Current Claude models already avoid most of the 2023-era vocabulary on their own. The skill's word lists rarely made the difference.
- The difference is in fabrication and format. Without the skill, the models invented anecdotes to sound human (a cow on a hike, a "tap Share" flow, overnight cron failures), left `[Name]` placeholders, and dressed short messages up with bold headings and bullets. With it, they built warmth from the facts they were given and asked for a real detail when one was missing.
- The skill costs about 5k extra tokens per answer.
- Known weak spots: Haiku's LinkedIn post is still a bit flat, and one Opus rewrite added a small unsupported claim.

## Sources

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- [Juzek & Ward, "Why Does ChatGPT 'Delve' So Much?" (COLING 2025)](https://aclanthology.org/2025.coling-main.426)
- [Stylometry recognizes human and LLM-generated texts](https://arxiv.org/abs/2507.00838)
- [Ask HN: How do people detect LLM-written text](https://news.ycombinator.com/item?id=47659807)
- [The Algorithmic Bridge: 10 signs of AI writing that 99% of people miss](https://www.thealgorithmicbridge.com/p/10-signs-of-ai-writing-that-99-of)
- [Developers Digest: Stop Claude saying "load-bearing"](https://www.developersdigest.tech/blog/stop-claude-saying-load-bearing)
- More in `references/ai-tells.md`.
