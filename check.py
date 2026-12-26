"""Check a public page. No account access, uploads or file changes."""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urlsplit
from http.client import HTTPException

# Optional. Put your own public address and a distinctive phrase between
# the quotes, or leave these blank and answer the questions when you run it.
ADDRESS = ""
PHRASE = ""

class Words(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = None

    def handle_starttag(self, tag, attrs):
        if not self.skip and tag in ("head", "script", "style", "template"):
            self.skip = tag

    def handle_endtag(self, tag):
        if self.skip == tag:
            self.skip = None

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

def tidy(text):
    return " ".join(text.split()).casefold()

def check(address, phrase):
    url = urlsplit(address)
    if (url.scheme not in ("https", "http") or not url.hostname or
            url.username is not None or url.query or url.fragment):
        print("Paste a full public link starting with https:// without login, ? or #.")
        return 1
    try:
        with urlopen(Request(address, headers={"User-Agent": "LittleSiteCheck/1.0"}),
                     timeout=15) as page:
            print("HTTP", page.status, "at", page.geturl())
            if page.headers.get_content_type() != "text/html":
                print("This isn't an HTML page. Check the address.")
                return 1
            words = Words()
            words.feed(page.read(2000000).decode("utf-8", "replace"))
            words.close()
    except HTTPError as error:
        print("HTTP", error.code, "at", error.geturl())
        if error.code == 404:
            if urlsplit(error.geturl()).path in ("", "/"):
                print("Homepage missing. See FAQ, Home gives 404. Check the last live upload and dist/index.html.")
            else:
                print("Try the homepage first. Then check the spelling and capitals in the path.")
        elif error.code in (401, 403):
            print("Access blocked. Try the link in your browser. This check cannot sign in.")
        else:
            print("Check the same address in your browser and look at Cloudflare's latest deployment.")
        return 1
    if not tidy(phrase):
        print("Page answered. Without a phrase I can't tell which version it is.")
    elif tidy(phrase) in tidy(" ".join(words.parts)):
        print("Found your phrase in the page text.")
    else:
        print("Phrase missing. Check the address and commit. See FAQ, Old text.")
        return 1
    return 0

if __name__ == "__main__":
    try:
        address = ADDRESS or input("Public link, including https:// (no secrets): ").strip()
        phrase = PHRASE or input("A few words from the new paragraph (Enter to skip): ")
        raise SystemExit(check(address, phrase))
    except (ValueError, OSError, HTTPException) as error:
        raise SystemExit("Could not reach that page. Try it in a browser. " + str(error)) from None
    except (KeyboardInterrupt, EOFError):
        print("Stopped.")
