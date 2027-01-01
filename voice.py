"""Voice in/out for the Lead Central agent, via Emmanuel's connectors.

Speech-to-text — Deepgram (custom.deepgram connector):
    POSTs the audio to api.deepgram.com/v1/listen with the connector's
    surrogate credential in Deepgram's documented scheme,
    `Authorization: Token <surrogate>`; authd swaps the surrogate for the
    real key on the approved request. The raw key never enters this
    process. NOTE (verified Jan 1, 2027): the stored custom.deepgram
    credential is currently REJECTED by Deepgram (401 INVALID_AUTH on the
    projects read, the speak smoke test, and a direct transcription call
    in the correct Token scheme), and the registered placement carries a
    typo'd header name ("Authorizatiom"). Until the connection is
    re-registered with a valid key, transcribe() surfaces Deepgram's 401
    as a VoiceError — it does not fall back to any other credential.

Text-to-speech — ElevenLabs (elevenlabs connector):
    Drives the connector CLI (creative_generate_speech -> poll the flow ->
    creative_get_generations -> download the MP3). The CLI holds the
    ElevenLabs connection; no key material touches this process either.
    Verified end-to-end Jan 1, 2027 (84,878-byte MP3 of a Lead Central
    sentence, voice "Lucas S - Clear, Natural Storytelling").
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")

ELEVENLABS_CLI = "/opt/hatch/bin/elevenlabs-connector-cli"
DEFAULT_VOICE_ID = os.environ.get(
    "ELEVENLABS_VOICE_ID", "nZzQDMogjqjlMOFgWkpb"  # Lucas S — Clear, Natural Storytelling
)
TTS_MODEL = "eleven_v4"


class VoiceError(RuntimeError):
    pass


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


# ---------------------------------------------------------------------------
# Speech-to-text (Deepgram)
# ---------------------------------------------------------------------------
def transcribe(audio: bytes, content_type: str = "audio/webm") -> str:
    from dynamic_credentials import dynamic_credential_entry

    entry = dynamic_credential_entry("custom.deepgram")
    surrogate = str(entry["surrogate"]).strip()
    request = urllib.request.Request(
        "https://api.deepgram.com/v1/listen?model=nova-2&smart_format=true",
        data=audio,
        method="POST",
        headers={
            "Authorization": f"Token {surrogate}",
            "Content-Type": content_type,
        },
    )
    try:
        with urllib.request.build_opener(_NoRedirect()).open(
            request, timeout=120
        ) as response:
            payload = json.loads(response.read())
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:300]
        raise VoiceError(
            f"Deepgram transcription failed: HTTP {exc.code} {detail}"
        ) from exc
    try:
        return payload["results"]["channels"][0]["alternatives"][0]["transcript"]
    except (KeyError, IndexError, TypeError) as exc:
        raise VoiceError("Deepgram returned no transcript for that audio") from exc


# ---------------------------------------------------------------------------
# Text-to-speech (ElevenLabs connector CLI)
# ---------------------------------------------------------------------------
def _cli(tool: str, args: dict) -> dict:
    proc = subprocess.run(
        [ELEVENLABS_CLI, tool, "--arguments-json", json.dumps(args)],
        capture_output=True,
        text=True,
        timeout=180,
    )
    try:
        payload = json.loads(proc.stdout)
    except ValueError as exc:
        raise VoiceError(
            f"ElevenLabs connector ({tool}) returned unreadable output: "
            f"{proc.stdout[:200]} {proc.stderr[:200]}"
        ) from exc
    if payload.get("isError"):
        raise VoiceError(f"ElevenLabs connector ({tool}) errored: {proc.stdout[:300]}")
    return payload.get("structuredContent") or {}


def speak(text: str, voice_id: str = DEFAULT_VOICE_ID) -> bytes:
    """Generate speech for `text` and return MP3 bytes."""
    started = _cli(
        "creative_generate_speech",
        {
            "context": "Lead Central ask agent spoken reply",
            "prompt": text,
            "voice_id": voice_id,
            "model_id": TTS_MODEL,
            "generations_count": 1,
        },
    )
    flow_id = started.get("flow_id")
    pending = started.get("pending") or []
    if not flow_id or not pending:
        raise VoiceError("ElevenLabs generation did not start (no flow/pending)")
    generation_id = pending[0]["generation_id"]
    node_id = pending[0].get("node_id") or started.get("node_id")

    # Poll the flow until the generation node completes (bounded).
    deadline = time.time() + 150
    while time.time() < deadline:
        flow = _cli(
            "creative_get_flow",
            {"context": "Polling the ask-agent speech generation", "flow_id": flow_id},
        )
        states = {
            s["node_id"]: s["status"] for s in flow.get("node_run_states", [])
        }
        status = states.get(node_id)
        if status == "completed":
            break
        if status in {"failed", "error"}:
            raise VoiceError(f"ElevenLabs generation failed (node {status})")
        time.sleep(5)
    else:
        raise VoiceError("ElevenLabs generation did not complete in time")

    gens = _cli(
        "creative_get_generations",
        {
            "context": "Fetching the ask-agent speech audio",
            "flow_id": flow_id,
            "generation_ids": [generation_id],
        },
    )
    generations = gens.get("generations") or []
    if not generations or generations[0].get("status") != "completed":
        raise VoiceError("ElevenLabs generation completed without audio")
    url = generations[0].get("full_res_url") or generations[0].get("preview_url")
    if not url:
        raise VoiceError("ElevenLabs generation returned no audio URL")
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()
