# Setup (5 minutes)

1. Create a PUBLIC repo named exactly like your GitHub username.
2. Replace YOURNAME in README.md with your username
   (`bash setup.sh your-username`, or Find & Replace in any editor).
3. Edit the About / Tech stack / Connect sections.
4. Push everything to `main`.
5. Repo Settings > Actions > General > Workflow permissions > "Read and write permissions".
6. Actions tab > run each workflow once with "Run workflow":
   - "Generate contribution snake"  (creates the `output` branch, run this first)
   - "Update README sections"

## Optional: WakaTime
1. Free account at wakatime.com, install the plugin in your editor.
2. Get your API key from wakatime.com/settings/api-key.
3. Create a GitHub personal access token (classic, `repo` scope).
4. Repo Settings > Secrets and variables > Actions, add:
   WAKATIME_API_KEY and GH_TOKEN.
   (If you skip this, delete the "Coding time" section from README.md and .github/workflows/waka.yml.)

## Optional: latest blog posts
Set FEED_URL in .github/workflows/update.yml (dev.to, Hashnode, Medium or any RSS feed).
Otherwise delete the "Latest posts" section from README.md.
