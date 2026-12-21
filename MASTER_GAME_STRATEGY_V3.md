# CICAN AIRPORT LAW — Master Game Development Blueprint V3.0

**Brand promise:** KNOW BEFORE YOU FLY.  
**Game philosophy:** PLAY. INVESTIGATE. UNDERSTAND.  
**Founder:** CICAN GEORGE ALIN  
**Initial airport scope:** Dublin Airport and Shannon Airport  
**Platform:** Mobile-first web game hosted on GitHub Pages.

## Product vision

Build a colourful, character-led airport adventure that teaches people to understand Irish airport law through fictional stories, interactive decisions, evidence investigation and carefully verified legal material. It must feel like a game, not a conventional information website.

## Permanent design principles

1. Legal accuracy always takes priority over entertainment.
2. Keep screens minimal, intuitive and mobile-first; favour one dominant action per screen.
3. CICAN's supplied illustrated portrait is the canonical mascot reference. Do not substitute a generic emoji or unrelated character.
4. Maintain a consistent cast, illustration style and fixed character identities.
5. Retain the established electric blue, purple, sunshine yellow, coral, turquoise, white and navy palette.
6. Prefer lightweight 2D interactive environments with polished character artwork, not a heavy 3D game engine.
7. Every visible interactive control must work and every decision must receive useful feedback.
8. Do not claim legal verification, testing, accreditation or deployment without evidence.
9. Preserve provenance and version history for legal content and scenarios.
10. Avoid collecting personal data unnecessarily.

## Complete feature specification

### A. Identity and visual experience
- CICAN mascot portrait, expressions and consistent character bible.
- Fictional recurring airport cast with stable names, roles, personalities and designs.
- Minimal homepage with a prominent Play action.
- Responsive layouts, readable typography, accessible controls and reduced-motion support.
- Original airport illustrations and reusable visual assets.

### B. Airport adventure world
- Illustrated 2D airport map and location-based navigation.
- Dublin and Shannon content kept distinct where airport-specific rules differ.
- Locations: check-in, security, departures, boarding, baggage reclaim, arrivals, airport roads and information desk.
- Progressive mission unlocking and visible journey progress.

### C. Story and mission engine
- Branching conversations and recurring storylines.
- Fictional passenger and staff characters.
- Investigation, interviews, clues, evidence collection and fact/assumption separation.
- Player roles and multiple plausible outcomes.
- Hints, replay, optional timed challenges and difficulty levels.
- Consequence-based learning, without representing simulated outcomes as legal rulings.

### D. Evidence-first legal engine
Keep these categories separate:
1. Irish legislation.
2. Irish statutory instruments.
3. Airport bye-laws.
4. Applicable EU law.
5. Airport operator policies.
6. Airline conditions.
7. Official guidance.

Every legal record must include a unique ID, source URL, exact provision, source category, jurisdiction, scope, people/situations covered, authority, conditions, exceptions, status, checked date, reviewer/status and connected scenarios. Unverified content must be clearly labelled and must not be presented as a verified legal answer.

### E. Learning and discovery
- Structured beginner-to-advanced curriculum.
- Searchable Evidence Vault and rulebook.
- Legal detective missions.
- Travel Companion mode with practical information and official links.
- Reviewed translations after English content is stable.
- Optional character audio with subtitles and user controls.

### F. Progression and assessment
- Experience points, levels, achievements and airport passport stamps.
- Knowledge score based on source selection, applicability, authority, conditions and reasoning, not just guessing.
- Personal learning statistics and progress resume.
- Curriculum-based final examination.
- CICAN programme completion certificate, clearly non-accredited unless formal accreditation is later obtained.
- Optional Challenge Arena for comparing arguments and evidence.

### G. Content operations and maintenance
- Scenario Studio for creating, validating, versioning and publishing missions without rewriting the game engine.
- Legal Change Monitor to identify possible amendments/repeals and flag affected entries for human review.
- Source provenance and scenario dependency tracking.
- Review dates and content statuses; stale or uncertain legal content is paused pending verification.

### H. Technical quality
- Keep the existing GitHub Pages application as the foundation; modularise incrementally.
- Separate game shell, character engine, airport world, scenario engine, legal data, evidence vault, progression and examination.
- Local progress saving initially; privacy-conscious account features only if justified.
- Installable PWA and practical offline access to previously cached learning content.
- Performance, responsive design, keyboard and screen-reader testing.
- Automated content/schema checks plus manual functional and legal review.

## Core gameplay loop

1. Enter an airport location.
2. Meet a character and discover a situation.
3. Investigate facts and collect clues.
4. Choose an action and explain the reasoning.
5. Find the relevant legal or operational source.
6. Test applicability, authority, conditions and exceptions.
7. See a clearly labelled simulated outcome and receive teaching feedback.
8. Earn progress and revisit the Evidence Vault.

## Development roadmap and acceptance gates

| Stage | Deliverable | Acceptance gate |
|---|---|---|
| 1. Identity foundation | Add mascot asset; simplify homepage; mobile navigation | Correct portrait loads on live site; layout works on mobile |
| 2. Game foundation | Modular screens, state and navigation | No dead controls; progress survives reload |
| 3. Character system | Character bible, expressions and dialogue | Consistent cast and dialogue rendering |
| 4. Airport world | Location map and unlock progression | Location selection and unlocks work |
| 5. Scenario engine | Branching missions and consequences | Choices produce tested, understandable outcomes |
| 6. Legal foundation | Structured source database and first verified cases | Every legal claim has traceable authoritative support |
| 7. Learning systems | Evidence Vault, lessons and detective missions | Search, source links and lesson completion work |
| 8. Progression | Passport, XP, achievements and knowledge score | Scoring is explainable, persistent and resistant to replay farming |
| 9. Assessment | Final exam and certificate | Assessment covers curriculum and certificate wording is accurate |
| 10. Production quality | PWA, accessibility, privacy, performance and audits | Test evidence recorded; deployment confirmed |

## First playable release — scope control

The first genuinely playable release should contain:
- The real CICAN mascot asset.
- A simplified homepage.
- One illustrated airport location.
- CICAN plus two supporting fictional characters.
- At least three branching missions.
- An evidence panel and clearly labelled source categories.
- Working local progress and a basic passport.
- Mobile and keyboard smoke tests.

Do not build the full airport map, voice acting, multiplayer, every language or a huge mission catalogue before the first playable release is stable.

## Release and reporting rules

For each development stage, report:
- Commit SHA and changed files.
- What was implemented.
- What was actually tested and the result.
- What remains incomplete or blocked.
- GitHub Actions / Pages status.
- Live website link only as a link; do not claim new changes are live until deployment is confirmed.
- Overall completion estimate, clearly labelled as an estimate and based on roadmap gates.

## Out of scope / safeguards

- No invented legal powers, citations, quotations, exceptions or restrictions.
- No security-bypass instructions or unsafe operational tactics.
- No impersonation or false endorsement by airports, airlines, regulators or law enforcement.
- No real-person sensitive incident data.
- No claims of university accreditation or professional qualification without formal evidence.
- No heavy 3D game engine or unnecessary backend in the first release.

**North-star experience:** A player opens the game, meets CICAN, enters an airport, investigates a situation, makes a decision, finds the applicable source, learns why it applies and earns progress. They return because the adventure is enjoyable and leave with better legal understanding.
