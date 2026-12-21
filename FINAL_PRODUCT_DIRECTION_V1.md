# CICAN AIRPORT LAW — FINAL PRODUCT DIRECTION V1

**Status:** LOCKED PRODUCT DIRECTION  
**Founder:** CICAN GEORGE ALIN  
**Product:** CICAN AIRPORT LAW  
**Core experience:** CATCH CICAN — THE AIRPORT LAW CHALLENGE  
**Initial environment:** Dublin Airport, Terminal 1 public passenger areas  
**Delivery:** Mobile-first web game, with PWA capability as a later release requirement

## 1. The decision

Build one coherent, walkable airport-law learning game. Do not build a conventional legal website, a collection of disconnected mini-games, or a full airport simulator.

The airport is the world. CICAN is the central character. Verified legal and operational sources are the knowledge foundation. Scenario gameplay is the teaching method. Demonstrated understanding is the outcome.

**Product promise:** Explore the airport. Understand the rules. Make your case with evidence.

**Governing principle:** ONE AIRPORT. ONE LEARNING WORLD. COMPLETE KNOWLEDGE.

## 2. The single core loop

**EXPLORE → ENCOUNTER → INVESTIGATE → CHOOSE A ROLE → MAKE YOUR CASE → CHECK THE EVIDENCE → RECEIVE FEEDBACK → LEARN → CONTINUE.**

Every major feature must strengthen this loop. If a feature does not improve airport exploration, practical learning, evidence quality, accessibility, or progress, it is not a priority.

## 3. First release target: one complete vertical slice

Complete and validate one coherent journey in the public passenger area of Dublin Airport Terminal 1 before expanding the world.

The vertical slice must include:

1. A recognisable, research-based public passenger environment.
2. A mobile-controlled player character and reliable movement.
3. CICAN with a consistent visual identity, including the supplied burgundy outfit reference.
4. A small number of meaningful public-area destinations and interactions.
5. At least one practical, branching airport-law learning scenario.
6. Catch CICAN and Defend CICAN perspectives, with role reversal where appropriate.
7. An evidence panel with exact source links, pinpoint references where available, source category, applicability and verification status.
8. Feedback that distinguishes supported, unsupported, partly supported and inconclusive outcomes.
9. A short lesson and a way to revisit the learning.
10. Reliable saved progress, with the storage limitations clearly explained.

The first slice is not complete merely because the character can walk. It is complete when a player can explore, encounter a scenario, reason from evidence, learn and resume progress.

## 4. Airport scope and fidelity

- Start with Terminal 1 public passenger-facing areas only.
- Research architecture, public layouts, signs, facilities, passenger-facing routes and visual details from current authoritative and reliable references.
- Record the provenance and confidence of important reconstruction decisions.
- Do not invent dimensions, layouts, facilities or routes.
- Expand to further Terminal 1 areas only when the current area is coherent and usable.
- Add Terminal 2 after the first Terminal 1 experience meets its acceptance criteria.
- Add Shannon Airport only as a separately researched environment with its own applicable rules.

This is an educational digital environment, not an official airport map or live navigation service.

Do not reproduce sensitive security infrastructure, screening vulnerabilities, restricted operational layouts, access-control mechanisms or staff-only routes. Show restricted areas only as safe, clearly marked boundaries.

## 5. CICAN character

CICAN is the player's memorable guide and challenger: calm, confident, observant, sociable, cheerful, quick-thinking and witty.

Preserve the supplied portrait's recognisable likeness and exact burgundy Lambretta outfit when creating the character asset. Do not substitute an unrelated generic outfit.

CICAN is not always right. He can be challenged, corrected and persuaded by evidence. He respects valid instructions and lawful authority. Humour must never undermine safety, dignity or legal accuracy.

## 6. The game and learning model

Use three perspectives within the same scenario system:

