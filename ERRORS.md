# What do you see in Cloudflare?

**Have an error message?** Press Ctrl+F on Windows or Command+F on a Mac. On a phone, use Find on Page in your browser menu. Search for a few distinctive words like `entry-point`. Leave out names, numbers and timestamps. You can keep the whole log private.

**No error message?** Choose what happened.

- [It says Success, but I get 404](#homepage)
- [The homepage works, but another page or image is missing](#path)
- [The Cloudflare link works, but my domain doesn’t](#domain)
- [I saved a change and nothing happened](#missing)
- [The old page is still there](#stale)
- [It says Failed. Where’s the actual error?](#log)
- [Which settings should I be looking at?](#settings)
- [I only changed a sentence. How could it break?](#why)
- [I still need help](#help)

## Where to look

Open the [Cloudflare dashboard](https://dash.cloudflare.com/) → **Workers & Pages** → your project. The address Cloudflare gave you tells you which instructions to use. If you only know your own domain, look for the product label in the project list.

| What you have | Where to see what happened |
|---|---|
| **Pages** · address ends in pages.dev | **Deployments → View details → Build log** for the change you made |
| **Worker** · address ends in workers.dev | **Deployments → View Build History** near the bottom → choose the attempt. If you see **Builds**, open it directly. |

A **build** turns the files you edit into finished pages. A **deployment** makes a version available. **Production** means the version visitors normally see. **Preview** means a separate test address.

<a id="homepage"></a>

## Success, but the homepage says 404

404 means the address you opened has no page there. A successful upload can still contain the wrong files.

1. Open the project's **production** link in a private window. Try just the address through `.dev`, with nothing after it. Use the address Cloudflare shows you, not one you guessed. If that works, check [one broken link](#path) or [your domain](#domain).
2. In GitHub, open the version of the site you meant to publish. Click **src → pages**. For a simple Astro homepage, look for **index.astro** or **index.md** in lowercase. If the only file is **hello.astro**, try adding `/hello/` to the address. If it opens, you found the page! To keep that address and add a homepage, create a separate **index.astro** in the same folder.
3. If the homepage file is there, look in the build log for `index.html`. A line like `/index.html` is evidence that Astro made the homepage. The finished folder usually isn't on GitHub. Don't upload it by hand.
4. If Astro made the page, check [which folder Cloudflare published](#settings). If you see no evidence of a homepage, check the selected branch and starting folder before editing any commands.

**Check your fix** by opening the same production address after the new attempt succeeds. If the site generates pages when someone visits, or deliberately lives under a path like `/blog/`, a missing static index alone tells you very little.

<a id="path"></a>

## One page or picture gives 404

Open the broken address directly. Compare every capital letter with GitHub. For example, a picture at `public/Cat.jpg` normally appears at `/Cat.jpg`. Both `/cat.jpg` and `/public/Cat.jpg` can fail. If the direct address works, correct the link on the page. If the file is missing on GitHub, upload it to the right folder first.

<a id="domain"></a>

## My own domain fails

If the production link works, leave the build alone. In Cloudflare, check **Custom domains** for Pages or **Settings → Domains & Routes** for a Worker. Look for the exact address and its status. `www.example.com` and `example.com` are separate names. If only one works, check whether both are listed. If you see Pending, follow the verification instructions there. Keep existing DNS records until you understand what they serve.

<a id="missing"></a>

## No build appeared after my change

Open the file on GitHub. Are your new words there?

- **No.** If you used the GitHub website, check that you confirmed **Commit changes**. If you used GitHub Desktop, look for **Commit** and then **Push origin**. A commit records a version. Push sends it to GitHub.
- **Yes.** Note the branch name above the files and the short code beside your change in the commit history. Find that code in Cloudflare's build history. If it’s absent, check which repository and production branch Cloudflare watches. Check automatic builds and any rules limiting which folders trigger a build. If your change is in a pull request, it may still be waiting to be merged.

If Cloudflare says it cannot access the repository, see [repository access](#access). Changing the build command won’t make a missing attempt appear.

<a id="stale"></a>

## Success, but I see old text

Compare the short code for your change with the code on the **live production deployment**. A newer preview or a failed attempt can leave the old page live. Open the successful attempt’s own link if available. If that has the new text, compare the branch and address with production. If production is current in a private window only, refresh the original tab. If only your custom domain is stale, [check its destination](#domain) before clearing caches.

<a id="log"></a>

## Failed · exit code 1 · command exited · build failed

These lines tell you the job stopped. Scroll **up** from the last line to the nearest block of errors. Look for a filename, a folder, or words like `not found`. Start with the first specific error in that block.

For example, if you see **Missing script: build** and then **exit code 1**, search this page for **Missing script**. Changing the exit code won't fix it.

## Error message directory

Wording varies. Match a fragment. Before changing a setting, take a screenshot for yourself. Change one thing, then check the next attempt. A GitHub edit usually triggers one automatically. For a dashboard change, use **Retry build** or **Retry deployment** on the intended revision if needed.

<a id="access"></a>

### Repository not found · failed to clone · authentication failed

Cloudflare may not have been able to get the files. Check that the linked GitHub owner and project name are correct. In GitHub, open **Settings → Applications → Installed GitHub Apps** and check the Cloudflare app’s repository access. An organization owner may need to do that. Keep the repo private. If the log mentions a *build token*, see below instead.

### ENOENT · could not read package.json · no such file or directory

Look at the filename at the end of the message. If it’s **package.json**, open GitHub. How many folders did you click to reach that file? None means the repository root. If you opened **website** first, the starting folder is usually `website`. See [settings](#settings). If the message names a different file, look for that exact spelling in GitHub.

### Missing script: build

Cloudflare found a package.json, but the command it tried isn’t listed there. Open that file on GitHub and look for **scripts**, then **build**. A simple Astro project usually has `"build": "astro build"` inside scripts. If it’s already there, check whether Cloudflare started in another folder. If the file has a different command, check the project’s own instructions before adding one.

### astro: not found · cannot find package 'astro' · command not found

Check which program the message names. For Astro, look for **astro** in the dependencies or devDependencies of package.json. Look earlier in the log for an installation failure. If you find one, address it first. Installing something on your laptop won't install it on Cloudflare.

### EBADENGINE · unsupported engine · requires Node.js

Node runs Astro during the build. Find the **required** version and the **current** version in the log. A warning alone may be harmless. If the build stopped over the version, choose a supported version in Cloudflare’s **build** settings using `NODE_VERSION`. Check any existing .node-version or .nvmrc file too. This kit works with Node 24.24.0. Other projects can differ.

### npm ci · lockfile out of date · ERR_PNPM_OUTDATED_LOCKFILE

The list of requested tools and the saved list of exact versions may disagree. Check the last GitHub change for **package.json** and the matching lockfile, such as **package-lock.json**. If someone changed dependencies, ask them to commit both matching files using the project’s usual package manager. Keep the lockfile. A line mentioning npm ci by itself is routine.

### Could not resolve · module not found · failed to resolve import

If the missing name starts with a dot or slash, check that the file exists in GitHub, including capitals. If it’s a package name, look for it in package.json. If the message gives a file and line number, start with that file’s **History** on GitHub.

### Syntax error · unexpected token · expected closing tag

Open the named file and check the indicated line and the one above. Look for a missing quote, bracket or closing tag. For example, a literal opening brace in an Astro page can start a code expression. Compare the edit with the last working version before changing Cloudflare.

### Output directory not found · directory does not exist · no such directory

Find the folder Astro says it built in the log. Compare its last part with the [published folder](#settings). If Astro never finished, fix the earlier error first. Creating an empty folder can leave you with a successful upload and a 404.

### Missing entry-point · missing entry point · assets directory

This usually appears during a Worker deployment. Wrangler is Cloudflare’s upload tool. It needs to know what to upload. Check that the starting folder contains the intended wrangler.jsonc, wrangler.json or wrangler.toml. For a static site, compare its assets directory with the finished folder. Some sites specify that folder in the deploy command instead. If you expected Pages, verify the project type before adding another command.

### Worker name · name in your Wrangler configuration

Compare the Worker’s name in Cloudflare with **name** in the Wrangler file. For a simple Worker they should agree. The GitHub repository name can be different. If the deploy command contains `--env`, check that environment’s naming rules first.

### Build token · deleted or rolled · account_id

A build token gives Cloudflare permission to publish. If the log says the token was deleted or replaced, ask the account owner to select a valid build token under the Worker’s **Settings → Build**. For an account mismatch, check which Cloudflare account owns the Worker. Never paste a token into GitHub or a support post.

### Timed out · timeout · network error

See which step was running. For a one-off download failure, check [Cloudflare status](https://www.cloudflarestatus.com/) and retry the same revision once. If the same step repeatedly runs out of time, note the step and elapsed time. Repeated retries won’t explain it.

### Hydration · minify

Hydration makes parts of a loaded page interactive. Minifying makes files smaller. If the homepage itself gives 404, [check the address and upload first](#homepage). If the page opens and a button doesn’t work, the warning may matter. Save the exact wording and the name of the broken feature.

<a id="settings"></a>

## Which settings should I be looking at?

Open your project’s **Settings**. Look under **Build** for a Worker or **Builds & deployments** for Pages. These are comparison values for a simple, static Astro site using npm. Keep working commands for custom projects.

| Setting | Pages | Worker |
|---|---|---|
| Root directory, where the work starts | Folder containing package.json | Same, usually also contains Wrangler settings |
| Build command, what makes the pages | `npm run build` | `npm run build` |
| Where finished files go | Build output directory usually `dist` | Usually `./dist` in the Wrangler assets settings for this kit |
| Deploy command, what uploads them | Pages handles this | This kit uses `npx wrangler deploy` |

**Example** · If your project is in `website/package.json` and the finished file is `website/dist/index.html`, use `website` for the root and `dist` for the Pages output. Cloudflare already starts inside website. You don’t need to repeat it.

<a id="why"></a>

## I only changed a sentence. How could it break?

Saving a sentence can trigger the entire build again, including downloading tools and publishing the files. If the error happened during download, the build may never have read your sentence. If the error names the page and a line number, check the edit first. If it happened during upload, check the destination and permissions.

<a id="help"></a>

## I still need help

You can ask for help without sharing your repository. Copy the following and leave out anything private.

    I use Pages / Workers / unsure.
    The homepage shows ...
    My latest attempt is missing / failed / succeeded.
    The first specific error says ...
    It happened while downloading / building / uploading / unsure.
    The last thing I changed was ...

Remove private addresses, account details, tokens and secrets. Keep the full log and screenshots private.

[Cloudflare’s Pages troubleshooting](https://developers.cloudflare.com/pages/configuration/debugging-pages/) · [Worker troubleshooting](https://developers.cloudflare.com/workers/ci-cd/builds/troubleshoot/) · [Pages settings](https://developers.cloudflare.com/pages/configuration/build-configuration/) · [Worker settings](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/)
