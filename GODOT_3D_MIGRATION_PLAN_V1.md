# CICAN AIRPORT LAW — GODOT 3D MIGRATION PLAN V1

**Status:** Approved direction; implementation in progress  
**Engine target:** Godot 4.x  
**Game format:** Real-time 3D, third-person, walkable airport-law learning game  
**First environment:** Dublin Airport Terminal 1, public check-in hall only

## 1. Product decision

The 2.5D browser prototype is retained as a legacy design and scenario reference. It is not the final visual direction. The game is moving to a genuine real-time 3D environment with a third-person player, a controllable camera, physical spaces, interactable objects and scenario-driven learning.

The airport must be recognisably and evidentially based on the real Dublin Airport. It must not be a fictional terminal dressed to look plausible.

## 2. First vertical slice

Build one bounded public passenger environment: the Terminal 1 check-in hall. The initial scene may use clearly labelled temporary geometry to prove the Godot project structure and movement. Temporary geometry is not evidence of the actual airport layout and must not be presented as an accurate reconstruction.

The accuracy pass must establish, from documented sources:
- public entrance and passenger-facing door positions;
- check-in hall boundaries and major architectural volumes;
- public check-in desk zones and their relative positions;
- public passenger circulation areas and visible landmarks;
- passenger-facing signs and facilities, with time-sensitive desk assignments kept as data rather than permanent geometry.

Only add a feature to the verified reconstruction when its source, date and confidence are recorded. Do not invent exact dimensions. If a measurement is estimated from imagery, label it estimated and record the method.

## 3. Evidence and provenance model

Every significant reconstructed feature must have a record with:
- stable feature ID;
- feature type and description;
- terminal and public level/zone;
- source title, publisher and URL;
- source date or capture date, where known;
- date checked;
- evidence type (official map, plan, photograph, field observation, other);
- confidence (high, medium, low);
- measurement method and units, where applicable;
- status: verified, estimated, unresolved or superseded;
- notes explaining uncertainty or conflicts.

Official airport maps can establish public destinations and relative relationships. Photographs can establish visible architectural and furnishing details but do not, by themselves, prove hidden geometry or exact dimensions. Do not treat a reference image as permission to redistribute it.

## 4. Public-area safety boundary

The reconstruction is limited to public passenger-facing areas. Do not model security vulnerabilities, screening procedures in exploitable detail, access-control mechanisms, restricted operational layouts, staff-only routes, or other sensitive airport infrastructure. Represent restricted areas only as simple, safe boundaries where needed for the learning experience.

## 5. Technical architecture

- Godot 4.x project with a clean separation between world scenes, player control, interaction, UI, scenario content and legal-source data.
- Third-person CharacterBody3D controller and camera.
- Interactions exposed through a small, reusable interface.
- Airport geometry authored as reusable scenes and modular components.
- Scenario DUB-PROT-001 retained as fictional, unverified training content until authoritative legal research and review are complete.
- Keyboard/mouse development controls first; touch controls and accessibility pass follow.
- Desktop/editor validation first, then Android export validation.
- Web export is a feasibility target, not a promise: test the chosen Godot 4 release, renderer, browser compatibility, asset loading and hosting constraints before making it the production delivery route. Android is the other major target.

## 6. Asset and character policy

CICAN's supplied portrait is the character likeness reference and the burgundy Lambretta outfit is the approved outfit reference. The character must not be replaced by an unrelated generic outfit. Character modelling, rigging, animation and likeness validation are separate production tasks; a placeholder controller is not a finished character.

Create original 3D geometry where possible. Maintain an asset register with origin, author, licence/permission, attribution requirements and intended use. Airport photographs and maps used as references are not automatically licensed for inclusion in the game.

## 7. Milestones

1. **M0 — Godot foundation:** project configuration, playable test scene, third-person movement, camera and interaction foundation.
2. **M1 — Evidence-grounded T1 hall:** source register, reference plan, verified public geometry and clear confidence labels.
3. **M2 — CICAN character:** likeness-based model, burgundy outfit, rig and core animations.
4. **M3 — First learning journey:** port DUB-PROT-001 into the 3D world, with role selection, evidence panel, feedback and saved progress.
5. **M4 — Usability and performance:** touch controls, accessibility, responsive UI, device performance and persistence tests.
6. **M5 — Deployment decision:** validate Android export and separately validate web export before choosing production delivery.

## 8. Verification honesty

A file committed to GitHub is authored, not automatically compiled or tested. Do not claim that a Godot scene runs, an export succeeds, a browser works or a device performs correctly without running the corresponding test in Godot and recording the result. Until a Godot runtime is available, report repository-level checks only.

## 9. Current baseline

The existing `index.html` 2.5D prototype and its scenario are retained. The live GitHub Pages site may continue to show that legacy prototype until a Godot export is successfully built and deployed. Do not describe the live site as a 3D game before that deployment is verified.
