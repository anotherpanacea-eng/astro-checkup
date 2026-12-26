"""Build a private copy of the included starter. Never publish it."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import webbrowser

SITE = Path(__file__).resolve().parent / "site"
FILES = ["home.txt", "src/pages/index.astro", "package.json",
         "package-lock.json", "tsconfig.json"]

def preview():
    npm = shutil.which("npm")
    node = shutil.which("node")
    if not npm or not node:
        raise SystemExit("Install Node.js 24 LTS (includes npm), reopen the terminal and retry.")
    version = subprocess.check_output([node, "-v"], text=True).strip()
    if int(version.lstrip("v").split(".")[0]) < 24:
        raise SystemExit("You have Node " + version + ". Use the latest Node 24 LTS for this kit.")
    # Keep installed packages and generated files outside the upload folder.
    with tempfile.TemporaryDirectory(prefix="little-site-") as work:
        for name in FILES:
            source = SITE / name
            if not source.is_file():
                raise SystemExit("Missing " + str(source) + ". Extract the whole ZIP and retry.")
            target = Path(work) / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        if not (Path(work) / "home.txt").read_text(encoding="utf-8-sig").strip():
            raise SystemExit("Add a title on the first line of site/home.txt and save it.")
        env = dict(os.environ, ASTRO_TELEMETRY_DISABLED="1")
        for args, message in [
            (["ci", "--no-fund", "--no-audit"], "Downloading the tools. This may take a minute."),
            (["run", "build"], "Making the page.")]:
            print(message, flush=True)
            result = subprocess.run([npm, *args], cwd=work, env=env)
            if result.returncode:
                raise SystemExit("Stopped. Look for the first error above. See FAQ, Local preview.")
        page = Path(work) / "dist/index.html"
        if not page.is_file():
            raise SystemExit("No homepage was built. Check site/src/pages/index.astro.")
        print("Homepage built. Opening a private preview. If needed, open", page, flush=True)
        webbrowser.open(page.as_uri())
        input("Press Enter when done to remove this temporary copy. ")

if __name__ == "__main__":
    try:
        preview()
    except (OSError, UnicodeError, subprocess.SubprocessError) as error:
        raise SystemExit("Could not make the preview. " + str(error)) from None
    except (KeyboardInterrupt, EOFError):
        print("Preview closed.")
