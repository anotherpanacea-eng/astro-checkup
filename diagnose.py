"""Offline Astro checkup. Run with Python 3.9+ from outside the site."""
import argparse
import json
import os
from pathlib import Path
import re
import sys

# Optional shortcut for repeat runs. Leave empty to choose each time.
MY_FOLDER = r""

SKIP = {".git", "dist", "build", "node_modules", "vendor", "coverage"}
CONFIGS = ["astro.config." + ext for ext in ("mjs", "js", "ts", "mts", "cjs", "cts")]
ROUTES = {"index.astro", "index.md", "index.mdx", "index.html", "index.mdoc"}
LOCKS = {"package-lock.json": "npm", "pnpm-lock.yaml": "pnpm",
         "yarn.lock": "yarn", "bun.lock": "bun", "bun.lockb": "bun"}

def read(path):
    if not path.is_file() or path.is_symlink():
        return ""
    if path.stat().st_size > 1024 * 1024:
        raise ValueError("A settings file exceeds 1 MB. Check it manually.")
    return path.read_text(encoding="utf-8-sig")

def candidates(root):
    # Search for filenames only. Don't follow linked directories.
    for i, (folder, dirs, files) in enumerate(os.walk(root)):
        if i >= 500:
            break
        rel = Path(folder).relative_to(root)
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".")
                         and len(rel.parts) < 4 and not (Path(folder) / d).is_symlink())
        if "package.json" in files and (set(CONFIGS).intersection(files)
                                        or (Path(folder) / "src/pages").is_dir()):
            yield rel

def setting(text, key):
    # Literal hints only. Never evaluate the project's JS or TypeScript.
    hit = re.search(r"""(?:^|[\s,{])['"]?""" + key +
                    r"""['"]?\s*[:=]\s*['"]([^'"\n]+)['"]""", text)
    return hit.group(1) if hit else None

