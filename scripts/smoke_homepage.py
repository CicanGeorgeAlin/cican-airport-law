#!/usr/bin/env python3
"""Static smoke checks for the CICAN Airport Law homepage."""
from html.parser import HTMLParser
from pathlib import Path
import re

html = Path("index.html").read_text(encoding="utf-8")
curriculum = Path("data/curriculum-foundations.v1.json").read_text(encoding="utf-8")
required = [
    'id="airportSelect"', 'id="journeyRole"', 'id="chatTranscript"',
    'id="chatAnswers"', 'id="chatHint"', 'id="chatRestart"',
    "function showLessonQuestion()", "function answerLesson(",
    "function finishLesson()", "function resetLesson()",
    "function loadAcademyLesson()", "data/curriculum-foundations.v1.json",
]
missing = [item for item in required if item not in html]
if missing:
    raise SystemExit("Homepage smoke check failed; missing: " + ", ".join(missing))
if "const academyLesson=[" in html:
    raise SystemExit("Lesson content must live outside the homepage")
if "No source, no verified legal conclusion." not in curriculum:
    raise SystemExit("Evidence-first lesson takeaway missing")
if "aria-live" not in html:
    raise SystemExit("Accessible live feedback region missing")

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
print("Homepage smoke check passed: airport controls, external curriculum loader, hint/restart, live feedback and unique IDs.")
