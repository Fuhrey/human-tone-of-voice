Hey all, heads up: next sprint we're moving CI from Jenkins to GitHub Actions.

Why: the Jenkins server keeps running out of disk, nobody wants to keep maintaining the Groovy pipelines, and Actions is already free on our GitHub plan. So we'd be swapping a box we have to babysit for something we already get included.

Sam owns the migration, so questions, odd edge cases and "will my job still work?" go to Sam. If you know of a pipeline that does something unusual, tell Sam early so it doesn't surprise anyone halfway through the sprint.

Old Jenkins stays up read-only until the end of January. You can still look up past builds and logs there, but new builds will run on Actions.