def inspect(root, host):
    issues = []
    def warn(message):
        issues.append(message)
        print("CHECK -", message)

    if not root.is_dir():
        print("I can't open that folder. Extract the ZIP first and check the path.")
        return 2
    manifest = root / "package.json"
    if not manifest.is_file():
        print("No package.json here. Cloudflare needs the folder containing that file.")
        found = list(candidates(root))
        for path in found[:8]:
            print("Try this subfolder (relative to your selection):", ascii(str(path)))
        if not found:
            print("Choose the project folder, usually one level above src.")
        return 2
    try:
        pkg = json.loads(read(manifest))
    except json.JSONDecodeError as error:
        print("Cannot read package.json. Check line", error.lineno, "column", error.colno,
              "for a missing quote, comma or bracket.")
        return 2
    if not isinstance(pkg, dict):
        print("Expected package.json to contain a settings object inside braces.")
        return 2
    def section(key):
        value = pkg.get(key)
        return value if isinstance(value, dict) else {}

    print("1. Can Cloudflare start here?")
    deps = {**section("dependencies"), **section("devDependencies")}
    if "astro" not in deps:
        warn("Astro isn't listed here. Is the site in a workspace subfolder?")
        for path in candidates(root):
            if path.parts:
                print("Possible site:", ascii(str(path)))
    build = section("scripts").get("build")
    if not isinstance(build, str) or not build.strip():
        warn('No build script. The usual entry under scripts is "build": "astro build".')
    elif build.strip() != "astro build":
        warn("Custom build script. Confirm it makes the site before changing it.")
    else:
        print("Found a build script that calls Astro.")
    managers = {tool for file, tool in LOCKS.items() if (root / file).is_file()}
    if len(managers) == 1:
        print("Usual Cloudflare build command:", next(iter(managers)), "run build")
    elif managers:
        warn("Several package managers have lockfiles. Check which one the build log uses.")
    else:
        warn("No lockfile here. Check the workspace root or commit the lockfile you use.")
    print("2. Is there a homepage?")
    cfg = next((read(root / n) for n in CONFIGS if (root / n).is_file()), "")
    server = setting(cfg, "output") in ("server", "hybrid")
    custom = (isinstance(build, str) and "--outDir" in build) or setting(cfg, "outDir") not in (None, "dist", "./dist", "dist/", "./dist/")
    if server or custom or re.search(r'\b(adapter|outDir|srcDir)\s*:', cfg):
        warn("Possible adapter, server or custom paths. Confirm the actual output in the build log. Keep your current settings.")
        custom = True
    if setting(cfg, "base") not in (None, "/"):
        warn("A base path may put the site below the main address. Check base in astro.config.")
    pages = root / "src/pages"
    if pages.is_symlink() or (root / "src").is_symlink():
        warn("Linked source directory skipped. Check the homepage by hand.")
    elif pages.is_dir():
        names = {p.name for p in pages.iterdir() if p.is_file()}
        if names & ROUTES:
            print("Found a conventional homepage in src/pages.")
        elif any(n.lower() in ROUTES for n in names):
            warn("Capitalization differs. Use lowercase index and extension on GitHub.")
        else:
            warn("No standard index page in src/pages. Check for a generated route or add index.astro.")
    else:
        warn("Missing src/pages. Check capitals, project folder and any custom srcDir.")
    if not custom:
        dist = root / "dist"
        if dist.is_symlink():
            warn("Linked output directory skipped.")
        elif (dist / "index.html").is_file():
            print("Local dist/index.html exists. It could be from an earlier build.")
        elif dist.is_dir():
            warn("Local dist exists without index.html. Check the latest build output.")
        else:
            print("No local dist folder. Normal for a download from GitHub.")
    print("3. Which files go online?")
    configs = [root / n for n in ("wrangler.jsonc", "wrangler.json", "wrangler.toml")
               if (root / n).is_file()]
    if len(configs) > 1:
        warn("Multiple Wrangler files. Confirm which one the deploy command reads.")
    wr = read(configs[0]) if configs else ""
    output = setting(wr, "pages_build_output_dir")
    assets = setting(wr, "directory") if re.search(r'\bassets\b', wr) else None
    if host == "unknown":
        print("Choose Pages for pages.dev or Worker for workers.dev to narrow this check.")
    if host == "worker" and output:
        warn("Found a Pages output setting. Confirm you selected the right Cloudflare product.")
    if host == "pages" and assets:
        warn("Found a possible Worker assets setting. Verify the project type.")
    if not custom:
        if host != "worker":
            print("Pages: check that the build output directory is dist.")
            if output and output.rstrip("/") not in ("dist", "./dist"):
                warn("Pages output setting differs from dist. Compare with the build log.")
        if host != "pages":
            if assets and assets.rstrip("/") not in ("dist", "./dist"):
                warn("Possible Worker assets folder differs from dist. Check the deployed folder.")
            elif not assets:
                warn("Could not confirm the Worker assets folder. Check Wrangler or the deploy command for dist.")
            else:
                print("Worker assets appear to point at dist. Compare the Worker name with the dashboard.")
    print("\nNext: compare GitHub's latest commit with the live deployment in Cloudflare.")
    print("I didn't run the build or contact either service. Settings inferred from text can be wrong.")
    print(len(issues), "item(s) to review." if issues else "flags in these local checks.")
    return int(bool(issues))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?")
    parser.add_argument("--host", choices=["pages", "worker", "unknown"])
    args = parser.parse_args()
    try:
        folder = args.folder or MY_FOLDER or input("Paste the extracted site folder path and press Enter: ").strip().strip("\"'")
        if not folder:
            print("No folder selected.")
            return 2
        host = args.host or ("unknown" if args.folder else input(
            "Type pages for pages.dev, worker for workers.dev, or press Enter if unsure: ").strip().lower())
        root = Path(folder).expanduser().resolve()
        if root == Path(root.anchor) or root == Path.home():
            print("Select a project folder, not the entire disk or home folder.")
            return 2
        return inspect(root, host if host in ("pages", "worker") else "unknown")
    except (ValueError, OSError, RuntimeError):
        print("Could not read the project. Check permissions, file size and UTF-8 text encoding.")
        return 2
    except (EOFError, KeyboardInterrupt):
        return 2

if __name__ == "__main__":
    sys.exit(main())
