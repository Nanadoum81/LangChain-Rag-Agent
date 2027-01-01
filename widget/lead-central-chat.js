/* Lead Central chat widget — embeddable version of the ask agent.
 *
 * Usage on any page:
 *   <script src="https://YOUR-HOST/lead-central-chat.js"
 *           data-server="https://YOUR-AGENT-SERVER"></script>
 *
 * The widget is front-end only. It talks to the Lead Central agent server
 * (server.py in this repo) at data-server: POST /ask with a session_id, so
 * conversations carry memory and every answer keeps its citations. Live
 * questions (pricing, run counts) are answered by the server from Lead
 * Central's records.
 *
 * HOSTING NOTE: the agent server must be running somewhere reachable —
 * it holds the connector credentials server-side. A static host (e.g.
 * GitHub Pages) cannot run it, and no API key ever belongs in this file
 * or any other client-side code. See widget/README.md.
 */
(function () {
  "use strict";
  var script = document.currentScript;
  var SERVER = (script && script.getAttribute("data-server")) || "http://localhost:8000";
  var sessionId = null;

  var css = [
    "#lcw-btn{position:fixed;right:20px;bottom:20px;z-index:99990;background:#1a1a1a;color:#fff;border:0;border-radius:999px;padding:13px 20px;font:600 14px/1 system-ui,sans-serif;cursor:pointer;box-shadow:0 6px 24px rgba(0,0,0,.28)}",
    "#lcw-panel{position:fixed;right:20px;bottom:76px;z-index:99990;width:min(380px,calc(100vw - 32px));height:min(540px,calc(100vh - 110px));background:#fff;border:1px solid #ddd;border-radius:12px;box-shadow:0 16px 48px rgba(0,0,0,.25);display:none;flex-direction:column;overflow:hidden;font:14px/1.5 system-ui,sans-serif;color:#1a1a1a}",
    "#lcw-panel.open{display:flex}",
    "#lcw-head{background:#1a1a1a;color:#fff;padding:12px 16px;font-weight:600;display:flex;justify-content:space-between;align-items:center}",
    "#lcw-head button{background:none;border:0;color:#fff;cursor:pointer;font-size:13px;text-decoration:underline}",
    "#lcw-msgs{flex:1;overflow-y:auto;padding:14px 16px;display:flex;flex-direction:column;gap:12px}",
    ".lcw-q{align-self:flex-end;background:#1a1a1a;color:#fff;border-radius:12px 12px 2px 12px;padding:8px 12px;max-width:88%}",
    ".lcw-a{align-self:flex-start;background:#f4f2ec;border-radius:12px 12px 12px 2px;padding:8px 12px;max-width:94%;white-space:pre-wrap;word-wrap:break-word}",
    ".lcw-src{font-size:12px;color:#666;margin-top:6px}",
    "#lcw-form{display:flex;gap:8px;padding:10px;border-top:1px solid #e5e5e5}",
    "#lcw-input{flex:1;font:inherit;padding:9px 11px;border:1px solid #ccc;border-radius:8px;min-width:0}",
    "#lcw-send{font:inherit;font-weight:600;background:#1a1a1a;color:#fff;border:0;border-radius:8px;padding:9px 16px;cursor:pointer}",
    "#lcw-send:disabled{opacity:.5;cursor:wait}"
  ].join("\n");
  var style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  var btn = document.createElement("button");
  btn.id = "lcw-btn";
  btn.textContent = "Ask Lead Central";
  var panel = document.createElement("div");
  panel.id = "lcw-panel";
  panel.innerHTML =
    '<div id="lcw-head"><span>Lead Central — ask the feed research</span>' +
    '<button type="button" id="lcw-new">new chat</button></div>' +
    '<div id="lcw-msgs"></div>' +
    '<form id="lcw-form"><input id="lcw-input" type="text" autocomplete="off" ' +
    'placeholder="Ask about feeds, pricing, or this morning\u2019s leads\u2026">' +
    '<button id="lcw-send" type="submit">Ask</button></form>';
  document.body.appendChild(btn);
  document.body.appendChild(panel);

  var msgs = panel.querySelector("#lcw-msgs");
  var form = panel.querySelector("#lcw-form");
  var input = panel.querySelector("#lcw-input");
  var send = panel.querySelector("#lcw-send");

  function addMsg(cls, text) {
    var div = document.createElement("div");
    div.className = cls;
    div.textContent = text;
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
    return div;
  }

  btn.addEventListener("click", function () {
    panel.classList.toggle("open");
    if (panel.classList.contains("open")) input.focus();
  });

  panel.querySelector("#lcw-new").addEventListener("click", function () {
    if (sessionId) {
      fetch(SERVER + "/reset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId })
      }).catch(function () {});
    }
    sessionId = null;
    msgs.innerHTML = "";
    input.focus();
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var q = input.value.trim();
    if (!q) return;
    input.value = "";
    addMsg("lcw-q", q);
    var bubble = addMsg("lcw-a", "searching\u2026");
    send.disabled = true;
    var payload = { question: q, k: 4 };
    if (sessionId) payload.session_id = sessionId;
    fetch(SERVER + "/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        send.disabled = false;
        if (data.error) { bubble.textContent = data.error; return; }
        if (data.session_id) sessionId = data.session_id;
        var text = String(data.answer || "").replace(
          /^Extractive mode \(no LLM configured\)[^\n]*\n+/, ""
        );
        bubble.textContent = text;
        if (data.sources && data.sources.length) {
          var src = document.createElement("div");
          src.className = "lcw-src";
          src.textContent =
            "Sources: " +
            data.sources
              .map(function (s, i) { return "[" + (i + 1) + "] " + s.source; })
              .join(" · ");
          bubble.appendChild(src);
        }
        msgs.scrollTop = msgs.scrollHeight;
      })
      .catch(function () {
        send.disabled = false;
        bubble.textContent = "The agent server did not answer. Try again.";
      });
  });
})();
