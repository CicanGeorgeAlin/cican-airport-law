# CICAN AIRPORT LAW — FINAL AUTOPILOT MASTER STRATEGY V4.0

**Status:** Controlling development strategy  
**Founder:** CICAN GEORGE ALIN  
**Brand promise:** KNOW BEFORE YOU FLY.  
**Game identity:** CATCH CICAN — THE AIRPORT LAW CHALLENGE  
**Main game engine:** Godot 4.x, real-time third-person 3D  
**Companion experience:** GitHub Pages website and lightweight browser learning companion  
**First playable environment:** Dublin Airport Terminal 1, public check-in hall only

> This V4 strategy consolidates the earlier V1/V3 documents and resolves their conflicting technology directions. If an older document conflicts with this strategy, V4 controls future development unless a documented test result justifies a change.

## 1. Product vision

Build a memorable, evidence-first airport-law adventure game. Players explore a carefully researched airport environment, meet recurring characters, investigate situations, make decisions, identify the applicable legal or operational source, explain their reasoning and learn from the outcome.

It must be enjoyable as a game and trustworthy as an educational resource. It is not a conventional legal website with quizzes added, and it is not an official airport simulator or navigation service.

**North star:** A player can enter an airport environment, meet CICAN, investigate a situation, make a reasoned decision, inspect the evidence, understand the outcome and return later with progress preserved.

## 2. Final technology and product architecture decision

The repository contains older 2.5D browser direction documents and a later Godot 4 migration plan. This V4 decision resolves that conflict:

- Godot 4.x is the long-term main game engine for the real-time third-person 3D experience.
- The current GitHub Pages HTML/CSS/JavaScript application remains the public project homepage and lightweight learning companion during development.
- The browser prototype is retained as a legacy/reference implementation. Do not silently describe it as the finished 3D game.
- The first Godot delivery target is a tested desktop/editor build. Android and web exports must each be tested separately before being promised or selected for production.
- A Godot web export is a feasibility target, not an assumption. If the tested web build is unsuitable for GitHub Pages/mobile browser delivery, keep the website as companion and select a suitable tested distribution route for the game.
- Do not create two competing full game implementations. Share scenario IDs, legal source records, character definitions and content schemas wherever practical.
- Avoid full photorealism or a huge simulator. Use stylised, polished 3D art, clear interactions and a bounded first environment.

## 3. Character identity — CICAN

The new repository asset `assets/cican-mascot.png` is the current approved visual reference for the homepage. The older `assets/cican-mascot.jpg` is retained only as a legacy asset and must not be used by the current homepage.

Preserve recognisable likeness and the approved burgundy outfit. Do not substitute an unrelated generic face or outfit. The PNG is a 2D reference image, not a finished 3D model.

### 3.1 Character production
1. Inspect and document the approved PNG reference.
2. Create a character design sheet with front, side and three-quarter views, proportions, face, glasses, beard, hair, burgundy jacket/outfit and colour references.
3. Produce a consistent stylised 3D model with appropriate topology, materials, rig and facial controls.
4. Validate likeness and outfit against the reference before producing animation.
5. Build an optimised level-of-detail model and mobile-friendly materials.
6. Maintain an asset register with author/origin, permissions/licence, format, dimensions, intended use and optimisation status.

### 3.2 Expression library
Create and name reusable expression states:
- welcoming / friendly;
- happy / celebrating;
- curious / investigating;
- thinking / analysing;
- confused;
- suspicious / questioning a claim;
- surprised;
- serious / safety-focused;
- explaining / teaching;
- disappointed but supportive after an incorrect answer.

### 3.3 Pose and animation library
- neutral idle and breathing;
- walk, turn and stop;
- wave and welcome;
- point to a clue or evidence panel;
- hold or present a passport;
- hold a document or tablet;
- explain a rule;
- shrug / ask a question;
- celebrate a milestone;
- supportive retry gesture.

Expressions and poses must preserve the same identity. Dialogue, game state and outcomes select expression/animation. Never generate unrelated versions of CICAN for different moods. The homepage may use the approved PNG or optimised expression renders; the 3D game uses the rigged model.

## 4. Supporting cast and character bible

