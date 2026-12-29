# Leoyoon | Creator & Producer
English-first bilingual (EN/KR), light/dark static creator portfolio.
Deploy **the contents of this directory** to the root of dicajok/dicajok.github.io main branch. Pages: Settings → Pages → deploy from branch main / (root). The original index.html is replaced by the supplied index.html; Git history preserves the prior page.
- Direct image upload: works/midjourney, works/drawing, works/other. Public image file names become titles, visible through the GitHub public contents API.
- Direct downloads: downloads/. Larger versioned software/ZIP files: GitHub Releases. Only publish files you may distribute.
- data/suno.json: selected public HIPCAT MUSIC songs from the authorized Suno account, with official links and cover art. Refresh via the authorized account when available. No audio is copied.
- data/youtube.json: selected public HIPCAT MUSIC videos; channel's uploads playlist provides latest uploads. No video/audio is copied.
- data/apps.json: add an object {"title":"Public App","description":"Short description","image":"works/other/screenshot.png","url":"https://your-public-app.example"} after verifying that the app URL is publicly available and approved for sharing. Do not expose API keys or credentials. Google AI Studio/Cloud Run can generate usage charges; separate hosting and budget controls are required for API-powered apps.
- Community: visitors use public GitHub issues with [방명록] or [자료 제안] prefixes; accounts are required to post and react. Public Issues enabled required. Local save buttons do not represent public likes. Media likes, comments and subscriptions stay on the source platforms.
- Public API reads can be rate limited; fallback source links remain available. Manual data catalogs remain in the site.
- Test locally: python3 -m http.server 8000, then open http://localhost:8000. No third-party analytics or secret keys.