- **Catch CICAN:** establish whether a proposed action, instruction or intervention has a supported basis.
- **Defend CICAN:** test a claim made against CICAN and respond using applicable evidence. CICAN must also recognise valid requirements.
- **Independent review:** assess the facts and both arguments against the verified sources.

The game must not assume that a passenger, employee, security worker or official is automatically right. A job title alone does not establish a legal power.

Reward source identification, correct interpretation, role and authority, factual application, exceptions, safeguards, proportionality and recognition of uncertainty. Do not reward aggression or confidence without evidence.

A simulated result is educational feedback, not a real legal ruling or individual legal advice.

## 7. Legal evidence standard

Keep these source types distinct:

- Irish primary legislation and statutory instruments
- Directly applicable EU law
- Airport bye-laws
- Airport/operator policies and conditions
- Airline conditions
- Official guidance and general information

Each published legal source should have a stable identifier, exact title, official publisher and URL, pinpoint provision, jurisdiction and airport applicability, legal status, relevant dates, exceptions and conditions, last-checked date, verification status and connected learning content.

Never invent a citation, quotation, power, exception or conclusion. Do not call a policy or airline condition legislation. If facts or sources are incomplete, state what remains uncertain. Unverified scenarios must not produce definitive legal verdicts.

## 8. Product architecture and priorities

Build in this order:

1. **Playable foundation:** stable movement, camera, mobile controls, character, interaction and accessible interface.
2. **Complete first learning journey:** one scenario, branching decisions, role perspectives, evidence panel, feedback and progress.
3. **Airport reconstruction:** deepen Terminal 1 public areas, then expand to Terminal 2.
4. **Evidence infrastructure:** structured source registry, version history, provenance, review status and scenario-to-source links.
5. **Curriculum:** research and verify the full passenger journey and relevant airport-law topics.
6. **Learning progression:** learning passport, revision, mastery assessment and flexible short or long sessions.
7. **Reliability:** accessibility, performance, privacy, offline support and PWA installation.
8. **Expansion:** Shannon Airport, only after Dublin has passed its quality gates.

Keep airport presentation, game mechanics, learning content and legal-source data separate in the codebase. Use structured, reusable scenario and source records rather than hard-coding legal claims into visual components.

## 9. Explicit non-goals for the first release

Do not prioritise:
- A huge map before one area is finished.
- Photorealistic 3D or expensive technology for its own sake.
- Multiplayer, social feeds or leaderboards.
- A chatbot that answers legal questions without source-grounded controls.
- Live flight, security or operational systems.
- Native app-store packaging before the web experience is stable.
- Large volumes of unverified scenarios.
- Decorative features that delay the core learning loop.

A fast, accessible 2.5D web game is the chosen approach. PWA support comes after the core experience is reliable. A native Android/Play Store release is a separate later project, not something the current GitHub Pages site should claim to provide.

## 10. Quality gates

A stage is complete only when its acceptance criteria are met and the work has been checked.

- **Playability:** controls, movement, interaction and scenario completion work on target mobile layouts.
- **World quality:** public-area layout and visual decisions have traceable references; uncertainties are labelled.
- **Character quality:** likeness and outfit match the supplied reference and remain consistent.
- **Legal quality:** every scored legal conclusion is supported by verified, applicable sources and reviewed facts.
- **Learning quality:** feedback explains the reasoning and supports later recall.
- **Reliability:** no critical interaction, accessibility or performance defects remain in the tested scope.
- **Honest reporting:** distinguish source inspection, static checks, automated tests and real-device/browser tests. Never claim a test that was not performed.

## 11. Definition of the first meaningful milestone

The first meaningful milestone is not “a bigger airport”. It is:

**A player can enter the Terminal 1 public environment, move as CICAN, interact with a location, complete a source-grounded Catch/Defend challenge, understand the result, and return later with progress preserved.**

Once that experience is genuinely good, expand it systematically. This is the final product direction unless evidence from testing demonstrates a material reason to change it.
