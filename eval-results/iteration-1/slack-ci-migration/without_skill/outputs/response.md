Here's a draft you can paste in:

---

Hey team, heads up: next sprint we're moving CI from Jenkins to GitHub Actions.

Why:
• The Jenkins server keeps running out of disk, and we're tired of babysitting it
• Nobody wants to maintain the Groovy pipelines (fair)
• GitHub Actions is already included in our plan, so it costs us nothing extra

Sam is owning the migration, so send questions, edge cases and "wait, what about my weird nightly job" to them. If you know about a pipeline that does something unusual, tell Sam now rather than when it breaks.

Old Jenkins stays up in read-only mode until the end of January, so you can still look up old builds and logs. After that it goes away.

Thanks!

---

If you have a specific start date for the sprint or a channel/thread where questions should go, drop it in and I'll add it.