Create stable, fictional teaching characters:
- **CICAN:** curious, funny, persistent investigator and player guide.
- **Alex:** calm, professional airport-operations learning character.
- **Mia:** observant, practical passenger-experience character.
- **Sam:** serious but friendly security-learning character.
- **Daniel:** detail-oriented customs-learning character.
- **Professor Rule:** knowledgeable, humorous legal explainer.

For every character define name, role, personality, dialogue voice, silhouette, body proportions, outfit, palette, facial features, expressions, poses, animation set and accessibility text. Characters are fictional; never imply they are actual airport employees or authorities. Their role does not itself establish legal powers.

## 5. Visual experience and UX

- Retain the approved palette: electric blue/purple, sunshine yellow, coral, turquoise, white and deep navy.
- Premium, colourful, friendly, polished stylised 3D art; clear readable interface.
- One dominant action per screen; minimal, intuitive navigation.
- CICAN should be prominent on the homepage and in the game. Increase the website character presentation beyond the small portrait, using contain rather than a tight crop.
- Use character expressions in dialogue, feedback, achievements and mission endings.
- Create a coherent airport visual language: signs, counters, seating, check-in screens, luggage, boarding-pass motifs and location markers, only where supported by evidence when depicting the real airport.
- Keep legal evidence panels calm, high contrast and readable.
- Responsive layouts, accessible labels, keyboard navigation, screen-reader support, scalable text and reduced-motion support.
- No flashing, manipulative timers or motion that obstructs reading.
- All controls must have a real working action. Remove dead links and decorative controls that look interactive.

## 6. Airport world and reconstruction

### 6.1 First release boundary
Only reconstruct the public passenger-facing check-in hall of Dublin Airport Terminal 1 for the first vertical slice.

Research and record public entrances, main architectural volumes, check-in zones, public passenger circulation, visible landmarks, passenger-facing signs and facilities. Do not invent dimensions, layouts, routes or facilities. Label estimated and unresolved details.

Each significant reconstructed feature must have:
- stable feature ID;
- description and type;
- terminal, public level and zone;
- source title, publisher and URL;
- source/capture date and checked date;
- evidence type;
- confidence (high/medium/low);
- measurement method and units, where applicable;
- status (verified/estimated/unresolved/superseded);
- uncertainty and conflict notes.

Official public maps may support public destinations and relative relationships. Photos may support visible details but do not alone prove hidden geometry or exact dimensions. Respect copyright and image reuse permissions.

### 6.2 Expansion after the first slice
1. Complete T1 public check-in hall.
2. Add further T1 public passenger areas.
3. Add T2 after T1 acceptance gates pass.
4. Research Shannon Airport independently and add it as a distinct environment.
5. Expand locations: check-in, public security approach, departures, boarding, baggage reclaim, arrivals, information desk and public roads.

Do not model security vulnerabilities, screening procedures in exploitable detail, access-control mechanisms, restricted operational layouts, staff-only routes or sensitive infrastructure. Restricted areas are represented only as safe boundaries.

This is an educational environment, not an official airport map or live navigation system.

## 7. Core game loop and modes

**EXPLORE → ENCOUNTER → INVESTIGATE → CHOOSE A ROLE → MAKE YOUR CASE → CHECK THE EVIDENCE → RECEIVE FEEDBACK → LEARN → CONTINUE.**

Modes:
- **Catch CICAN:** establish whether a proposed action or intervention has a supported basis.
- **Defend CICAN:** test a claim made against CICAN and respond with applicable evidence; also recognise and comply with valid restrictions.
- **Independent review:** evaluate facts and both arguments against verified sources.
- **Learn the Law:** guided source explanation.
- **Quick Airport Challenge:** short knowledge rounds.
- **Staff and Professional Practice:** deeper fictional learning scenarios, without unearned accreditation claims.
- **Detective Missions:** collect clues, interview fictional characters and distinguish facts from assumptions.
- **Challenge Arena:** optional comparison of evidence and reasoning, never aggression or volume.

The same scenario system should support role reversal. Player roles can include passenger, airport staff, security screening staff, airport operations/access-control, observer/learner and police/Garda role only when exact relevant powers are verified.

## 8. Scenario engine and story system

Every scenario has:
1. airport, area, time/context and learning objective;
2. fictional characters and dialogue;
3. verified facts, alleged facts and unknowns;
4. player role and available choices;
5. branching dialogue and consequences;
6. evidence and legal-source links;
7. model reasoning and acceptable alternative reasoning;
8. conditions, exceptions and uncertainty;
9. feedback and short takeaway;
10. difficulty, tags, prerequisites and version;
11. legal verification and publication status.

