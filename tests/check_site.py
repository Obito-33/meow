#!/usr/bin/env python3
"""Dependency-free structural and JavaScript syntax checks for the Meow MVP."""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"
source = HTML.read_text(encoding="utf-8")

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.has_main = False
        self.has_title = False
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "main":
            self.has_main = True
    def handle_data(self, data):
        if "MEOW — Talk to Your Cat" in data:
            self.has_title = True

parser = SiteParser()
parser.feed(source)
parser.close()
assert parser.has_main, "Missing main landmark"
assert parser.has_title, "Missing or outdated page title"
assert len(parser.ids) == len(set(parser.ids)), "Duplicate HTML id found"
required_ids = {
    "speakMessage", "messageText", "speechLang", "speechLangCustom", "intentChoice", "translateMessage", "translatedResult", "playCatCue", "cueStatus", "speechStatus", "catStart", "catStop",
    "catAudio", "analyzeCat", "audioInsights", "observations",
    "saveEntry", "clearNotes", "historyList", "deleteHistory", "replySound", "replyBody", "replyContext", "interpretReply", "replyInterpretation",
}
missing = sorted(required_ids - set(parser.ids))
assert not missing, f"Missing required UI elements: {missing}"
assert "navigator.mediaDevices.getUserMedia" in source, "Microphone capture is missing"
assert "MediaRecorder" in source, "MediaRecorder integration is missing"
assert "URL.revokeObjectURL" in source, "Object URL cleanup is missing"
assert "decodeAudioData" in source, "Local audio analysis is missing"
assert "function detectIntent(raw)" in source, "Intent detection is missing"
assert "aiIntentBtn" in source, "OpenRouter AI UI integration is missing"
assert "/api/intent" in source, "Local intent API request is missing"
assert "new AudioCtx()" in source, "Local synthetic cue generation is missing"
assert "SpeechRecognition" in source, "Optional speech recognition is missing"
assert "speechLangCustom" in source and "BCP-47" in source, "Custom speech language selection is missing"
assert "synthetic cat-like cue" in source, "Cue limitations are not explained"
assert "does not simply pitch-shift your voice" in source, "Separate generated cue output must be explained"
assert "Use OpenRouter AI through the local Python backend when configured" in source, "OpenRouter AI integration description is missing"
assert "selectedIntent==='space'" in source, "Give-space safety behaviour is missing"
assert "Explore a possible meaning" in source, "Cat response context guide is missing"
assert "not a translation or medical assessment" in source, "Interpretation uncertainty note is missing"
assert "body" in source and "context" in source, "Context-based interpretation inputs are missing"
assert "innerHTML" not in source, "Avoid unsafe HTML injection APIs"
assert "fetch(\"https://" not in source and "fetch(\"http://" not in source, "Unexpected external network request found in page source"

scripts = re.findall(r"<script[^>]*>(.*?)</script>", source, flags=re.S | re.I)
assert scripts, "No inline application script found"
with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as js:
    js.write("\n".join(scripts))
    script_path = Path(js.name)
try:
    subprocess.run(["node", "--check", str(script_path)], check=True)
finally:
    script_path.unlink(missing_ok=True)

assert (ROOT / "docs" / "AI_RESEARCH_PLAN.md").exists(), "AI research plan is missing"
assert (ROOT / "data" / "README.md").exists(), "Dataset preparation guide is missing"
assert (ROOT / "data" / "cat_observations_template.csv").exists(), "Dataset metadata template is missing"
print("MEOW checks passed: HTML structure, controls, privacy guardrails, research plan, dataset schema, and JavaScript syntax.")
