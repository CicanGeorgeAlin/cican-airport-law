#!/usr/bin/env python3
"""Static smoke checks for the chat-first CICAN Airport Law homepage."""
from html.parser import HTMLParser
from pathlib import Path

html = Path("index.html").read_text(encoding="utf-8")
curriculum = Path("data/curriculum-foundations.v1.json").read_text(encoding="utf-8")
required = [
    'id="chat"', 'id="composer"', 'id="messageInput"', 'id="airport"',
    'id="journey"', 'id="coverage"', 'id="quick"',
    "function startLesson()", "function askLesson()", "function detective()",
    "function send(text)", "data/curriculum-foundations.v1.json",
    "data/airport-catalogue.v1.json", "aria-live",
]
missing = [item for item in required if item not in html]
if missing:
    raise SystemExit("Chat homepage smoke check failed; missing: " + ", ".join(missing))
for forbidden in ('class="nav"', 'Catch CICAN', 'Defend CICAN', 'Quick Challenge'):
    if forbidden in html:
        raise SystemExit("Legacy navigation still appears in public homepage: " + forbidden)
if "No source, no verified legal conclusion." not in curriculum:
    raise SystemExit("Evidence-first lesson takeaway missing")
if "No questions or legal conclusions have been invented." in html:
    raise SystemExit("Unexpected stale prototype fallback copy")

class IDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []
    def handle_starttag(self, tag, attrs):
        self.values.extend(value for key, value in attrs if key == "id")

parser = IDs()
parser.feed(html)
duplicates = sorted({value for value in parser.values if parser.values.count(value) > 1})
if duplicates:
    raise SystemExit("Duplicate HTML IDs: " + ", ".join(duplicates))
if html.count("addEventListener") < 5:
    raise SystemExit("Expected interactive chat and journey handlers")
if r"\\nfunction" in html or r"\\nconst" in html:
    raise SystemExit("Malformed literal newline escape found in homepage JavaScript")
if "function savePreference(" not in html or "function readPreference(" not in html:
    raise SystemExit("Journey preference helpers missing")
if "loadAirportCatalogue();" not in html or "catalogueFallback" not in html:
    raise SystemExit("Airport catalogue live-load/fallback path missing")
if 'getElementById(\'composer\').addEventListener(\'submit\'' not in html:
    raise SystemExit("Message composer submit handler missing")
if 'querySelectorAll(\'[data-prompt]\')' not in html or "newChat" not in html:
    raise SystemExit("Quick prompt or new conversation handlers missing")
print("Chat homepage smoke check passed: chat-first shell, journey controls, lesson loader, prompts and unique IDs.")