Gameplay features:
- branching conversations and recurring storylines;
- character reactions;
- clues, interviews and evidence collection;
- multiple plausible outcomes, including inconclusive;
- hints, replay and guided retry;
- beginner/intermediate/advanced difficulty;
- optional fictional timed knowledge rounds only where time does not distort legal reasoning;
- consequence-based learning;
- role reversal;
- memorable takeaway and source link after every mission.

Do not gamify violence, provide security evasion instructions or reward unsafe conduct. Emergencies defer to emergency services and authorised personnel.

## 9. Evidence-first legal knowledge engine

Keep these source categories distinct:
1. Irish legislation;
2. Irish statutory instruments and regulations;
3. airport bye-laws;
4. directly applicable EU law;
5. airport/operator policies and conditions;
6. airline conditions;
7. official guidance and general information.

Every legal record must include stable ID, exact title, official publisher, official URL, pinpoint provision, category, jurisdiction, airport applicability, people/situations covered, legal status, commencement/amendment/repeal data where relevant, authority, conditions, exceptions, safeguards, last-checked date, verification status, reviewer and connected scenarios.

A scored legal conclusion requires:
- verified facts;
- correct source category and exact provision;
- applicability to airport, place, person and situation;
- authority of the person acting;
- conditions, exceptions and procedure;
- scope and proportionality;
- clear explanation and next step.

Never invent powers, citations, quotations, exceptions or conclusions. Never call airline conditions or operator policy legislation. If evidence is incomplete, say so and allow an inconclusive outcome. A job title alone does not establish a legal power.

## 10. Evidence Vault and legal maintenance

Build a searchable Evidence Vault with:
- source category filters;
- search by topic, airport, source and provision;
- plain-English explanation alongside distinct legal text;
- provenance and checked dates;
- links from each source to affected missions;
- saved/revisited evidence and learning history.

Build a Legal Change Monitor that identifies potential amendment, repeal, replacement or changed official guidance and flags connected records and missions for human review. It must not silently change legal conclusions or automatically publish an unreviewed interpretation. Stale or uncertain legal content is paused or labelled pending review.

## 11. Curriculum, learning and progression

Curriculum:
1. airport foundations;
2. passenger knowledge;
3. security and safety;
4. airport authority;
5. rights and procedures;
6. advanced legal reasoning.

Include short lessons, definitions, examples, case studies, knowledge checks, source investigation, revision and a personal learning history. Add multilingual versions only after English content is stable and legal meaning has been reviewed.

Progression:
- XP and levels;
- airport passport and destination stamps;
- achievements and mission history;
- topic mastery and revision suggestions;
- personal Knowledge Report;
- curriculum-based final examination;
- CICAN completion certificate with honest non-accredited wording.

Score source selection, pinpoint citation, factual application, authority, conditions, exceptions, safeguards, proportionality, explanation and recognition of uncertainty. Avoid scoring only guesses, speed or repeated farming. Both sides can earn points. Outcomes can be supported, partly supported, unsupported or inconclusive. A simulated outcome is educational feedback, not a real legal ruling or individual legal advice.

## 12. Travel Companion mode

A separate practical learning area for passengers:
- preparation and airport journey checklists;
- clearly dated baggage and airline-condition information;
- links to official airport, airline and government sources;
- airport-specific distinctions;
- accessible explanations and emergency signposting.

It must not pretend to be live operational information or personalised legal advice. Clearly show source and last-checked date for time-sensitive content.

## 13. Scenario Studio and content operations

Create an internal authoring workflow to add missions without rewriting the engine. Support:
- unique scenario ID;
- airport and location;
- character and dialogue records;
- branches and choices;
- scoring rubric and alternative acceptable answers;
- legal source IDs and exact provision references;
- verification status/date/reviewer;
- dependencies, tags and prerequisites;
- version history;
- draft, review, approved, paused and retired publication states.

Automated schema validation must reject missing required fields, broken source IDs, invalid branches and unverified definitive legal claims.

## 14. Technical architecture

Godot project:
- world scenes and modular airport assets;
- player controller and camera;
- touch and keyboard controls;
- interaction system;
- character model, rig and animation controller;
- dialogue and branching scenario engine;
- evidence/source panel;
- progression and save system;
- accessibility and settings;
- data-driven scenario and source content.

