# instagram-autopost

Scheduled posting for the @websitemaderight Instagram account and Facebook Page. Each approved post goes to both; a platform is skipped if its secrets are missing.

- `queue.json`: upcoming posts. Each has `publish_at` (IST), `images` (files in `docs/media/`), `caption` and `approved`. Only approved posts are published.
- `docs/media/`: post images (1080x1350 JPEG), served by GitHub Pages so Instagram can fetch them.
- `scripts/publish.py`: publishes due, approved posts with the Instagram API (Instagram Login) and records them in `published.json`.
- `.github/workflows/publish.yml`: has five posting slots, 08:00, 11:00, 14:00, 18:00 and 21:30 IST, and posts only what is due. GitHub starts jobs late, so each run is asked for early and `scripts/wait_for_slot.py` holds it until the item's exact `publish_at`. An item given any other time goes out with the next slot. Run it manually with "dry run" to test.
- `scripts/insights.py` + `.github/workflows/insights.yml`: every 6 hours, saves the last 28 days of post stats to `insights.json`, and each Reel's numbers at about 1, 3 and 7 days old to `reel_results.json`, which scheduling decisions are based on.
- `scripts/reply_comments.py` + `.github/workflows/reply-comments.yml`: every hour, replies under comments that give the right answer to a puzzle Reel (the series "कुछ तो गड़बड़ है"). `replies.json` holds one rule per queue id (`answers`, `replies` to rotate, `days` to keep answering, default 14), so a rule only ever touches its own Reel. A rule can also nudge wrong guesses: `wrong` (things people wrongly point at), `unsure` (words that stop the nudge, because the comment may be right) and `nudges` (lines to rotate). Only a clear wrong guess gets a nudge, once per person on each Reel; anything unclear gets no reply. It posts a visible reply and never sends a private message. `replied.json` records the comments already answered. At most 20 replies a run. Run it by hand with "dry run" to see what it would answer. Needs `instagram_manage_comments` on the token.
- `ai_label: true` on a Reel sets Instagram's AI disclosure (`is_ai_generated`) when it is created; used for AI-voiced Reels. If Meta rejects the flag the Reel still posts and the log prints a warning. Facebook has no such flag on this endpoint, so the Facebook caption says the voiceover is AI-made.
- Formats in `queue.json`: `carousel`/`image` (images), `reel` (video + cover), `story` (one image or video, no caption; stickers must be added by hand).
- `.github/workflows/refresh-token.yml`: manual only; needed just for an Instagram Login token (IG_API_HOST=instagram).
- `demo-kit/`: builds the longer voiceover demo films of our websites, widescreen and vertical. See `demo-kit/README.md`.
- `generator/`: source that rebuilds every post and Reel, one folder per week named by its Monday. See `generator/README.md`.

- **Voiceovers are always made with ElevenLabs** (Anu, 1 Jan 2027), on the ElevenLabs website, with our paid plan. Don't add new requests for the Google workflow below.
- `scripts/voiceover.py` + `.github/workflows/voiceover.yml`: not used for new audio any more, kept for the Reels made with it. Hinglish Reel voiceovers with Google Text-to-Speech (Chirp 3 HD, any hi-IN voice; pick the one that fits the Reel, and run the "Make voiceovers" workflow with "list_voices" to see the names). Add a request file in `voiceovers/requests/` (list of `{id, voice, text}`, plus an optional `rate` for speed: 1.0 is normal, 0.85 is slower) and push; MP3s land in `voiceovers/audio/`. Every call, retries included, is logged in `tts_usage.json`. Opens a GitHub issue at 50% of the 1M free characters a month and stops at 90%.

## Secrets (Settings → Secrets and variables → Actions)
Instagram and Facebook use separate tokens; the accounts do not need to be linked.

- `IG_ACCESS_TOKEN`: system-user access token from the Meta app's Instagram "API setup with Unified login" (Facebook Login for Business configuration). Never expires. Permissions: instagram_basic, instagram_content_publish, instagram_manage_insights, and instagram_manage_comments for the comment replies. Calls go to graph.facebook.com; the Instagram account is not linked to the Facebook Page.
- `IG_COMMENTS_TOKEN` (optional): a separate token for the comment replies, if `IG_ACCESS_TOKEN` should stay as it is.
- `IG_USER_ID` (optional): the Instagram account id. If missing, the job looks it up with `me/assigned_instagram_accounts`.
- `FB_PAGE_ID` and `FB_PAGE_TOKEN`: the Facebook Page id and a long-lived Page access token (permissions pages_show_list, pages_read_engagement, pages_manage_posts, read_insights). Page tokens made from a long-lived user token do not expire.
- `GH_SECRETS_TOKEN` (optional, Instagram Login tokens only): fine-grained GitHub token with "Secrets: read and write" so the refresh job can save a new token.

- `GOOGLE_TTS_API_KEY` (only for the old Google voiceovers): Google Cloud API key (websitemaderight Google account, key `instagram-autopost-tts`) restricted to the Cloud Text-to-Speech API.

## GitHub Pages
Settings → Pages → Deploy from a branch → `main` / `/docs`.
