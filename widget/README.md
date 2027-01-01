# Lead Central chat widget

An embeddable version of the ask agent for leadcentralaz.com (or any
page). One script tag:

```html
<script src="https://YOUR-HOST/lead-central-chat.js"
        data-server="https://YOUR-AGENT-SERVER"></script>
```

`lead-central-chat.js` is self-contained (no libraries, no assets). It
renders a chat bubble, keeps a server session (conversation memory —
follow-ups resolve against prior turns), and shows each answer's
citations. `demo.html` in this folder is a minimal host page proving the
embed against a local server.

## The one remaining step for public deployment

The widget is front-end only. It needs the agent server (`server.py`)
running somewhere publicly reachable over HTTPS, and `data-server`
pointed at it. That step is **not** done, deliberately:

- leadcentralaz.com is served from GitHub Pages — static hosting. It
  cannot run the Python server, and it cannot hold credentials.
- The server's connectors (OpenAI, Deepgram, ElevenLabs) authenticate
  with credentials held in Muse's registered connections and swapped in
  server-side by authd. No API key exists in this widget, the ask page,
  or any client-side code, and none ever should.
- So public deployment = host `server.py` (plus `rag.py`, `livedata.py`,
  `voice.py`, `corpus/`, `index/`) on a small always-on host in
  Emmanuel's own infrastructure, put it behind HTTPS, and set
  `data-server` to that origin. The widget code does not change.

Until that hosting step is taken, the conversational agent runs on the
local server only, and this widget is shipped as code — not as a live
public deployment.
