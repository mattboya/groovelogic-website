# Copy and conversion pass: home and app pages

A copy, conversion (CRO) and on-page SEO pass on `index.html`, `dj-bpm-assistant.html`, `dungeon-soundboard.html`, `wakemate.html` and `templates/app.html`. The pass used the `cro`, `copywriting`, `copy-editing`, `seo-audit` (with `references/title-tags.md`) and `schema` skills from coreyhaines31/marketingskills (MIT).

**Diagnosis (copywriting skill):** situation B, a real voice with rough patches. The site speaks in the first person as a one-person studio, with short, punchy app lines ("Your pocket DJ toolkit", "No more 'did you wake up?' texts"). Some lines were generic filler ("Crafting Intuitive Mobile Experiences", "Elevate…", "Seamlessly weave…", "the ultimate audio companion"). The pass keeps the voice, the title-case headings and the American spelling. It replaces the filler with facts from each app's code and docs.

**Unchanged:** every `id`, `class`, `href` (including the App Store links that `js/script.js` tags with the campaign token), accessibility attribute, form and the Android waitlist markup. `partials/`, `css/`, `js/` and the legal pages were not touched. `index.html` keeps its CRLF line endings.

**Sources of truth checked:**
- DJ BPM Assistant: `DJ-BPM-Assistant/README.md`, `Models/Multiplier.swift`, `Models/GenreTransition.swift`, `Models/CamelotWheel.swift`, `Views/PaywallView.swift`.
- Dungeon Soundboard: `WORK_QUEUE.md`, `firebase/SOUND_PACKS.md`, `StoreConfiguration.storekit`, `Views/`. App claims were checked against commit `d2f222a` ("update to v1.7", the build on the App Store), not only against `main`, which holds the unreleased 1.8.
- WakeMate: `Family-Alarm/docs/POSITIONING.md`, `docs/app-store-listing.md`, `FamilyAlarm.storekit`, `Models/Avatar.swift`, the in-app paywall and onboarding copy.

---

## index.html

| Element | Before | After | Skill and reason |
|---|---|---|---|
| `<title>`, `og:title` | Groove Logic - Mobile App Development | Groove Logic - Independent iPhone and Web App Studio | seo-audit (title tags): describe what the site actually is. The page shows four apps; it doesn't sell development services. 52 characters. |
| Meta description, `og:description` | Groove Logic is an independent studio designing and building simple, useful mobile and web apps — Dungeon Soundboard, DJ BPM Assistant, WakeMate and Jsonify Playlist. | Groove Logic is a one-person app studio: DJ BPM Assistant for DJs, Dungeon Soundboard for Game Masters, WakeMate for couples and Jsonify Playlist. | seo-audit / copywriting: names who each app is for, which earns the click. Removes "simple, useful" (decoration) and the em dash. 146 characters. "One-person" comes from the About text ("handling every stage from concept to launch myself"). |
| JSON-LD `Organization` | no `description` | `description` set to the meta description | schema: a recommended property, and it matches visible content. |
| Hero `<h1>` | Crafting Intuitive *Mobile Experiences* | Small Apps That Do *One Job Well* | cro (value proposition) / copywriting (swap test): any studio could write the old line. The new one states the site's actual position from the About text ("niche mobile apps that solve specific problems without unnecessary complexity"). The `<span class="text-gradient">` is kept. |
| Hero lede | I design and develop nice, simple apps that users love. | I design and build every one myself: apps for planning a DJ mix, soundtracking a tabletop RPG, waking someone you love and turning a Spotify playlist into JSON. | copywriting (claims must be supportable; specificity): "users love" is unproven. The new line lets a cold visitor see the four jobs within five seconds (cro). |
| Apps section `<h2>` | Apps | One Job Each | copy-editing (clarity): the eyebrow already says "02 / Apps". The heading now echoes the hero promise, and it has no count, so it stays true when `new-app.py` adds a tile. |
| Dungeon Soundboard tile | Elevate your tabletop RPG sessions. Seamlessly weave cinematic soundscapes using Spotify for ambiance, and trigger custom sound effects for unforgettable moments. | Run the soundtrack for your tabletop RPG from your iPhone. Play Spotify playlists for ambiance and fire your own sound effects with a tap. | copywriting (No AI Tells: "elevate", "seamlessly"): says what the app does and on which device. |
| DJ BPM Assistant tile | Your pocket DJ toolkit. BPM math, mix planning, genre transitions, and a Camelot Wheel — all offline, all instant. | Your pocket DJ toolkit. BPM math, mix planning, genre transitions and a Camelot Wheel, all working offline. | copy-editing (point edit): kept the voice. Removed the em dash and "all instant" (vague). |
| WakeMate tile | Set alarms for the people you love. WakeMate lets you send wake-up calls directly to family and friends' phones. | Wake the one you love, even from a world away. Set an alarm that rings on their iPhone with a message from you. | Truth: WakeMate sets alarms; it doesn't place "wake-up calls". The new line matches the long-distance couples positioning (`POSITIONING.md`, the in-app login line) and the personal-message feature. |

