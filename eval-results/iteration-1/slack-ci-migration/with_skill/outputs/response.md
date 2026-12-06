Here's a version you can paste:

Heads up: next sprint we're moving CI from Jenkins to GitHub Actions.

The Jenkins server keeps running out of disk, and nobody wants to keep maintaining the Groovy pipelines. Actions is already free on our GitHub plan, so switching doesn't cost us anything.

Sam is running the migration. If your pipeline has odd steps, special secrets or anything else Sam might not know about, tell them early so it gets moved over properly.

Old Jenkins stays up read-only until the end of January, so past builds and logs are still there if you need to look something up.

Questions in the thread 👇

I left out sprint dates and any "what you need to do" steps since I don't have those. Worth adding if Sam has a plan for who migrates which repo.
