Here's a draft you can post:

Hey all, heads up on CI: we're moving from Jenkins to GitHub Actions next sprint.

Why:
- The Jenkins server keeps running out of disk space, and it's become a recurring problem.
- Nobody really wants to keep maintaining the Groovy pipelines.
- GitHub Actions is already included in our plan, so it doesn't add any cost.

Sam is leading the migration, so bring questions about pipelines or timing to Sam.

Jenkins stays read-only until the end of January. You can still pull up old build logs and configs until then, but new work should go to GitHub Actions.

Let me know if you want it shorter or more casual.
