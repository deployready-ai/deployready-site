# DeployReady

**Plain-English answers about AI** for students, job seekers, professionals and small business owners, plus production playbooks for teams, at `deployready.ai`. It's a static site on GitHub Pages, with one automated content pipeline.

## Structure

| Path | What it is |
|---|---|
| `index.html` | Homepage: ask-a-question hero, answers by audience, ask card, then the "For builders & teams" sections (stats, architecture, blueprints, toolkit, AI Strategy Lab), FAQ |
| `answers/` | Answers library + one page per answer (**generated** from `scripts/answers_data.py`) |
| `radar/` | AI Radar: "Top AI News" for everyone and a "For teams" feed, rendered from `public/data/feed.json` |
| `blueprints/` | Blueprints hub + 6 reference architectures (**generated**) |
| `ask/` | Ask a question: free, no sign-up; email optional (**generated**). Questions arrive in the Web3Forms inbox |
| `toolkits/` | Digital toolkit storefront |
| `ship-it/` | AI Strategy Lab: 5-question profiles (student, professional, executive) turned into personal guidance in the browser (`assets/js/shipit.js`, `assets/css/shipit.css`) |
| `assessment.html` | Redirects the retired Readiness Meter to the AI Strategy Lab (`/ship-it/`) |
| `assets/js/config.js` | **Site settings**: newsletter webhook, checkout URL, featured Radar banner |
| `assets/js/site.js` | Nav, newsletter forms, checkout buttons |
| `assets/js/radar.js` | Radar rendering, filters, search |
| `assets/css/brand.css` | Shared styles for sub-pages (same tokens as `index.html`) |
| `public/data/feed.json` | Radar data, written by the pipeline |
| `scripts/blueprints_data.py` | **Blueprint content**: edit here |
| `scripts/build_pages.py` | Generates `blueprints/`, `ask/`, the homepage blueprint and review blocks, and `sitemap.xml` |
| `scripts/update_feed.py` | Radar pipeline: RSS, then Claude scoring, then merge |
| `.github/workflows/daily-feed.yml` | Runs the pipeline daily at about 11:17 UTC and commits to `main` |

## Setup checklist

1. **Anthropic API key.** In the repo, go to Settings → Secrets and variables → Actions and add the secret `ANTHROPIC_API_KEY`. Optionally add a *variable* `RADAR_MODEL` to override the default model (`claude-haiku-5-5`).

   **Spending caps.** Each run stops before its next API call once its estimated cost reaches a cap: `RADAR_BUDGET_USD` (default `0.50`; a normal run costs about $0.01) and `THOUGHTS_BUDGET_USD` (default `1.50` per draft: research on Sonnet 5.5 with up to 6 searches, writing on Opus 5.5 capped at 30,000 output tokens; a typical draft costs about $0.70–1.00, and the script checks the worst case before every call, so a run never passes the cap). Change them with Actions *variables* of the same names. These are estimates per run, so also set a monthly spend limit for the key's workspace in the Anthropic Console, which is the real ceiling.
2. **First Radar run.** Go to Actions → Daily AI Radar → Run workflow. After that it runs every day at about 11:17 UTC.
3. **Newsletter (Kit).** Subscribers live in Kit (ConvertKit), which stores the list, sends the Weekly Brief, adds an unsubscribe link to every email and removes people who unsubscribe. Set `kitFormAction` in `assets/js/config.js` to your Kit form's action URL (Kit: Grow → Landing Pages & Forms → form → Publish → HTML; it looks like `https://app.kit.com/forms/1234567/subscriptions`) and `kitDoubleOptIn` to match the form's confirmation setting. Every newsletter form, including the opt-ins on Ask AI and the AI Strategy Lab, then adds people to that form. Until it's set, or if Kit can't be reached, signups arrive in the Web3Forms inbox (subject "New Weekly Brief subscriber"); add those to Kit by hand.
4. **Toolkit launch.** The toolkit is marked "coming soon" and its buttons go to the launch list. At launch, set `toolkitCheckoutUrl` in `assets/js/config.js` and restore the price and `data-checkout` buttons on `/toolkits/` and the homepage.

