# Fieldnotes

A website you can keep up to date with a spreadsheet and a folder of text files. The example is a short course in political philosophy. You can use the same layout for interviews, biographies or a reading group.

[Download the interactive demo](https://github.com/anotherpanacea-eng/astro-checkup/raw/refs/heads/main/Fieldnotes-demo.html) and open the saved HTML file in your browser. Try searching for **visiting cards**. The demo is a snapshot of the example. Editing the spreadsheet updates the site on the next build.

**Have a site already?** Try this in a separate repository first. Your current site and domain can stay where they are.

| I want to… | Open this |
|---|---|
| Change the site name, homepage or labels | [content/settings.txt](content/settings.txt) |
| Add or edit a profile | [content/people.csv](content/people.csv) |
| Write an article | [content/handbook](content/handbook) |
| Change the colors | [First few lines of book.css](src/styles/book.css) |
| Fix a failed deployment or a 404 | [Cloudflare error directory](https://github.com/anotherpanacea-eng/astro-checkup/blob/main/ERRORS.md) |

## Put a copy online

You need a GitHub account and a Cloudflare account. No terminal required. Start with the example content. Anyone with the public website address can read the published pages.

### 1. Make your own copy on GitHub

1. [Download Astro Checkup](https://github.com/anotherpanacea-eng/astro-checkup/archive/refs/heads/main.zip) and extract the ZIP. Open **astro-checkup-main → fieldnotes**. You should see **content**, **src** and **package.json**. Use this folder for the next steps. The separate **site** folder contains a different starter.
2. [Create a new GitHub repository](https://github.com/new). Call it **my-fieldnotes** or choose your own name. Choose **Private** if you want to keep your working files private. Leave README, license and .gitignore options off. Click **Create repository**.
3. Click **uploading an existing file**. From the extracted folder on your computer, drag the **content**, **src** and **tests** folders plus **package.json**, **package-lock.json**, **tsconfig.json** and **wrangler.jsonc** into that window together. You can include README.md too. Use a desktop browser. Click **Commit changes** to save.
4. At the top of the new GitHub repository, you should see **content**, **src** and **package.json** next to each other. If all you see is one outer folder, remember its name for the Root directory below. If you see only a ZIP, go back and upload the extracted files.

**Already copied the entire Astro Checkup repo?** Skip the upload. Set Cloudflare’s **Root directory** to `fieldnotes` and open that folder first whenever the instructions below mention editing files.

### 2. Connect Cloudflare

1. In the [Cloudflare dashboard](https://dash.cloudflare.com/), choose your account → **Workers & Pages → Create application → GitHub**. Choose **Worker** if offered a choice. If asked for a workers.dev subdomain, choose a public nickname you like.
2. Give Cloudflare access to your new repository and select it. If GitHub shows an installation screen, choose **Only select repositories**, select your copy and finish installation.
3. Expand the build settings if necessary. Use the following values. The Worker name comes from the file wrangler.jsonc. It can differ from the name you chose on GitHub.

| Cloudflare field | Value |
|---|---|
| Worker name | `astro-fieldnotes` |
| Production branch | The branch containing your files, usually `main` |
| Root directory | Leave at the default if package.json is at the top. Otherwise enter the outer folder name from step 1. |
| Build command | `npm run build` |
| Deploy command | `npx wrangler deploy` |

If that Worker name is taken in your account, choose another lowercase name, edit **name** in your copy of wrangler.jsonc to match, and commit before connecting. If you see **Build output directory**, you are in Pages setup. Go back and choose Worker for this walkthrough.

4. Click **Save and Deploy**. When it succeeds, open the production **workers.dev** link and bookmark it. You should see **Who gets to rule?** Search for **visiting cards**. The result should be W. E. B. Du Bois.

### 3. Make one small change

On **your copy** in GitHub, click **content → settings.txt → pencil**. Replace the words after `Headline =` with your own question. Keep each setting on its own line. Click **Commit changes**, then confirm on the production branch. Wait for Cloudflare to finish and refresh your bookmark.

If the words change, you have finished setup. Future edits use the same pencil and commit buttons. GitHub saves the files. Cloudflare turns them into pages each time.

## Add a person

For a quick test open **content → people.csv** on GitHub. Click the pencil. Go to the very end, start a new line and paste this whole line once.

```csv
arendt,Hannah Arendt,1906,Freedom,The Human Condition (1958),What makes a beginning possible?,Think of a time when you started something with other people.
```

Commit and wait for the build. Click **Philosophers → Browse all** or search for **beginning**. You should see Hannah Arendt at `/people/arendt/`. The homepage shows only the first three names. The directory follows spreadsheet order.

### Prefer a spreadsheet?

1. Open the latest **people.csv** on GitHub and download the raw file. Open it in Excel, Numbers or LibreOffice. It should have seven columns. Choose **comma** as the separator if asked.
2. Leave the first row exactly as it is. Each following row is one page. Type in the cells. Let the spreadsheet handle quotation marks. Inside a body cell, use a blank line between paragraphs.
3. Export just that sheet as **CSV UTF-8 (comma separated)** named **people.csv**. A workbook ending in .xlsx won't work.
4. Open the **content** folder on GitHub. Select **Add file → Upload files** and upload the new **people.csv** with the same name. Check the file path and commit. If you see people (1).csv, rename it first.

| Column | Meaning | Example for an interview |
|---|---|---|
| slug | Short, unique address using lowercase letters, numbers and hyphens. Keep it stable so old links work. | interview-014 |
| name | Page heading | A public display name |
| date | Date or year, displayed as text | 2025-03-11 |
| topic | One label used by the search filter | Neighborhoods |
| source | A short credit or reference, displayed as text | Interview 14, local history collection |
| summary | One sentence shown in lists | A shopkeeper remembers the old market. |
| body | Plain text on the page, also searchable | An approved excerpt or summary |

Only **slug** and **name** need values. Keep all seven columns. If editing raw CSV by hand, wrap any cell containing a comma or line break in double quotes. Double any quote marks inside that cell. This is easier in a spreadsheet.

## Write a handbook page

Inside **content → handbook** on GitHub, click **Add file → Create new file**. Name it **04-my-question.md**. Paste this example and commit.

```md
# Who should have a vote?

Start with a disagreement in your own town.

## Read together

Compare [Mill](/people/mill/) with [Rousseau](/people/rousseau/).
```

The first line supplies the page title. The blank lines separate paragraphs. The two # marks introduce a section. Files appear in filename order, so use 01, 02, 03 and so on. Keep filenames lowercase with hyphens and put them directly inside handbook. The filename becomes part of the address. Renaming it can break links.

The homepage, menu and library pick up the chapter automatically. To remove an example, delete its file on GitHub and commit. Update any links to pages you remove.

## Adapt it for interviews

In settings.txt, try **Directory = Interviews**, **Entry = Interview**, **Date label = Interview date** and **Source label = Credit**. Change the collection, headline and introduction too. Replace the sample rows, then replace the sample handbook chapters with your introduction, methods and subject guide. The internal folder and URL stay **people** so existing links keep working.

**Treat every entry as public.** Use a separate publication spreadsheet containing only approved text and credits. Leave out private notes, contact information, restricted transcripts and anything awaiting permission. A private GitHub repository can still produce a public site. Old commits and deployments may retain earlier versions.

This starter handles text. It doesn't host an audio player, manage permissions or provide private records. Search runs in the browser on the published text. The library page includes the full collection for that purpose. It is designed for a modest collection, especially summaries and excerpts.

## If a change fails

Open **Workers & Pages → your Worker → Deployments → View Build History** and choose the failed attempt. Look above the last line for the first error naming a file.

- **Two entries use…** Give each row its own slug.
- **Check the column count and quotes** Check the edited row and the row above it. A long body can span several lines. Export again as comma-separated UTF-8.
- **Must start with #** Put a single #, a space and a title on the first line of the Markdown file.
- **No new build or still seeing old words?** Compare your latest GitHub change with the live production version. See the [step-by-step error guide](https://github.com/anotherpanacea-eng/astro-checkup/blob/main/ERRORS.md).

To undo a text edit, open the file’s **History**, copy the last working text, return to the current branch and commit the restored text.

## For anyone maintaining the templates

The shared layout is [Book.astro](src/layouts/Book.astro). The files in [src/pages](src/pages) use it for the homepage, directory, individual entries, Markdown chapters and reference library. Astro builds ordinary static HTML. No database service, Python or AI is involved.

From the folder containing Fieldnotes’ package.json, with Node 24 and npm installed, run `npm ci`, then `npm test`, then `npm run build`. Run `npm run preview` and open the printed address. Rebuild after content edits. The finished pages are in **dist**. Deploy at the root of a domain or subdomain. Cloudflare's [Worker setup](https://developers.cloudflare.com/workers/ci-cd/builds/) and [build settings](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/) explain the hosting options.