## dj-bpm-assistant.html

| Element | Before | After | Skill and reason |
|---|---|---|---|
| `<title>`, `og:title` | DJ BPM Assistant - Groove Logic | DJ BPM Assistant - BPM Calculator and Mix Planner for iPhone | seo-audit (title tags, product pattern "[name] - [category] for [audience/platform]"): the old title had no query words. 60 characters. |
| Meta description, `og:description`, JSON-LD `description` | DJ BPM Assistant: BPM math, mix planning, genre transitions, tap tempo and a Camelot Wheel — all offline, right on your iPhone. | Free BPM calculator for DJs on iPhone. A one-time Pro unlock adds a two-deck mix planner, tap tempo, genre transitions and a Camelot Wheel. Works offline. | seo-audit / cro (objection handling, price): states what is free and that Pro is a one-off. README: freemium, "one-time **Pro** unlock … no subscription". 154 characters. |
| JSON-LD | no `offers` | `offers`: `Offer`, `price` "0", `priceCurrency` "USD" | schema: `offers` is the required property for `SoftwareApplication`. The download is free (freemium). |
| Tagline (sub-head) | Professional mixing tools in your pocket. | Pitch-shift math, key matches and genre transition tips for your next mix. On your iPhone, no signal needed. | copywriting (specificity, three-question gate): the reader can picture each tool. "Professional" was unproven decoration. |
| Primary CTA and sticky mobile CTA | View on App Store | Download free on the App Store | cro (CTA copy carries value; risk reducer near the CTA): "View" is passive. "Free" is true: the app is free to download, and Pro is optional. `href`, `target`, `rel` and classes unchanged. |
| Overview `<h2>` | Description | The Math Behind the Mix | copywriting (headline carries the benefit; a label doesn't). |
| Overview paragraph 1 | Whether you're learning to mix or playing your hundredth gig, DJ BPM Assistant gives you the math and music theory you need, right on your iPhone. Calculate BPM multipliers in an instant, plan your next mix with a two-deck pitch-shift analyzer, explore transition tips across 15 genres, and navigate harmonic mixing with an interactive Camelot Wheel — all without needing an internet connection. | DJ BPM Assistant puts the numbers and music theory of mixing on your iPhone, for your first practice session or your hundredth gig. Find the pitch shift that beatmatches two tracks, check which keys blend on the Camelot Wheel, and read transition tips for 15 genres. Every tool works without an internet connection. | copywriting (No AI Tells: "Whether you're X or Y" opener, em dash): kept the "hundredth gig" line and every fact. |
| Overview paragraph 2 (new) | none | The BPM calculator and the stopwatch and countdown timer are free. A one-time Pro purchase unlocks the Mix Planner, Genre Transitions, the Camelot Wheel, every BPM multiplier and unlimited Keep Screen On. There's no subscription. | cro (objection handling: price, "what do I get free?") / copy-editing (Zero Risk sweep). Matches the README's Free/Pro split and the paywall's "No subscription. No recurring charges." |
| BPM Calculator card | Enter any BPM and instantly see loop-length multipliers (÷2, ×0.75, ×1.5, ×2) to stay locked in at any speed. | Enter any BPM and see it at ÷2, ×2 and ×1.5, plus ×0.75 with Pro, so you can spot half-time, double-time and 3:2 matches at a glance. | Truth: `Multiplier.swift` makes ×0.75 a paid tier, and these are BPM multipliers, not loop lengths. copy-editing (So What): adds what the numbers are for. |
| Genre Transitions card | Curated mixing tips for 15 genres including House, Techno, Drum & Bass, Trap, Dubstep, Reggae, Jungle, Trance, and more. | Technique tips for mixing across 15 genres, from direct blends to half-time, 3:2 and loop bridges. Covers House, Techno, Drum &amp; Bass, Trap, Dubstep, Reggae, Jungle, Trance and more. | copy-editing (specificity): names the techniques (README). All named genres are in `GenreTransition.swift` (15 total). `&` escaped. |
| Camelot Wheel card | An interactive harmonic mixing guide that maps every musical key so you always know which tracks will blend naturally. | Tap a key on the interactive wheel to see its safe matches and a few creative moves, so your next track stays in key. | copywriting (absolutes need a source: "always know"). `CamelotWheel.swift` has safe moves (energy up/down, relative) and "Creative" moves. |

Mix Planner, Tap Tempo and Keep Screen On cards: unchanged. They are accurate and already specific.

## dungeon-soundboard.html

| Element | Before | After | Skill and reason |
|---|---|---|---|
| `<title>`, `og:title` | Dungeon Soundboard - Groove Logic | Dungeon Soundboard - Tabletop RPG Soundboard for iPhone | seo-audit (title tags): adds the category query ("tabletop RPG soundboard"). 55 characters. |
| Meta description, `og:description`, JSON-LD `description` | Dungeon Soundboard: cinematic Spotify ambiance and custom sound effects for your tabletop RPG sessions. Available on iOS. | A soundboard for Game Masters on iPhone. Play Spotify playlists for ambiance, fire your own sound effects with a tap and switch scenes. Free with ads. | seo-audit / cro (price objection). "Free with ads" matches the AdMob ads and the Pro "Remove all ads" in the 1.7 paywall. 150 characters. |
| JSON-LD | no `offers` | `offers`: `price` "0", `priceCurrency` "USD" | schema: free download, ad-supported. |
| Tagline | Cinematic sound for your tabletop RPG sessions. | Music, ambiance and sound effects for your tabletop RPG, each one tap away. | copywriting (picture it; specificity): each sound is a button. |
| Primary CTA and sticky mobile CTA | View on App Store | Download free on the App Store | cro: as on DJ BPM Assistant. |
| Overview `<h2>` | Description | Sound for Every Scene at Your Table | copywriting: a benefit heading. |
| Overview paragraph 1 | Elevate your tabletop RPG sessions from simple dice rolls to unforgettable, immersive experiences. Dungeon Soundboard is the ultimate audio companion for Game Masters, allowing you to seamlessly weave cinematic soundscapes … Whether it's the roar of a dragon, the clang of swords, or the eerie silence of a dungeon, you have complete control over the auditory world of your game. | Dungeon Soundboard is a soundboard for Game Masters. Build a board for your session, fill it with Spotify playlists, preset sounds and your own audio files, then tap a button when the moment comes: the roar of a dragon, the clang of swords, the drip of water in a silent dungeon. Group buttons into scenes to change the mood in one tap, with your own sounds crossfading as the scene changes. | copywriting (No AI Tells: "elevate", "ultimate", "seamlessly", "Whether…"; unprovable "ultimate"). Kept the dragon and swords imagery, which is the page's best line (copy-editing, Heightened Emotion). Every feature is in the 1.7 build: sound types Spotify / preset / uploaded file in `SoundButton.swift`, and `Scene.swift` "crossfade when activated". The app says Spotify tracks don't crossfade, so the crossfade is limited to "your own sounds". |
| Overview paragraph 2 (new) | none | Dungeon Soundboard is free to download and shows ads. Dungeon Pro removes the ads and raises the limits on boards and sound buttons, as a subscription or a one-time lifetime purchase. | cro (objection handling, price). `StoreConfiguration.storekit` (1.7 and main): monthly, 3-month and 12-month subscriptions plus a lifetime non-consumable. "Raises the limits" rather than "unlimited": the 1.7 paywall says unlimited, but the 1.8 StoreKit text says 10 boards and 16 sounds per board. |
| Spotify Integration card | Instantly access and play ambient music and soundscapes from any Spotify playlist to set the perfect mood. | Connect your Spotify account and put playlists on your board, so the tavern music or the rising storm is one tap away. | Truth: the FAQ says you connect your Spotify account. Dropped "any Spotify playlist" and "perfect mood" (unverifiable). |
| Custom Soundboard card | Upload and organize your own sound effects for quick access during gameplay. Perfect for monster roars, spell effects, and character actions. | Upload your own sound effects or pick from the preset library, then lay them out as buttons for monster roars, spell effects and character actions. | copy-editing (specificity): adds the preset library (preset sound categories in 1.7). |
| Intuitive Interface card | Designed for GMs in the heat of the moment, the interface is clean, simple, and allows for quick triggering of sounds without disrupting the game's flow. | Designed for GMs in the heat of the moment. Every sound is a button on your board, so you can fire one off without breaking the game's flow. | copywriting: "clean, simple" is decoration. The new line says how it works. |
| Crossfade & Looping card | Smoothly transition between ambient tracks and loop background noises for continuous atmosphere. | Loop a sound for rain or crowd noise that keeps going, and let scenes crossfade your own sounds as the mood shifts. | Truth: crossfading happens between scenes and not for Spotify tracks. Looping is per button (`SoundButton.loop`). |

## wakemate.html

| Element | Before | After | Skill and reason |
|---|---|---|---|
| `<title>`, `og:title` | WakeMate - Groove Logic | WakeMate - Set Alarms on Your Partner’s iPhone | seo-audit (title tags) + positioning (long-distance couples are the target niche in `POSITIONING.md`). Keeps the "set alarms" query that the App Store slug targets. 46 characters. |
| Meta description, `og:description`, JSON-LD `description` | WakeMate: the social alarm clock. Set real alarms that ring on your friends’ and family’s phones. | Wake the one you love from a world away. WakeMate rings an alarm on your partner’s iPhone with a message from you. One-time alarms are free. | The first sentence is the in-app login line. "One-time alarms are free" is the positioning's free tier. Dropped "real alarms": below iOS 26 the alarm arrives as a push notification (the FAQ says so), and AlarmKit is iOS 26+ only. 140 characters. |
| JSON-LD | no `offers` | `offers`: `price` "0", `priceCurrency` "USD" | schema: free tier. |
| Tagline | Set alarms for the people you love. | Wake the one you love, even from a world away. | Positioning: the in-app login copy, nearly word for word. |
| Primary CTA and sticky mobile CTA | View on App Store | Download free on the App Store | cro: as above. |
| Overview `<h2>` | Description | Be the Reason They Wake Up Smiling | The in-app onboarding headline (`OnboardingView`), so the site matches the app. |
| Overview paragraph 1 | WakeMate turns your iPhone into a shared wake-up system for your whole family. … — no more texting someone to wake up, just set the alarm directly and it rings on their phone. WakeMate syncs in real time … per-friend permission controls … | WakeMate lets you set an alarm on someone else's iPhone. Pick a time, add a message, and their phone wakes them with your words, whether they're across town or across an ocean. It's made for long-distance couples, and it works just as well for family and friends with an early flight or a first shift. You both need WakeMate on an iPhone, and you choose, friend by friend, who can set alarms for you. | Positioning (couples lead, families and friends still supported). cro ("will this work for me?"): says plainly that both people need the app on an iPhone, since Android is waitlist-only. |
| Overview paragraph 2 (new) | none | Waking one person with one-time alarms is free. Pro adds recurring daily wake-ups and more people, as a monthly or yearly subscription or a one-time lifetime purchase. | cro (price objection) / `POSITIONING.md` free and Pro table. Monthly, yearly and lifetime products in `FamilyAlarm.storekit`. |
| Flexible Scheduling card | Create one-time or recurring alarms with custom labels and personal messages for the recipient. | Create one-time alarms, or daily recurring wake-ups with Pro, each with a label and a personal message. | Truth: recurring alarms are behind the paywall (`SetAlarmViewModel` gate). |
| Real-Time Sync card | Alarm changes propagate instantly via Firebase, so everyone's schedule stays in sync without manual refreshes. | Change an alarm and it updates on their phone right away, so you both know what time they'll wake up to. | copy-editing (So What; jargon): users don't care about Firebase. |
| Custom Avatars card | … to personalize your profile — no photos required. | … to personalize your profile. No photos required. | Em dash removed. 12 avatars confirmed in `Avatar.swift`. |
| Family Plans card | **Family Plans**: Duo and Family subscription plans make it affordable for the whole household. | **Duo &amp; Family Plans**: Share Pro with the people on your plan, paid monthly, yearly or once for a lifetime. | "Affordable" was unproven. Duo and Family come in monthly, yearly and lifetime (`FamilyAlarm.storekit`). |

Social Alarms and Friends System cards: unchanged (accurate, on-voice). The WakeMate body uses straight apostrophes, as the rest of the page does. The `<head>` keeps the curly ones it already used.

## templates/app.html

| Element | Before | After | Reason |
|---|---|---|---|
| `<head>` | none | HTML comment: retitle as "{{name}} - <what it is> for <platform>" (about 60 characters), and rewrite the description, og:description and JSON-LD description to about 150 characters | Keeps new pages on the title and description pattern used above. `{{name}}` is a placeholder the script already fills. |
| Primary CTA | none | HTML comment: the live pages say "Download free on the App Store", and the label comes from `cta_label` in `scripts/new-app.py` | `{{cta_label}}` stays a placeholder. See follow-ups. |
| Overview `<h2>` | Description | TODO: The main benefit (plus an HTML comment with an example) | Mirrors the benefit headings above, in the same TODO style the template already uses for features and FAQ. |
| Overview | one paragraph | plus an HTML comment: add a second paragraph on what is free and what is paid | Mirrors the free and Pro paragraph on the app pages. |

No new `{{placeholders}}` were added (`fill()` in `new-app.py` raises on unknown ones). A dry run of `new-app.py` on a scratch copy of the repo produced a page with no leftover `{{…}}`.

---

## Follow-ups outside this pass's scope

- `scripts/new-app.py` line 89: `cta_label` is still "View on App Store". Change it to "Download free on the App Store" for free iOS apps, or add a flag.
- `scripts/new-app.py` JSON-LD: it uses the tagline as `description` and has no `offers`. The meta description is "{name}: {tagline}". Consider matching the pattern above.
- DJ BPM Assistant FAQ, "Does the app collect any of my data?": it says the app "doesn't send anything to our servers". The app includes TelemetryDeck analytics, which is a no-op only while `telemetryDeckAppID` is empty. If the release build sets an App ID, reword the answer (for example, "anonymous usage analytics, nothing tied to you"). Left unchanged because the FAQ is outside this pass and I couldn't see the release value.

## Considered, not done

- **Testimonials, star ratings, review counts, download numbers, press and awards** (cro "Trust signals", copy-editing "Prove It", copywriting "Social Proof" section): none exist in any source, so none were added. Unlock: real App Store ratings or reviews you're willing to quote, with permission.
- **`aggregateRating` in the JSON-LD** (schema): skipped for the same reason. Without it, Google won't show the software-app rich result. That's acceptable; inventing one isn't.
- **FAQPage schema for the support FAQs** (schema): Google retired FAQ rich results, and the FAQs are support content, so skipped.
- **A price or "free" note directly under the CTA buttons**: it needs a new CSS class, and `css/` is out of scope. The free and Pro facts went into the overview's second paragraph and the CTA label instead.
- **Apple's "Download on the App Store" badge image** instead of a text button: needs an asset and CSS, and would change the design. The text label uses Apple's wording.
- **Prices** (DJ Pro $4.99, Dungeon Pro $2.99/month, WakeMate plans): these come from local `.storekit` test configs, and App Store Connect may differ. Not stated.
- **Free trial for Dungeon Pro**: the local StoreKit config has a one-week free intro offer, but that can't be confirmed in App Store Connect. Not stated.
- **Dungeon Soundboard Freesound search, cue sequences, sound packs and offline prefetch**: in the code on `main`, but added after the 1.7 release, or demo only (packs). Not claimed until 1.8 ships. Add a feature card for Freesound search and cue sequences when 1.8 is live.
- **WakeMate "breaks through silent mode and Focus"** (from the draft App Store listing): AlarmKit is iOS 26+ only. Older iOS uses push notifications, so not claimed.
- **Index About section** ("technology should serve a clear purpose, elegantly", "meticulously crafted", "deliver genuine value"): generic, but outside the elements in scope and in your voice, so left alone. A suggested tightening: "I make small apps that each solve one specific problem, without the extras. I handle every stage myself, from the first sketch to the App Store, so each app stays one person's clear idea."
- **Index hero buttons** ("See the Apps", "Get In Touch"): already clear about where they go. Kept.
- **Jsonify Playlist tile** ("Instantly convert any Spotify playlist into a clean, portable JSON file…"): no source of truth was provided, so left unchanged.
- **"Key Features", "Screenshots", "Help & Feedback" headings**: they work as labels for scanning. Kept.
- **`twitter:title`, `twitter:description`, `og:image:alt`**: X falls back to the OG tags. Adding alt text means the template needs it too, so skipped.

## Claims not verified (left as they were)

- Jsonify Playlist tile copy (index): no source given.
- DJ BPM Assistant FAQ data claim (see follow-ups).
- WakeMate "Real-Time Sync … right away": the old copy said "instantly via Firebase". Reworded, but the speed is still the old claim and wasn't measured.
- WakeMate free and Pro split on the live App Store build: `POSITIONING.md` describes it as enforced in code (commit `8905884`, version 1.1). I couldn't confirm that the build now on the App Store includes it. The App Store URL slug (`wakemate-set-alarms-remotely`) suggests the live listing predates the couples copy. If the live build doesn't gate recurring alarms, revert "One-time alarms are free", the Pro paragraph and the Flexible Scheduling wording.
- "Free download" for all three iOS apps: inferred from their freemium models (DJ README "freemium", Dungeon ads plus Pro, WakeMate free tier), not checked on the live App Store pages.
- Dungeon Soundboard "fire your own sound effects with a tap" and the Spotify features: checked against the 1.7 code, not a device. Whether Spotify playback needs Spotify Premium isn't stated either way.

## Headline alternatives (copywriting skill: 2–3 options for key lines)

- Index H1: **Small Apps That Do One Job Well** (chosen: echoes the About philosophy). Alternatives: "Apps for the Booth, the Table and the Morning" (more vivid, but leaves out Jsonify Playlist). "Focused Apps for DJs, Game Masters and Couples" (clearest, least on-brand).
- DJ BPM tagline: chosen as above. Alternative: "Beatmatch math and key matches for your next mix, offline on iPhone."
- Dungeon tagline: chosen as above. Alternative: "Run your table's soundtrack from your iPhone."
- WakeMate tagline: chosen (the app's own line). Alternative: "Set the alarm on their phone, with a message from you."
- Index `<title>`: chosen as above. If client work matters for search, use "Groove Logic - Indie iPhone Apps and App Development".

## Validation

- Each edited HTML file parses with Python's `html.parser`, with all tags balanced.
- Compared with `HEAD`: the same `id`s, `class`es, `href`s and accessibility attributes (`aria-*`, `alt`, `role`, `tabindex`, `for`) in every file. No `id` was removed.
- Every JSON-LD block parses as JSON. The template's JSON-LD is the `{{json_ld}}` placeholder.
- A `new-app.py` dry run on a scratch copy fills the template with no leftover placeholders.
