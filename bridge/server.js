require('dotenv').config();
const express = require('express');
const session = require('express-session');
const fs = require('fs');
const path = require('path');
const axios = require('axios');
const open = require('open');
const { AuthorizationCode } = require('simple-oauth2');
const { google } = require('googleapis');

const PORT = process.env.PORT || 3000;
const BASE_URL = process.env.BASE_URL || `http://localhost:${PORT}`;
const TOKENS_FILE = path.join(__dirname, 'tokens.json');

let store = { spotify: null, google: null };
if (fs.existsSync(TOKENS_FILE)) {
  try { store = JSON.parse(fs.readFileSync(TOKENS_FILE)); } catch (e) { /* ignore */ }
}

function saveStore() {
  fs.writeFileSync(TOKENS_FILE, JSON.stringify(store, null, 2));
}

const app = express();
app.use(session({ secret: 'bhondu-bridge-secret', resave: false, saveUninitialized: true }));
app.use(express.json());

// Spotify OAuth client
const spotifyClient = new AuthorizationCode({
  client: {
    id: process.env.SPOTIFY_CLIENT_ID,
    secret: process.env.SPOTIFY_CLIENT_SECRET
  },
  auth: {
    tokenHost: 'https://accounts.spotify.com',
    tokenPath: '/api/token',
    authorizePath: '/authorize'
  }
});

app.get('/', (req, res) => {
  res.send(`
    <h3>Bhondu Bridge</h3>
    <ul>
      <li><a href="/auth/spotify">Authenticate Spotify</a></li>
      <li><a href="/auth/google">Authenticate Google Calendar</a></li>
      <li><a href="/api/spotify/status">View Spotify status (JSON)</a></li>
      <li><a href="/api/calendar/events">List upcoming Google Calendar events (JSON)</a></li>
    </ul>
  `);
});

// Spotify auth start
app.get('/auth/spotify', (req, res) => {
  const redirectUri = process.env.SPOTIFY_REDIRECT_URI || `${BASE_URL}/callback/spotify`;
  const authorizationUri = spotifyClient.authorizeURL({
    redirect_uri: redirectUri,
    scope: 'user-read-playback-state user-read-currently-playing',
    state: 'bhondu'
  });
  res.redirect(authorizationUri);
});

app.get('/callback/spotify', async (req, res) => {
  const code = req.query.code;
  const redirectUri = process.env.SPOTIFY_REDIRECT_URI || `${BASE_URL}/callback/spotify`;
  try {
    const accessToken = await spotifyClient.getToken({ code, redirect_uri: redirectUri });
    store.spotify = accessToken.token;
    saveStore();
    res.send('<p>Spotify authenticated. You can close this tab.</p>');
  } catch (err) {
    console.error('Spotify callback error', err.message);
    res.status(500).send('Error during Spotify auth');
  }
});

// Spotify API proxy
async function getSpotifyAccessToken() {
  if (!store.spotify) return null;
  // check expiry
  const now = Math.floor(Date.now() / 1000);
  if (store.spotify.expires_at && store.spotify.expires_at <= now) {
    // refresh
    try {
      const tokenObj = spotifyClient.createToken(store.spotify);
      const refreshed = await tokenObj.refresh();
      store.spotify = refreshed.token;
      saveStore();
    } catch (e) {
      console.error('Spotify refresh failed', e.message);
      return null;
    }
  }
  return store.spotify.access_token;
}

app.get('/api/spotify/status', async (req, res) => {
  const token = await getSpotifyAccessToken();
  if (!token) return res.status(400).json({ error: 'Not authenticated with Spotify' });
  try {
    const r = await axios.get('https://api.spotify.com/v1/me/player/currently-playing', { headers: { Authorization: `Bearer ${token}` } });
    return res.json(r.data || {});
  } catch (e) {
    console.error('Spotify API error', e.response ? e.response.data : e.message);
    return res.status(500).json({ error: 'Spotify API error' });
  }
});

// Google OAuth2 client
const oauth2Client = new google.auth.OAuth2(
  process.env.GOOGLE_CLIENT_ID,
  process.env.GOOGLE_CLIENT_SECRET,
  process.env.GOOGLE_REDIRECT_URI || `${BASE_URL}/callback/google`
);

app.get('/auth/google', (req, res) => {
  const url = oauth2Client.generateAuthUrl({
    access_type: 'offline',
    scope: ['https://www.googleapis.com/auth/calendar.readonly'],
    prompt: 'consent'
  });
  res.redirect(url);
});

app.get('/callback/google', async (req, res) => {
  const code = req.query.code;
  try {
    const { tokens } = await oauth2Client.getToken(code);
    oauth2Client.setCredentials(tokens);
    store.google = tokens;
    saveStore();
    res.send('<p>Google Calendar authenticated. You can close this tab.</p>');
  } catch (e) {
    console.error('Google callback error', e.message);
    res.status(500).send('Error during Google auth');
  }
});

app.get('/api/calendar/events', async (req, res) => {
  if (!store.google) return res.status(400).json({ error: 'Not authenticated with Google' });
  oauth2Client.setCredentials(store.google);
  const calendar = google.calendar({ version: 'v3', auth: oauth2Client });
  try {
    const result = await calendar.events.list({
      calendarId: 'primary',
      timeMin: (new Date()).toISOString(),
      maxResults: 10,
      singleEvents: true,
      orderBy: 'startTime'
    });
    res.json(result.data.items || []);
  } catch (e) {
    console.error('Google Calendar error', e.message);
    res.status(500).json({ error: 'Google Calendar API error' });
  }
});

app.get('/tokens', (req, res) => res.json(store));

app.listen(PORT, () => {
  console.log(`Bhondu bridge running at ${BASE_URL}`);
  // offer to open in default browser
  open(`${BASE_URL}`).catch(() => {});
});