## Blueprints and the review page

```bash
python3 scripts/build_pages.py   # after editing scripts/answers_data.py or scripts/blueprints_data.py
```

### New Blueprints, once a week (`.github/workflows/ai-blueprint.yml`)

Every Monday, `scripts/blueprint_writer.py` takes the first `planned` topic from `content/blueprints-backlog.json` (edit it freely to reorder, add or remove topics), researches it with web search, and writes a draft in the Blueprint template: story, step-by-step and before/after diagrams, architecture, budget, problems and fixes, "build it with", FAQ and sources. The draft goes to `content/blueprints/SLUG.json` and an unlisted, noindex page at `/blueprints/drafts/TOKEN/`, and an issue labelled `ai-blueprint` links to it. Run **Actions → Publish AI Blueprint** with the slug to publish or discard it. The model writes only data; the diagrams are drawn by `scripts/diagrams.py`, which also picks each step's icon. Budget per run: `BLUEPRINT_BUDGET_USD` (default $3).

```bash
python scripts/blueprint_writer.py generate [--topic "Voice agents with Pipecat"]   # needs ANTHROPIC_API_KEY
python scripts/blueprint_writer.py publish --slug SLUG
python scripts/blueprint_writer.py discard --slug SLUG
```

The homepage shows three Blueprint tiles: anything published in the last 7 days first (with a "New" badge), then a pick that changes every day. The daily news job rotates them with `python scripts/build_pages.py --home`.

The toolkit banner text and link on blueprint pages (`starterKit`) live in `assets/js/config.js` and are applied at page load, so changing them needs no rebuild. Questions from `/ask/` go to `askIntakeEndpoint`, or to the Web3Forms inbox; visitors who tick the opt-in are also subscribed to the newsletter.

### New in AI, explained (`.github/workflows/ai-explainer.yml`)

Every two weeks, `scripts/explainer_writer.py` picks one new release (the first `planned` entry in `content/explainers-queue.json`, else one it finds by searching the web), writes a short explainer and **publishes it without review** at `/blueprints/new/`. It saves nothing unless it found an official source. To remove one, run **Actions → Publish AI explainer** with the slug and `discard`. Tick `review_first` on a manual run to hold a draft instead. Budget per run: `EXPLAINER_BUDGET_USD` (default $1.50).

## Radar pipeline

```bash
pip install -r scripts/requirements.txt
python scripts/update_feed.py --dry-run   # fetch sources and list candidates; no API calls
python scripts/update_feed.py             # score with Claude and update public/data/feed.json
```