Website:
- maintain GitHub Pages as project landing page and companion;
- keep the correct PNG reference in the homepage;
- link clearly to the playable game only after a real build exists;
- preserve browser access to lessons and sources;
- optimise images, loading and mobile layout.

Use structured, versioned data for scenarios and legal sources. Keep personal data minimal. Start with local saves; document storage limitations and export/import or backup options if later justified. Do not add accounts or backend services without a clear need and privacy review.

## 15. Testing and quality assurance

For each milestone, test what actually exists:
- Godot project opens/imports and runs in the editor;
- movement, camera and interaction;
- keyboard and touch control;
- character model, likeness and expression transitions;
- dialogue branches and scenario completion;
- evidence/source links and category labels;
- save and resume behaviour;
- accessibility and reduced motion;
- performance on target mobile hardware;
- browser compatibility and web export, if pursued;
- Android export, if pursued;
- repository integrity and deployment.

Distinguish static code inspection, automated checks, editor tests, browser tests and physical-device tests. Never claim one as another. Record defects and retest after fixes.

## 16. Safety, legal integrity and trust

- Independent educational project; no false airport, airline, regulator, law firm or government endorsement.
- No invented legal powers, citations, quotations, exceptions or restrictions.
- No security-bypass, evasion or exploitable operational detail.
- No false claim of exact airport reconstruction without evidence.
- No real-person sensitive incident data.
- No manipulative pressure or countdowns for real-world decisions.
- Emergency situations defer to emergency services and authorised personnel.
- Clearly label prototype/unverified learning content.
- No claim of university accreditation, professional licence or qualification without formal evidence.
- Respect copyright, asset licences and image permissions.

## 17. Autopilot development roadmap

Work in small verified stages. Inspect the latest repository and Godot project before each stage. Do not ask the user to repeat established preferences. Ask only when a genuine permission, legal decision, missing source or irreversible choice requires it.

### Stage 0 — Baseline and reconciliation
- Audit repository, all strategy documents, current website, Godot project and assets.
- Treat this V4 document as controlling.
- Record actual project status and blockers.
- Verify current homepage PNG reference and live deployment.

### Stage 1 — Character asset foundation
- Inspect PNG and create character design sheet.
- Plan/produce consistent 3D model, rig and materials.
- Create first expression states and poses.
- Enlarge/optimise homepage mascot presentation.
- Acceptance: recognisable likeness and outfit, consistent asset naming, image loads on live page, no layout breakage. 3D model is not called finished until it exists and is inspected.

### Stage 2 — Godot technical foundation
- Open/import project in Godot 4.x.
- Test temporary scene, controller, camera and interaction.
- Fix errors and record editor version.
- Acceptance: verified runnable editor scene and documented controls.

### Stage 3 — Character in 3D
- Integrate model, rig, idle/walk and initial expression/gesture states.
- Test camera framing, collision, scale and mobile performance direction.
- Acceptance: CICAN visibly works in the scene and expressions change correctly.

### Stage 4 — Evidence-grounded T1 check-in environment
- Complete source register and reference plan.
- Build only supported public geometry and landmarks.
- Label estimates and unresolved details.
- Acceptance: bounded public environment has traceable provenance and safe boundaries.

### Stage 5 — First complete learning journey
- Implement one branching scenario with Catch, Defend and independent review.
- Connect evidence panel to structured source records.
- Add clear outcomes, lesson and retry.
- Acceptance: player can explore, interact, make a choice, inspect evidence, understand feedback and finish.

### Stage 6 — Save, progress and accessibility
- Save/resume, passport, transparent scoring, keyboard/touch controls, captions and reduced motion.
- Acceptance: persistence and accessibility checks pass in declared test scope.

### Stage 7 — First release quality gate
- Functional, content, visual, legal, privacy and performance audit.
- Resolve critical defects.
- Decide tested distribution route.
- Acceptance: all first vertical-slice criteria pass; no unsupported legal conclusion is scored as definitive.

### Stage 8 — Expand the T1 world and curriculum
- Add more public areas and verified missions in coherent batches.
- Grow Evidence Vault and legal source register.
- Add learning history and revision.

### Stage 9 — T2 and further Dublin content
- Research separately and expand only after T1 quality gate.

