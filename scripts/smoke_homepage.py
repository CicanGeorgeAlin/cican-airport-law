#!/usr/bin/env python3
"""Static smoke checks for the CICAN global airport discovery homepage."""
from html.parser import HTMLParser
from pathlib import Path

html = Path("index.html").read_text(encoding="utf-8")
required = [
    'id="theme"', 'aria-pressed="false"', 'id="search"', 'id="q"',
    'id="airportGrid"', 'id="empty"', 'id="airports"', 'id="knowledge"',
    'id="trust"', 'function render(list)', "function search()",
    "addEventListener('submit'", "addEventListener('click'",
    "prefers-reduced-motion", "focus-visible", "#090d18", "#151d31",
    "#d94b55", "#7844b8", "#167b99",
    "International frameworks", "Regional law", "National legislation",
    "Airport-specific rules", "Passenger rights", "Practical guidance",
    "Dublin Airport", "Singapore Changi Airport", "London Heathrow Airport",
    "John F. Kennedy International Airport", "Bucharest Henri Coandă International Airport",
    "Directory preview:", "not proof of complete worldwide inventory",
]
missing = [item for item in required if item not in html]
if missing:
    raise SystemExit("Airport homepage smoke check failed; missing: " + ", ".join(missing))
if "No source, no verified legal conclusion." in html:
    raise SystemExit("Legacy chat-first homepage content remains")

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
if html.count("addEventListener") < 3:
    raise SystemExit("Expected search and theme interaction handlers")
if "setAttribute('aria-pressed'" not in html:
    raise SystemExit("Theme toggle does not update its accessible pressed state")
if "document.querySelector('meta[name=\\"theme-color\\"]')" not in html:
    raise SystemExit("Theme toggle does not synchronise browser theme colour")
print("Airport homepage smoke check passed: global discovery shell, six starter airports, six knowledge categories, search/theme handlers, focus states, reduced motion and unique IDs.")
