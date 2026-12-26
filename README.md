# Astro Checkup

**Your site worked yesterday. Today it says 404.** Start here before changing Cloudflare settings or rebuilding your site from scratch.

[Download the kit](https://github.com/anotherpanacea-eng/astro-checkup/archive/refs/heads/main.zip) · [Troubleshoot without Python](GUIDE.md) · [Start a new website](GUIDE.md#new)

## Check a site you already have

You can keep the source private. **diagnose.py** reads local project files, prints its findings and stops. No install beyond Python 3.9+, no GitHub login for the checker, no uploads, no build, no writes to the site. Keep it outside your project.

1. Download and extract this kit. If you already have your website on your computer, use that folder. Otherwise, on GitHub open **your website's** repository, select the branch Cloudflare uses and choose **Code → Download ZIP**. Extract that ZIP too. The two folders should stay separate.
2. Open a terminal in the **kit** folder, the one containing **diagnose.py**. On Windows open the folder in File Explorer, type `cmd` into the address bar and press Enter. On Mac open Terminal, type `cd` and a space, drag the kit folder in and press Return. On Linux right-click inside the folder and choose Open in Terminal.
3. Run one command from the table. If the command isn't found, install [Python 3](https://www.python.org/downloads/) and reopen the terminal.

| Windows | Mac or Linux |
|---|---|
| `py -3 -I diagnose.py` | `python3 -I diagnose.py` |

4. When asked for a path, paste the full path to **your website folder**, usually the one that contains package.json. Windows has **Copy as path** on right-click. On Mac select the folder in Finder and press Option-Command-C. Press Enter.
5. Type `pages` if your Cloudflare address ends in pages.dev, or `worker` for workers.dev. Unsure? Press Enter.
6. Read the first **CHECK** line. Each is a clue. Confirm it against the [guide](GUIDE.md) before changing anything. You can also open **README.html** offline.

For example, “Local dist exists without index.html” means there’s a folder of finished pages, but the usual homepage is missing. An entirely absent dist folder is normal in a GitHub download. Cloudflare builds its own copy.

**No flags and still broken?** Check the branch and short commit code on GitHub against Cloudflare’s live deployment. Then test the Cloudflare address separately from your own domain. [Walk through the checks](GUIDE.md#my-site-broke-where-do-i-look-first).

### What stays private

The checker looks at filenames, package.json, Astro and Wrangler settings and whether a local homepage exists. It may print relative subfolder names. It doesn't need .env files, account credentials or a remote repository address. Review any output before sharing it. Never post private code, tokens or unedited logs to a public issue. Use an extracted local folder if you want to avoid cloud-synced storage.

It reads simple settings as text. Comments, computed settings, monorepos, adapters, generated routes and custom build scripts can fool it. It cannot see Cloudflare’s dashboard, DNS, the deployed files or unpushed changes on another computer.

### Other tools in this kit

- **check.py** makes a web request to a public URL you give it and checks for a phrase locally. The site can see the request.
- **preview.py** downloads npm packages and builds the bundled example in a temporary folder. Use only with this starter.
- **site/** is an independent, one-page Astro example. Do not copy it over your current site. Follow the [setup guide](GUIDE.md#new) and edit **home.txt**.

### For repeat use

Run `python3 -I diagnose.py "/path/to/site" --host worker` or use `--host pages`. Exit codes are 0 for no flags, 1 for items to review, 2 for an incomplete check. Run the offline tests with `python3 -m unittest -v`.
