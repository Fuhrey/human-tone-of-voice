Here's a draft you can paste in:

---

Hey team, heads up: next sprint we're moving CI from Jenkins to GitHub Actions.

Why:
• The Jenkins server keeps running out of disk, and we keep losing time cleaning it up
• Nobody wants to maintain the Groovy pipelines (fair)
• GH Actions is already included in our plan, so it costs us nothing extra

@Sam is owning the migration, so send questions, edge cases, and "wait, what about my weird job" stuff his way.

Old Jenkins will stay up in read-only mode until the end of January, so you can still look at past builds and logs. No new builds will run there after the switch.

If you have a pipeline you know is fiddly or has special requirements, ping Sam this week so it gets on his list early. Thanks!

---

Swap in Sam's actual Slack handle so the mention works. If you know the exact cutover date, add it to the first line.
