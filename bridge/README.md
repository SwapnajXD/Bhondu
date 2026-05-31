# Bhondu OAuth Bridge

This small Node.js bridge handles OAuth for Spotify and Google Calendar and exposes simple JSON endpoints the ESP32 can poll.

Setup

1. Copy `.env.example` to `.env` and fill in your Spotify and Google OAuth credentials.
2. Create OAuth app credentials:
   - Spotify: https://developer.spotify.com/dashboard/
     - Redirect URI: `http://localhost:3000/callback/spotify`
   - Google: Google Cloud Console -> APIs & Services -> Credentials
     - Enable Google Calendar API and set redirect URI `http://localhost:3000/callback/google`
3. Install and run:

```bash
cd bridge
npm install
npm start
```

Endpoints
- `GET /auth/spotify` — start Spotify auth flow
- `GET /auth/google` — start Google auth flow
- `GET /api/spotify/status` — returns current Spotify playback info
- `GET /api/calendar/events` — returns upcoming Google Calendar events
- `GET /tokens` — dump saved tokens (for debugging)

Notes
- Tokens are stored in `bridge/tokens.json` (insecure for production). For a permanent setup, use a secure store.
- After authenticating once from your browser, the token endpoint can be polled from your device.
