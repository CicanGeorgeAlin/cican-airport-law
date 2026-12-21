# CATCH CICAN — VISUAL EXPERIENCE DIRECTION V1

**Status:** Recommended implementation direction  
**Product:** CICAN AIRPORT LAW  
**Game:** CATCH CICAN — THE AIRPORT LAW CHALLENGE

## 1. Recommended visual approach: 2.5D illustrated adventure

Build a mobile-first, 2D illustrated game with a subtle 2.5D / isometric airport world. Use layered scenes, expressive character animation, depth, shadows, parallax and lively environmental details to create a dimensional feel without the performance and production cost of a full 3D game engine.

The interface should feel like a polished, playful adventure game, not a static legal portal or a generic multiple-choice quiz.

Why this approach:
- Runs smoothly on ordinary phones and airport Wi-Fi.
- Loads quickly and remains accessible.
- Allows expressive characters and scenes without a large 3D production pipeline.
- Works well with responsive web technologies and GitHub Pages.
- Makes it practical to add airports, zones, scenarios and characters in stages.
- Keeps legal text, citations and evidence panels readable and accessible.

## 2. The airport world

The main screen is an illustrated airport terminal viewed in a friendly isometric / 2.5D perspective. It can contain interactive destinations such as:
- Landside terminal
- Check-in and baggage
- Security checkpoint
- Departure gates
- Airside access-control boundary
- Airport roads and vehicle access

Dublin and Shannon are selectable worlds. Each location's real-world rules and scenario content must be researched and verified separately. Illustrations are representative game environments, not claims about exact airport layouts or security arrangements.

## 3. CICAN character

Create a distinctive illustrated CICAN avatar: approachable, expressive, confident, calm, clever and cheerful, with a knowing smile and playful gestures. The art direction can have a polished 3D-cartoon finish while remaining a lightweight 2D asset.

Character presentation:
- A recognisable main avatar with a consistent silhouette and outfit.
- A small profile / dialogue portrait for mobile screens.
- A few clear expression states: friendly, curious, amused, thoughtful, surprised and serious.
- Small gestures and reactions tied to dialogue and scenario outcomes.
- Humour should be conveyed through expressions, timing and short lines, not aggressive behaviour.

Use the founder's authentic photograph as a reference only after it is available and visually confirmed. Do not invent a likeness or substitute an unrelated portrait. A generic temporary avatar may be used for layout development and must be clearly treated as a placeholder.

## 4. Character movement and animation

Start with lightweight sprite-like 2D animation and CSS/SVG motion:
- Idle breathing / gentle movement
- Walk cycle between scene points
- Wave, shrug, point to a legal source, thoughtful pose
- Reaction animations for correct, incomplete and incorrect answers
- Short celebratory animation for learning achievements

Respect reduced-motion settings. Animations must never delay reading, block controls or create flashing effects.

## 5. Core game screen

Each scenario screen should combine:
1. Illustrated airport scene and visible character.
2. Short narrative setup and clearly stated facts.
3. Player role and airport selector.
4. A decision or legal-argument prompt.
5. Answer choices or structured argument input.
6. Evidence drawer showing source category, exact source, pinpoint provision, applicability and verification status.
7. Explanation of why an answer is supported, incomplete, unsupported or inconclusive.
8. Progress and next challenge.

Do not present unverified legal claims as correct answers. Until a scenario has passed legal review, mark it as a prototype or learning exercise and do not award a definitive legal verdict.

## 6. Personality and dialogue

CICAN is calm, composed, confident, quick-thinking, sociable and funny. His humour is lightly sarcastic and aimed at weak arguments, confusing bureaucracy and airport absurdities — never at vulnerable people or serious incidents.

Sample dialogue:
- “Interesting claim. Which section are we relying on?”
- “A confident answer is lovely. An accurate citation is even lovelier.”
- “Plot twist: the rule has an exception.”
- “No drama at the terminal. Just facts, please.”

CICAN can be wrong and learn. The evidence decides the outcome.

## 7. Colour and interface

Retain the approved palette:
- Electric purple
- Sunshine yellow
- Coral pink
- Turquoise
- Fresh green for verified positive outcomes only
- Warm orange for caution
- Deep navy
- Warm off-white

Use bright colour for the game world and navigation. Use a calmer, high-contrast evidence panel for legal text. Never rely on colour alone for legal status or correctness.

## 8. Game progression

- Role selection: passenger, airport staff, security, Gardaí/police scenarios where legally appropriate, or learner.
- Airport selection: Dublin or Shannon.
- Scenario collections by airport zone and legal theme.
- Quick challenges and longer investigations.
- Role reversals to replay the same issue from the other side.
- XP and achievements for source checking, correct application, fairness and recognising uncertainty.
- Friendly retries and explanations rather than punitive failure.
- Gentle progress tracking; no manipulative pressure or countdowns for real-world decisions.

## 9. Technical implementation

Use a lightweight, web-native approach suitable for GitHub Pages:
- Semantic HTML, CSS and JavaScript for the application shell.
- SVG for crisp scalable characters, icons and scene elements where appropriate.
- CSS transitions and small sprite animations for character movement.
- Keep game content, legal source records and interface presentation separate.
- Keep legal content data-driven so new scenarios can be added without redesigning the interface.
- Build responsive mobile-first layouts, keyboard support, screen-reader labels and reduced-motion handling.

Do not introduce a heavyweight 3D engine for the first release. Reconsider a dedicated 3D layer only if real user testing demonstrates that it adds enough value to justify its performance and maintenance costs.

## 10. First playable milestone

The first playable milestone should include:
- A vibrant game-first home screen.
- Airport and role selection.
- One illustrated terminal scene.
- One short, clearly labelled prototype scenario.
- A working choice-and-feedback loop.
- A source/evidence drawer with verification labels.
- A character avatar with several expressive states.
- Responsive layout and basic accessibility checks.

The first prototype scenario must not pretend to be a verified legal ruling. Replace it with a researched and reviewed legal scenario only after its official sources, pinpoint provisions, airport applicability and role authority have been checked.

## 11. Product decision

**Use 2.5D illustrated 2D as the default art and interaction direction.** It offers the strongest balance of character, delight, mobile performance, accessibility, maintainability and practical delivery for the first version of CATCH CICAN.
