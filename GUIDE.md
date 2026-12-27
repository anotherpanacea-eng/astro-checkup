# Get one page online

**Already have a broken site?** [Find your error message or symptom](ERRORS.md). Keep your project and any commands you got working.\
**Building a searchable collection?** [Open the Fieldnotes starter](fieldnotes/README.md).

**Starting fresh?** [Make a new site](#new) in your browser. No terminal required.  
**Already published?** [Change a sentence](#edit) · [FAQ](#faq) · [Optional Python tools](#tools)

## My site broke. Where do I look first?

1. Open [Cloudflare](https://dash.cloudflare.com/) → **Workers & Pages** → your project. Copy the live address Cloudflare gives you. Open it in a private window. Keep the part through `.pages.dev` or `.workers.dev` and remove everything after it. That tests the front door.
2. In GitHub, open the project, choose the branch you edited and click the file you changed. Are your words there? If you edited on your computer, **commit** saves a revision there. **Push** sends it to GitHub. In GitHub Desktop, click **Push origin** if offered.
3. Find the short code beside that change in GitHub’s commit history, like `a81c2de`. In Cloudflare, look for the same code under **Deployments → View Build History** (Workers) or **Deployments** (Pages). A green check for yesterday’s change tells you nothing about today’s.

| What you find | What to do |
|---|---|
| No matching attempt | Check the linked repository, branch and automatic builds. [Missing change](#old) |
| Failed | Open that attempt. [Find the useful error](#failed) |
| Success, but the front door gives 404 | [Check the homepage](#home) |
| Front door works, another address fails | [Check the address](#address) |
| Page opens with yesterday’s words | [Compare versions](#old) |

**What happens between Save and seeing the page?** GitHub holds the files you edit. Cloudflare takes a copy and runs Astro to make the finished pages. That’s the *build*. Cloudflare then puts the finished pages online. That’s the *deployment*. The last step can succeed even if you gave it the wrong folder.

<a id="new"></a>

## Make a new site

Use this for a separate experiment. You’ll get one public page. You need a GitHub account, a Cloudflare account and the extracted ZIP on a computer. You can leave your domain and existing site alone.

### 1 · Put the files on GitHub

1. Extract the ZIP first. On Windows, right-click → **Extract All**. On Mac, double-click. Open **astro-checkup-main → site**. Leave the sample words alone for now.
2. Sign in to [GitHub](https://github.com/new). Create a repository named **little-site**. A repository is the folder GitHub keeps for you. Choose **Private**. Leave README, license and .gitignore options off. Click **Create repository**. Your finished webpage will still be public.
3. On the empty repository page, click **uploading an existing file**. Drag these **six items together** from inside **site** onto the browser window. Use a desktop browser and include the folder itself for **src**.

   - **src** (contains **pages → index.astro**)
   - **home.txt**
   - **package.json**
   - **package-lock.json**
   - **wrangler.jsonc**
   - **tsconfig.json**

4. Check that the upload list includes **src/pages/index.astro**. Click **Commit changes**. If asked, commit directly to the default branch. Write down its name, usually **main**.

**Checkpoint** · At the top of the GitHub project you should see **home.txt**, **package.json** and **src** alongside each other. If you see only a folder named **site**, use `site` for Root directory below. If you see only a ZIP, upload the extracted items now.

### 2 · Connect Cloudflare once

1. Sign in to the [Cloudflare dashboard](https://dash.cloudflare.com/). Choose your account → **Workers & Pages → Create application → GitHub**. Choose the Worker route if offered a choice. If asked to choose a workers.dev subdomain, pick an available account nickname. It will appear in your public address.
2. Authorize Cloudflare for **Only select repositories** and pick **little-site**. Confirm the installation if asked. Back in Cloudflare, select that repository and continue to setup.
3. Expand advanced settings if needed. Use these values for this example. Leave other settings at their defaults.

| Field | Value |
|---|---|
| Worker or project name | `little-site` exactly, matching wrangler.jsonc |
| Production branch | `main` or the branch you wrote down |
| Root directory | Leave at the repository root if package.json is visible there |
| Build command | `npm run build` |
| Deploy command | `npx wrangler deploy` |

If you see **Build output directory** instead of **Deploy command**, you’re on the Pages setup screen. Go back to the Worker setup for this example. [Existing Pages sites](#home) can stay on Pages.

4. Click **Save and Deploy**. Wait for success. Open the live **workers.dev** link Cloudflare provides. Bookmark it.

**Checkpoint** · You should see **Your name here** and a short paragraph. If you don’t, [start at the top](#get-one-page-online). Don’t add a custom domain yet.

<a id="edit"></a>

### 3 · Change a sentence

1. Go back to GitHub. Click **home.txt**, then the pencil. Replace the first line with your name or title. Put your introduction on the next line. A blank line starts another paragraph. Plain text works, including apostrophes and ampersands. Links won’t turn clickable automatically.
2. For your first test, add a sentence you’ll recognize, like “I made this on Saturday.” Click **Commit changes**, give the change a short name and confirm on the production branch. If GitHub requires a pull request, merge it before expecting a live change.
3. Watch for that change in Cloudflare. After it succeeds, refresh your bookmarked address and find the sentence. Remove it the same way.

**That’s the whole routine.** Next time, open home.txt on GitHub and click the pencil again. Edits you make on GitHub won’t update the ZIP on your computer.


## FAQ

<a id="home"></a>

### Home gives 404 even though the deployment succeeded

404 means the server couldn’t find a page at that address. For a basic static Astro site, check these in order. Change one thing at a time, save, then retry the build.

- **Source** · In GitHub, look for `src/pages/index.astro` or another homepage such as `src/pages/index.md`. Capitalization matters. A file called `hello.astro` usually creates `/hello/`. It won’t give you a homepage on its own.
- **Starting folder** · Cloudflare should run from the folder containing the site’s `package.json`. If GitHub shows `blog/package.json`, the root is `blog`. If it’s at the top level, keep the default.
- **Finished folder** · Look in the build log for `index.html` and the output location. The usual result is `dist/index.html`. You generally won’t see that file on GitHub. Astro generates it during the build.
- **Published folder** · Compare your settings with the matching row below. Keep custom settings if your project builds elsewhere.

| Project | Where to check | Ordinary static Astro setup |
|---|---|---|
| Pages · pages.dev | Settings → Builds & deployments or Build configuration | Build `npm run build` and output directory `dist`. No separate Worker deploy command. |
| Worker · workers.dev | Settings → Build and the repository’s Wrangler configuration | This kit builds with `npm run build` and deploys with `npx wrangler deploy`. In wrangler.jsonc, `assets.directory` points to `./dist`. |

If you see `output: 'server'`, a custom `outDir`, or a server entry point, your site may make pages on request or put them elsewhere. Preserve its configuration. The table assumes ordinary files prepared in advance.

<a id="failed"></a>

### The new change failed. Which line matters?

On Pages, open **Deployments → View details → Build log**. On Workers, open **Deployments → View Build History** and select the failed attempt. [Look up the error](ERRORS.md). Scroll up from the bottom past “command exited” to the first error that names a file, version or missing setting.

| Words in the log | First thing to check |
|---|---|
| Cannot find package.json | Is the root folder one level too high or low? |
| Missing script: build | Open package.json. Look under scripts for a build entry, usually `"build": "astro build"`. |
| Unsupported Node version | Node is the program that runs Astro. For this kit use Node 24. If needed set the **build** variable `NODE_VERSION` to `24.24.0` and retry. |
| Missing entry-point or assets directory | Worker setup. Check that wrangler.jsonc is beside package.json and that the build made dist. |
| Worker name mismatch | Match the name in wrangler.jsonc to the Worker name in Cloudflare. |
| A filename and line number | Open that file in GitHub and compare the latest change with the last working version. |

<a id="old"></a>

### Old text, or Cloudflare didn’t try to publish

Check the linked GitHub account and repository. Check **Settings → Build** on Workers or the branch controls under Pages settings. The production branch is the one that changes the public site. A preview can succeed without changing it. Check that automatic builds are enabled, that Cloudflare still has access to the repository and that any watch paths include the file you changed.

If the correct revision is live, try a private window and compare the Cloudflare address with your own domain. A failed new build can leave the previous page online. Avoid clearing every cache as a first step.

<a id="address"></a>

### Only one address fails

If the homepage works, try the exact path and capitalization created by Astro. This starter has only one page. If the Cloudflare address works but your own domain fails, check the domain attached to that project and its status in Cloudflare before editing any code. Don’t delete DNS records to experiment.

### Do I need to understand “hydration” or “minify”?

Hydration makes parts of a page interactive after they appear. Minifying shrinks files, for instance by taking out extra spaces. This starter sends ordinary HTML and styling with no browser JavaScript. You can skip hydration warnings while looking for a missing homepage.

### How do I undo a bad edit?

For a text change, open **home.txt → History** in GitHub. Browse the file at the last good revision and copy its text. Return to the current branch, edit home.txt, paste the good text and commit. This keeps the history. For settings changes, take a screenshot before editing so you can put the previous values back.

### What should I send someone who’s helping?

Copy this, fill in the blanks and remove private details. Never send passwords, tokens or a whole settings dump.

    Address I opened:
    What I expected / what appeared:
    Pages or Worker:
    GitHub branch and short commit code:
    Cloudflare commit code and result:
    Root, build command, output folder or deploy command:
    First specific error and two lines above it:

<a id="tools"></a>

## Optional Python tools

Skip this section if the browser steps worked. Neither script publishes anything or needs an account password.

**Open a terminal in astro-checkup-main**, the folder containing check.py. Windows users can open that folder in File Explorer, type `cmd` in the address bar and press Enter. On a Mac open Terminal, type `cd` followed by a space, drag the astro-checkup-main folder into Terminal and press Return. On Linux open a terminal in the folder.

| Task | Windows | Mac or Linux |
|---|---|---|
| Check Python | `py -3 --version` | `python3 --version` |
| Check a live page | `py -3 check.py` | `python3 check.py` |
| Local preview | `py -3 preview.py` | `python3 preview.py` |

If the first command fails, install [Python 3](https://www.python.org/downloads/) and reopen your terminal. Run one command at a time.

**Check a live page** · Paste a public URL, then a distinctive phrase from your latest paragraph. The script requests that page and follows redirects. The phrase stays on your computer. It checks the first 2 MB of HTML, ignoring case and extra spaces. It can’t see Cloudflare settings, run browser scripts or prove which revision is live. For repeat checks you can fill in ADDRESS and PHRASE between the quotes in check.py.

**Local preview** · Edit **site/home.txt** in a plain text editor and save as UTF-8. Use the included starter files only. Install [Node.js 24 LTS](https://nodejs.org/en/download) with npm, reopen the terminal and run the preview command. It downloads packages into a temporary folder, builds a copy and opens the result in your browser. Press Enter in the terminal when done. Repeat after edits. For download errors check your connection and try again. For missing files, extract a fresh copy alongside yours. Keep your edited text. To publish, copy the words to GitHub as in [step 3](#edit).

### Reference links

[Connect GitHub to Workers](https://developers.cloudflare.com/workers/ci-cd/builds/) · [Worker commands](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/) · [Pages build settings](https://developers.cloudflare.com/pages/configuration/build-configuration/) · [Pages debugging](https://developers.cloudflare.com/pages/configuration/debugging-pages/) · [Astro pages](https://docs.astro.build/en/basics/astro-pages/)
