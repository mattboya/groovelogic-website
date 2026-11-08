#!/usr/bin/env python3
"""Add a new app to the site in one step.

Creates <slug>.html and <slug>-privacy.html from templates/, then adds the app to:
the homepage tile grid, the footer (Apps and Legal), its accent colour in css/styles.css,
and sitemap.xml. Finally it runs sync-partials.py so the new pages get the header,
footer and analytics snippet.

Example (iOS app):
    python3 scripts/new-app.py --slug beat-buddy --name "Beat Buddy" \\
        --tagline "A metronome that listens." --accent "#ff8a00" \\
        --description "Beat Buddy keeps time with you..." \\
        --app-store "https://apps.apple.com/us/app/beat-buddy/id1234567890" \\
        --tags iOS Swift Music

Web app: pass --web "https://example.com" instead of --app-store.

Then follow the checklist the script prints (icon, screenshots, features, FAQ, privacy text).
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://groovelogic.io/"


def read(path):
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def write(path, text, crlf=False):
    path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--slug", required=True, help="URL name, lowercase with dashes, e.g. beat-buddy")
    ap.add_argument("--name", required=True, help='Display name, e.g. "Beat Buddy"')
    ap.add_argument("--tagline", required=True, help="One short line under the title")
    ap.add_argument("--description", required=True, help="The Description paragraph")
    ap.add_argument("--accent", required=True, help='Accent colour taken from the icon, e.g. "#ff8a00"')
    store = ap.add_mutually_exclusive_group(required=True)
    store.add_argument("--app-store", help="App Store URL (iOS app)")
    store.add_argument("--web", help="Web app URL")
    ap.add_argument("--tags", nargs="*", default=[], help="Tags for the homepage tile, e.g. iOS Swift Music")
    ap.add_argument("--category", default=None,
                    help="schema.org applicationCategory (default: UtilitiesApplication)")
    args = ap.parse_args()

    slug, name = args.slug, args.name
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        sys.exit("--slug must be lowercase letters, numbers and dashes")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", args.accent):
        sys.exit("--accent must look like #12ab9f")
    page, privacy = ROOT / f"{slug}.html", ROOT / f"{slug}-privacy.html"
    if page.exists() or privacy.exists():
        sys.exit(f"{page.name} or {privacy.name} already exists")

    ios = bool(args.app_store)
    app_id = re.search(r"id(\d+)", args.app_store).group(1) if ios else None
    cta_url = args.app_store or args.web
    url = SITE + slug
    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "MobileApplication" if ios else "WebApplication",
        "name": name, "description": args.tagline, "url": url,
        "image": SITE + f"img/{slug}-logo.webp",
        "applicationCategory": args.category or "UtilitiesApplication",
        "operatingSystem": "iOS" if ios else "Web",
        "installUrl": cta_url,
        "publisher": {"@type": "Organization", "@id": SITE + "#org", "name": "Groove Logic", "url": SITE},
    }, indent=2, ensure_ascii=False)
    json_ld = '    <script type="application/ld+json">\n' + "\n".join("        " + l for l in json_ld.splitlines()) + "\n    </script>\n"

    values = {
        "slug": slug, "name": esc(name), "name_url": quote(name), "tagline": esc(args.tagline),
        "description": esc(args.description), "meta_description": esc(f"{name}: {args.tagline}"),
        "cta_url": cta_url, "cta_label": "View on App Store" if ios else "Open Web App",
        "smart_banner": f'    <meta name="apple-itunes-app" content="app-id={app_id}">\n' if ios else "",
        "json_ld": json_ld, "date": datetime.date.today().strftime("%B %-d, %Y") if sys.platform != "win32"
        else datetime.date.today().strftime("%B %#d, %Y"),
    }

    def fill(template):
        text = (ROOT / "templates" / template).read_text(encoding="utf-8")
        return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], text)

    write(page, fill("app.html"))
    write(privacy, fill("privacy.html"))
    print(f"created {page.name}, {privacy.name}")

    # Homepage tile, at the end of the apps grid
    index, crlf = read(ROOT / "index.html")
    tags = "".join(f'                                <li class="tag">{esc(t)}</li>\n' for t in args.tags)
    badge = "Live on iOS" if ios else "Web app"
    tile = f"""                    <li class="reveal">
                        <a href="{slug}.html" class="app-tile" style="--accent: var(--accent-{slug})">
                            <div class="app-tile-art">
                                <img src="img/{slug}-logo.webp" alt="{esc(name)} App Icon" class="app-tile-icon" width="640" height="640" loading="lazy" style="view-transition-name: icon-{slug}">
                            </div>
                            <div class="app-tile-body">
                                <span class="status-badge">{badge}</span>
                                <h3>{esc(name)}</h3>
                                <p>{esc(args.tagline)}</p>
                                <ul class="app-tags" aria-label="Platforms and technology">
{tags}                                </ul>
                                <span class="app-tile-cta" aria-hidden="true">View app <span class="arrow">&rarr;</span></span>
                            </div>
                        </a>
                    </li>
"""
    grid = index.index('<ul class="apps-grid">')
    end = index.index("\n                </ul>\n", grid) + 1
    write(ROOT / "index.html", index[:end] + tile + index[end:], crlf)
    print("added homepage tile")

    # Footer links
    footer_path = ROOT / "partials" / "footer.html"
    footer, crlf = read(footer_path)
    for label, link in (("Apps", f'<li><a href="{slug}.html">{esc(name)}</a></li>'),
                        ("Legal", f'<li><a href="{slug}-privacy.html">{esc(name)} Privacy</a></li>')):
        start = footer.index(f'aria-label="{label}"')
        close = footer.index("                </ul>", start)
        footer = footer[:close] + f"                    {link}\n" + footer[close:]
    write(footer_path, footer, crlf)
    print("added footer links")

    # Accent colour after the last per-app accent in :root
    css_path = ROOT / "css" / "styles.css"
    css, crlf = read(css_path)
    accents = list(re.finditer(r"^    --accent-[a-z0-9-]+: #[0-9a-fA-F]{6};\n", css, re.M))
    pos = accents[-1].end()
    css = css[:pos] + f"    --accent-{slug}: {args.accent.lower()};\n" + css[pos:]
    write(css_path, css, crlf)
    print("added accent colour")

    # Sitemap
    sitemap_path = ROOT / "sitemap.xml"
    sitemap, crlf = read(sitemap_path)
    today = datetime.date.today().isoformat()
    entries = "".join(f"    <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in (slug, f"{slug}-privacy"))
    write(sitemap_path, sitemap.replace("</urlset>", entries + "</urlset>"), crlf)
    print("added sitemap entries")

    subprocess.run([sys.executable, str(ROOT / "scripts" / "sync-partials.py")], check=True)

    print(f"""
Next steps for {name}:
  1. Icon: export a 1024px PNG to design/icons/{slug}-logo.png and a 640px WebP to img/{slug}-logo.webp.
  2. Features and FAQ: replace the TODO cards and questions in {slug}.html.
  3. Screenshots: add them to img/{slug}/ and copy the carousel block from wakemate.html.
  4. Privacy: write the real policy in {slug}-privacy.html, then delete its noindex line.
  5. Share image: a 1200x630 img/og/{slug}.jpg, then point og:image at it on both pages.
  6. Preview with: python3 -m http.server 8000""")


if __name__ == "__main__":
    main()
