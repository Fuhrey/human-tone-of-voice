Hi all, heads up on CI. We're moving from Jenkins to GitHub Actions next sprint, and Sam is running the migration.

Why now: the Jenkins server keeps running out of disk, and nobody wants to keep maintaining the Groovy pipelines. GitHub Actions is already included in our plan. No new spend.

What it means for you: the old Jenkins stays read-only until the end of January, so you can still look up past builds and configs. If there's a pipeline you depend on, ping Sam so it makes the list before the sprint starts. Anything else, Sam is the person to ask.
