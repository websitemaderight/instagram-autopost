# instagram-autopost

Scheduled posting for the @websitemaderight Instagram account and Facebook Page. Each approved post goes to both; a platform is skipped if its secrets are missing.

- `queue.json`: upcoming posts. Each has `publish_at` (IST), `images` (files in `docs/media/`), `caption` and `approved`. Only approved posts are published.
- `docs/media/`: post images (1080x1350 JPEG), served by GitHub Pages so Instagram can fetch them.
- `scripts/publish.py`: publishes due, approved posts with the Instagram API (Instagram Login) and records them in `published.json`.
- `.github/workflows/publish.yml`: runs at 08:00 and 19:00 IST. Run it manually with "dry run" to test.
- `.github/workflows/refresh-token.yml`: refreshes the 60-day Instagram token weekly.
- `generator/`: templates and captions used to make each week's images (`python3 gen.py week1.json`).

## Secrets (Settings → Secrets and variables → Actions)
Recommended: just `FB_PAGE_ID` and `FB_PAGE_TOKEN`. With those, Instagram is posted through the Facebook Graph API (the Instagram account must be linked to the Page), so one token covers both. `IG_ACCESS_TOKEN` is only needed if you use Instagram Login instead.

- `IG_ACCESS_TOKEN`: long-lived Instagram token from the Meta app.
- `FB_PAGE_ID` and `FB_PAGE_TOKEN`: the Facebook Page id and a long-lived Page access token (permissions pages_manage_posts, pages_read_engagement). Page tokens made from a long-lived user token do not expire.
- `GH_SECRETS_TOKEN` (optional): fine-grained GitHub token with "Secrets: read and write" on this repo, so the refresh job can save the new token.

## GitHub Pages
Settings → Pages → Deploy from a branch → `main` / `/docs`.
