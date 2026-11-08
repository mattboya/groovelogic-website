# groovelogic.io

The Groove Logic website: plain HTML, CSS and JavaScript with no build step. Push to deploy.

## Layout

| Path | What's there |
|---|---|
| `*.html` | One file per page: home, four app pages, legal pages and `404.html` |
| `css/styles.css` | The whole design system. Tokens (colours, type, spacing, motion) live in `:root` at the top |
| `js/script.js` | Header, mobile menu, scroll reveal, hero effects, tile tilt, screenshot carousel and lightbox, legal-page contents, App Store campaign tags |
| `js/forms.js` | Sends the contact, support and Android waitlist forms to Formspree without leaving the page |
| `partials/` | The shared header, footer and analytics snippet |
| `templates/` | Page templates used by `scripts/new-app.py` |
| `fonts/` | Self-hosted Inter, Unbounded and JetBrains Mono (SIL Open Font License) |
| `img/` | The WebP images the pages use, `img/og/` share images, `img/icons.svg` feature icons |
| `design/icons/` | 1024px app icon masters (not published) |
| `_redirects` | Netlify rules that hide README, docs, scripts, partials, templates and design |
| `docs/visual-redesign-plan.md` | The design direction and the phase plan |

## Changing the header, footer or analytics

Edit a file in `partials/`, then run:

```sh
python3 scripts/sync-partials.py
```

This copies it into every page between the `<!-- partial:… -->` markers. Commit the updated pages.

## Adding an app

```sh
python3 scripts/new-app.py --slug beat-buddy --name "Beat Buddy" \
    --tagline "A metronome that listens." --accent "#ff8a00" \
    --description "Beat Buddy keeps time with you..." \
    --app-store "https://apps.apple.com/us/app/beat-buddy/id1234567890" \
    --tags iOS Swift Music
```

Use `--web <url>` instead of `--app-store` for a web app. The script creates the app page and a privacy-policy draft, adds the homepage tile, footer links, accent colour and sitemap entries, and syncs the partials. It then prints what's left to do by hand: icon, features, FAQ, screenshots, privacy text and share image.

## Settings that need your accounts

- **Cloudflare Web Analytics:** paste the site token into `partials/analytics.html`, uncomment the script and run the sync script.
- **App Store campaign links:** paste your App Store Connect provider token into `APP_STORE_PROVIDER_TOKEN` in `js/script.js`.
- **Android waitlist:** the waitlist forms post to the Formspree form whose ID replaces `WAITLIST_FORM_ID`.
- **Support URLs:** in App Store Connect, set each app's Support URL to `https://groovelogic.io/<app>#support`.

## Previewing locally

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.