### Stage 10 — Shannon Airport
- Independently research environment and applicable rules; do not copy Dublin assumptions.

### Stage 11 — Advanced systems
- Scenario Studio, legal change monitoring, richer character dialogue, optional audio, Travel Companion, multilingual support, PWA/offline companion and advanced assessment.

### Stage 12 — Long-term releases
- Validate Android and web export routes.
- Consider native distribution only after tested stability, accessibility, legal content quality and maintenance plan.

## 18. Autopilot operating rules

When the user says **CONTINUE**:
1. Inspect latest GitHub main branch, recent commits, actions and relevant files.
2. Inspect the current milestone and its acceptance criteria.
3. Choose the next smallest useful implementation task.
4. Implement real changes; do not merely describe intended work.
5. Run available checks and report exact results.
6. Commit with a clear message.
7. Verify repository state and deployment status.
8. Update this strategy or progress log only when the facts change.
9. Report percentage and remaining work honestly.

Do not repeat already completed work. Do not overwrite newer repository changes. Use current file SHAs for edits. Never claim an upload, build, editor test, browser test, deployment or visual result without verifying it.

## 19. Completion percentage and ETA reporting

Every CONTINUE report must include:
- **Overall completion:** estimated percentage.
- **Current milestone:** percentage of that milestone completed.
- **Completed in this turn:** exact commits/files/features.
- **Tests:** performed and result, with test type.
- **Deployment:** queued, in progress, successful or failed; do not call queued changes live.
- **Remaining work:** next milestone and blockers.
- **Estimated time remaining:** provide an effort estimate in focused work sessions or hours only when the scope is understood. Calendar completion is uncertain because Godot editor/device validation, legal-source verification, asset production and user feedback may require external steps. Never invent a guaranteed finish date.

### Percentage methodology
Use weighted milestone gates, not intuition:
- Stage 0 baseline and reconciliation: 5%
- Stage 1 character asset foundation: 10%
- Stage 2 Godot foundation: 10%
- Stage 3 3D character: 10%
- Stage 4 T1 environment: 15%
- Stage 5 complete learning journey: 15%
- Stage 6 saves/accessibility: 8%
- Stage 7 first-release QA: 7%
- Stage 8 expanded T1/curriculum: 7%
- Stage 9 T2: 3%
- Stage 10 Shannon: 3%
- Stage 11 advanced systems: 5%
- Stage 12 release maturity: 2%

A stage earns credit only for completed, evidenced deliverables. Partial work receives partial credit; authored files alone do not prove runtime functionality. The percentage represents the full long-term vision, so it will rise gradually as the larger scope is delivered.

## 20. First playable release acceptance checklist

The first release is not complete until:
- CICAN's likeness and outfit are recognisable and consistent.
- The 3D model and initial expressions work in the tested Godot scene.
- The bounded public T1 check-in environment is evidence-grounded and safe.
- Player movement, camera and interaction work.
- At least one complete branching scenario supports Catch and Defend perspectives.
- Evidence panel displays correct source categories and verified sources.
- Feedback explains the reasoning and uncertainty.
- Progress can be saved and resumed in the tested environment.
- Accessibility and performance checks are documented.
- No critical defect remains in the tested scope.
- Release route is actually built and tested.

## 21. Current known baseline at V4 creation

- GitHub repository: https://github.com/CicanGeorgeAlin/cican-airport-law
- GitHub Pages companion: https://cicangeorgealin.github.io/cican-airport-law/
- Both `assets/cican-mascot.jpg` and `assets/cican-mascot.png` exist. Current homepage source references the PNG.
- Current website portrait CSS was enlarged to 160px desktop and 128px in one mobile breakpoint; a later narrow breakpoint may override this and must be audited.
- Current homepage remains a browser prototype, not a deployed Godot 3D game.
- Godot folder contains project configuration, a main scene, player controller and interactable script.
- Godot README states editor import/run, actual airport reconstruction, production character model, scenario integration and exports are not yet tested/completed.
- Starter JSON scenarios are general learning principles and explicitly not verified legal conclusions.
- Current known latest source update for homepage PNG integration: `306ffc5de809783485485c468464c5c8871bc479`. Recheck main before relying on this SHA.

**Final operating principle:** Build the smallest complete, enjoyable and evidence-grounded experience first. Make every stage real, tested and traceable. Expand only after it works.
