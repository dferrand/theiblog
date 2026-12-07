from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, unquote

root = Path("public")
base = "https://dferrand.github.io/theiblog/"
prefix = "/theiblog/"
errors = []

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        self.links.extend(v for k, v in attrs if k in ("href", "src") and v)

for page in root.rglob("*.html"):
    content = page.read_text()
    if "livereload.js" in content or "10.0.0.148:1313" in content:
        errors.append(f"{page}: development URL")
    parser = Links()
    parser.feed(content)
    current = urljoin(base, page.relative_to(root).as_posix())
    for link in parser.links:
        url = urlsplit(urljoin(current, link))
        if url.netloc != "dferrand.github.io" or url.scheme not in ("http", "https"):
            continue
        if not url.path.startswith(prefix):
            errors.append(f"{page}: outside site prefix: {link}")
            continue
        target = root / unquote(url.path[len(prefix):])
        if not target.is_file() and not (target / "index.html").is_file():
            errors.append(f"{page}: missing {link}")

for source in Path("content/posts").rglob("*.md"):
    slug = source.parent.name if source.name == "index.md" else source.stem
    if not (root / "posts" / slug.lower() / "index.html").is_file():
        errors.append(f"Missing article: {source}")

if errors:
    raise SystemExit("\n".join(sorted(set(errors))))
print("Site links and article paths validated.")