Sources: AWS ML Blog, NVIDIA Technical Blog, Anthropic (newsroom page; there's no RSS), LangChain, Hugging Face and VentureBeat AI. A source that fails is logged and skipped. Already-scored URLs are recorded in `scripts/state/radar_seen.json`, so no article is scored twice. Each run scores at most 60 articles.

Behind a TLS-inspecting proxy, point `SSL_CERT_FILE` at your CA bundle.

## Free AI Starter Kit (/starter-kit/)

The reward for joining the Weekly AI Brief. Each reader gets only the kit for their situation: 10 prompts at
`/starter-kit/students/`, `/starter-kit/professionals/` or `/starter-kit/business/`, edited in
`scripts/starter_kit_data.py` and built by `build_pages.py`. The pages are `noindex` and not in the sitemap.

Signing up is just an email. After a subscriber confirms, Kit sends them to https://deployready.ai/starter-kit/
(form settings → Incentive / confirmation), which asks which kit is theirs and opens it.

The homepage asks for it in the hero, in the Starter Kit strip, at the end of the page, and once in a small
pop-up (desktop) or bottom bar (phones), handled by `assets/js/home-kit.js`.

## Learn by Doing (/labs/, hands-on AI labs)

`/labs/` is generated by `scripts/build_pages.py` from the catalogue in `scripts/labs_data.py`
(the homepage shows a one-line "Learn by Doing" banner linking to it). Edit the list and rebuild.
Labs marked `status: "ready"` run today in the private lab sandbox; learner access is set up by hand after they sign up.
`"coming"` labs are listed as "Coming soon" so people can reserve. Never add sandbox repo names or lab URLs here (this repo is public).
Reservations and "ask for a lab" requests arrive in the Web3Forms inbox with the subject
"Lab reservation: …" or "Lab request: …". Reply with the date, price and payment link; nothing is charged on the site.

## AI Thoughts (technical blog, twice a month)

On the 1st and 15th of each month the **AI Thoughts - draft (twice a month)** workflow asks Claude to research a trending AI engineering topic with live web search and write an in-depth post with SVG diagrams, code and sources. Nothing goes live without review:

1. The draft is saved to `content/thoughts/SLUG.json` and rendered at an unlisted, `noindex` URL (`/thoughts/drafts/TOKEN/`). A GitHub issue labelled `ai-thought` links to it.
2. Read the draft, then run **Actions → Publish AI Thought** with the slug and choose `publish` or `discard`. The issue closes itself.

**Upcoming topics.** `content/thoughts-upcoming.json` is the editorial queue. The AI Thoughts page shows its first topic as "Coming up next" (with the expected date: the next 1st or 15th) and the two after it as "After that". Each scheduled draft uses the first `planned` topic and its teaser as the angle; publishing removes it from the queue and discarding puts it back. A topic typed when running the workflow by hand bypasses the queue. Edit, add or reorder topics in that file and push; an empty list hides the panel.

```bash
python scripts/thoughts.py generate --topic "Context rot"   # needs ANTHROPIC_API_KEY
python scripts/thoughts.py publish --slug SLUG
python scripts/thoughts.py discard --slug SLUG
python scripts/thoughts.py build                             # re-render after editing a post's JSON
```

To change a draft before publishing, edit its JSON in `content/thoughts/` (the `sections[].markdown` fields) and run `build`. The model defaults to `claude-opus-5-5`; set the `THOUGHTS_MODEL` Actions variable to change it. The repository is public, so draft content is visible to anyone browsing it.

Comments use [Giscus](https://giscus.app) (GitHub Discussions). They stay hidden until `giscus.categoryId` is filled in `assets/js/config.js`.

Menu labels on hand-written pages are kept in step with `build_pages.nav()` by `python scripts/update_nav.py`.

## SEO

Generated pages get titles (60 chars max, with hand-written overrides in `SEO_TITLES`), descriptions (155 chars max), canonical, Open Graph, favicon and structured data from `build_pages.head()`. Hand-written pages get the same housekeeping from `python scripts/seo_static.py`. The sitemap's `lastmod` comes from each page's last git commit. AI Thoughts has an RSS feed at `/thoughts/feed.xml`, and the homepage card for the latest post is written by `scripts/thoughts.py build`.

## Local preview

CSS and JS links carry a version tag (`light.css?v=1a2b3c4d`) so browsers never use a stale copy. `build_pages.py` and `thoughts.py build` add it automatically; after editing a CSS/JS file by hand, run `python3 scripts/stamp_assets.py`.

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

## Deploying with GitHub Pages

This repository is already set up for a custom domain by including a `CNAME` file with:

```text
deployready.ai
```

To publish the site:

1. Push the repository to GitHub.
2. Open the GitHub repository settings.
3. Go to Pages.
4. Select the branch to deploy, typically `main`.
5. Set the folder as `/root` for a static site.
6. Save the configuration.
7. After GitHub publishes the site, ensure custom domain enforcement is enabled.

## Custom domain configuration

For a GitHub Pages custom domain, configure the DNS records at your registrar.

If you want the apex root domain (`deployready.ai`) to work, use these A records:

```text
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

If you also want `www.deployready.ai`, add a `CNAME` record pointing to:

```text
<your-github-username>.github.io
```

GitHub Pages will also require the custom domain to be verified and HTTPS enabled.
