# CICAN AIRPORT LAW — AUTOPILOT DELIVERY TRACKER

**Baseline date:** 21 December 2026  
**Controlling architecture:** GLOBAL_AIRPORT_ACADEMY_MASTER_STRATEGY_V6.md  
**Repository:** https://github.com/CicanGeorgeAlin/cican-airport-law  
**Live website:** https://cicangeorgealin.github.io/cican-airport-law/

## How completion is measured

Overall completion is weighted by deliverables, not time spent or documents written. A strategy, source lead or catalogue entry does not count as a functioning legal lesson. Legal verification is counted only after primary-source checking and review. Worldwide completion cannot be claimed without a defined airport and legal-source universe.

## Weighted roadmap

| Stage | Weight | Acceptance target | Status |
|---|---:|---|---|
| 0. Repository audit and global architecture | 4% | Existing app/assets audited; V6 adopted; data model and baseline documented | Complete |
| 1. Brand, logo and visual system | 6% | Approved master logo, favicon/app icon, design tokens and responsive visual checks | Not started |
| 2. Global airport catalogue and jurisdiction resolver | 7% | Structured airport/country/regional data, journey context and truthful coverage states | In progress — initial selector connected |
| 3. Conversational chat application | 10% | Accessible mobile-first chat, deterministic conversation engine and airport selection | In progress — five-question guided lesson, feedback, hints and restart implemented |
| 4. Legal source registry and provenance | 10% | Source records, exact provisions, scope, lifecycle, review and dependency tracking | In progress |
| 5. Republic of Ireland shared legal foundation | 10% | Reviewed national and applicable EU source packs across defined topics | Not started |
| 6. Dublin Airport learning profile | 10% | Airport-specific sources, lessons, scenarios and acceptance review | Not started |
| 7. Shannon Airport learning profile | 8% | Independently verified airport-specific sources, lessons and scenarios | Not started |
| 8. Global curriculum and training modes | 8% | Defined learning outcomes, lessons, modes and cross-airport scenarios | Not started |
| 9. Progress, assessment and certificate | 7% | Tested assessment blueprint, pass/retake rules and verifiable certificate workflow | Not started |
| 10. Secure AI and source-grounded retrieval | 5% | Server-side secrets, source-constrained retrieval, safety and abuse tests | Not started |
| 11. Legal, accessibility, privacy and security audit | 8% | Independent review gates, defects resolved and test evidence recorded | Not started |
| 12. Expansion and update operations | 7% | Repeatable country/airport onboarding, change monitoring and review cadence | Not started |
| **Total** | **100%** | | |

## Verified baseline work

- V6 global strategy committed.
- README updated to describe the global academy direction.
- Existing homepage, mascot assets, scenario JSON and legacy project files inspected.
- Initial airport catalogue created with separate Dublin and Shannon records. Both are correctly marked as researching, not verified.
- Initial legal-source metadata contract created.
- No current legal lesson is promoted to verified by this baseline work.
- Homepage now includes an airport selector populated from the structured catalogue, departure/arrival/transit/learning context, visible research-stage coverage status and a first deterministic two-step CICAN dialogue.
- Added a Python catalogue integrity validator and a homepage smoke-test script; updated the GitHub Actions workflow to run both when relevant files change. A successful Actions run has not yet been returned by the connected GitHub integration, so CI remains unconfirmed.
- Expanded the initial dialogue into five sequential source-reasoning questions covering source classification, geographic scope, currency, multi-jurisdiction journeys and defensible evidence records. Added hints, answer explanations, restart and a session-only practice score. No airport-specific legal conclusion is taught as verified.

## Current measured progress

**Overall: 11% (provisional).**

This recognises the completed strategy and baseline architecture plus the airport selector, journey-context controls and a five-question deterministic practice lesson, now driven by a separately versioned curriculum data file with answer explanations, hints, restart and session-only score. The first data-driven curriculum slice earns a further 1% because content is now separated from interface code and structurally validated in CI. It does not award credit for a full conversational tutor, complete legal research, verified airport profiles or certificate system.

## Deployment and quality checks

Record for every continuation:
- latest commit SHA;
- exact files changed;
- automated/manual tests and outcomes;
- GitHub Actions build/deployment status;
- live-site check status;
- known defects and blockers;
- revised overall percentage and stage status.

## Time estimate policy

The first public-quality Ireland release (Dublin plus Shannon, with a defined and reviewed legal curriculum) is provisionally estimated at **8–16 weeks of focused iterative development**, assuming primary-source access and timely qualified legal review. This is a planning range, not a promise. A broad international academy covering airports worldwide is an ongoing multi-year expansion; it has no honest fixed completion date until the airport and source universe is defined.

## Latest continuation — versioned curriculum

- Moved the five source-reasoning questions into `data/curriculum-foundations.v1.json`, each with a stable ID, version, learning objective, evidence class, jurisdiction applicability and explicit non-legal-conclusion status.
- Homepage now loads the lesson data at runtime and displays a clear retry-oriented failure state if the data file cannot be loaded; it does not silently invent fallback legal content.
- Added `scripts/validate_curriculum.py` to check required metadata, unique IDs, answer structure and exactly one correct answer per question.
- CI workflow now runs curriculum validation alongside catalogue validation and homepage smoke checks when curriculum files change.
- First CI attempt correctly caught a stale homepage-only assertion after the takeaway moved into curriculum data; the smoke test was corrected to inspect the curriculum file. The corrected CI run is queued as of this tracker update.
- Structural checks are recorded separately from browser testing, legal review and deployment confirmation.

## Next implementation task

Confirm a successful Actions run and live deployment; then add browser-level mobile/accessibility checks and begin the source registry review for the Irish legal foundation.


## Chat-first experience replacement — current stage

- Replaced the public `index.html` homepage in the existing repository with a new chat-first academy interface. The chat is now the primary product surface; the previous game-style navigation and old homepage layout are no longer the public landing experience.
- Added journey context controls (airport and departure/arrival/transit/learning context), connected to the existing airport catalogue.
- Added conversational welcome, typed-message composer, quick-start prompts, Legal Detective entry, and an interactive one-question-at-a-time practice lesson using the versioned curriculum.
- The current conversation logic is a deterministic learning preview, not a live generative AI assistant. It must not be described as a fully adaptive AI chat until a secure server-side model and source-constrained retrieval are implemented.
- Preserved the previous homepage as `legacy-prototype.html` for reference.
- Replaced the homepage smoke test with checks for the new chat-first interface and absence of old public navigation.
- Pending: confirm CI, inspect the live deployed page on mobile and desktop, then implement the secure conversational backend and source-grounded answer pipeline.


## Final visual and reliability double-check — 22 December 2026

- Confirmed the GitHub Pages deployment workflow for the chat-first homepage commit completed successfully.
- Confirmed the corrected catalogue/curriculum/homepage validation workflow completed successfully.
- Rechecked the current homepage and curriculum structure. The curriculum contains five sequential source-reasoning questions and explicitly avoids verified airport-specific legal conclusions.
- Applied a small polish pass: replaced placeholder suitcase avatars with the repository's existing CICAN mascot image in the welcome area and conversation, retaining a text fallback if the image fails.
- Made optional airport/journey preference storage resilient where browser storage is unavailable; the learning interface can still run without saved preferences.
- Automated validation is not a substitute for a real browser/device usability test. Manual mobile and desktop interaction checks remain outstanding.
- The current chat remains a deterministic learning preview, not a connected AI legal assistant. Secure model integration, source-grounded retrieval, legal verification and airport profile work remain future stages.


## Ireland legal source register — initial research seed — 22 December 2026

- Added `data/legal-source-register.ie.v1.json` with six structured official-source records: Aviation Regulation Act 2001; EU Regulations 261/2004 and 1107/2006; Dublin/Cork Airport Bye-Laws 2014; Shannon Airport Bye-Laws 2015; and the Irish Aviation Authority's official institutional description.
- Each record separates legal character, jurisdiction/airport scope, source URL, pinpoint provisions, status and unresolved review notes. The register deliberately labels every entry `source_collected`, not legally verified or lesson-ready.
- The two airport bye-law texts were distinguished: S.I. No. 618/2014 states it applies to Cork and Dublin; S.I. No. 69/2015 states it applies to Shannon. This is a key protection against transferring one airport's local rules to another.
- The IAA page is classified as official regulator information, not legislation. Its descriptions must not be used as proof of a specific statutory power without checking the enabling provisions.
- JSON syntax was parsed successfully and six records were confirmed. No new legal lesson was published from these leads.
- Remaining work: current consolidated text and amendment checks, provision-level mapping, enforcement-body verification, and qualified legal review. Automated data validation, legal review and browser testing remain separate gates.
- Progress estimate adjusted from 11% to **12% provisional** to recognise the first structured, primary-source-led registry slice. No completion credit is claimed for a verified Irish legal foundation or completed airport profile.


## Ireland source register expansion and CI safeguards — 22 December 2026

- Expanded the Ireland register from six to ten source records.
- Added Regulation (EC) No 300/2008 (civil aviation security) and Commission Implementing Regulation (EU) 2015/1998. EUR-Lex currently identifies consolidated versions dated 02/08/2026 and 01/10/2026 respectively at the time checked. Both remain `source_collected`; the implementing regulation's annexes require controlled review and security-sensitive details will not be exposed in passenger lessons.
- Added Irish Immigration Service Delivery's border-entry guidance for non-EU, non-EEA, non-Swiss and non-UK nationals. It is classified as official operational guidance, not legislation, and its limited nationality/journey scope is recorded.
- Added Data Protection Commission GDPR-rights guidance as regulator guidance, not legislative text. Airport data-processing scenarios still require activity-specific controller, legal-basis and statutory review.
- Added `scripts/validate_legal_registry.py` to check required metadata, unique IDs, HTTPS source URLs, allowed review states and a safeguard preventing a research-seed register from silently promoting entries to reviewed/published.
- Updated the GitHub Actions validation workflow to run the new legal registry validator whenever the registry or validator changes.
- The registry now contains ten records. Source inclusion remains distinct from current legal verification, qualified review and lesson publication.
- Progress remains **12% provisional**: this continuation improves source breadth and quality controls, but does not yet satisfy the weighted acceptance criteria for a reviewed Irish legal foundation or verified airport profile.


## CI workflow correction — 22 December 2026

- The first workflow revision failed before a job was created because the new YAML step contained literal escaped newline characters. The failed run was inspected; no test result was claimed from it.
- Corrected the workflow step to use normal YAML line breaks and committed the correction.
- The connected GitHub integration has not yet returned a workflow run for the corrected workflow commit. CI therefore remains **unconfirmed**, not passed.
- The legal register itself was re-fetched from the default branch and parsed as JSON; ten records were confirmed, all still in `source_collected` state.


## Irish statutory framework expansion — 22 December 2026

- Expanded the Ireland source register from ten to fourteen records with four primary-law entries: State Airports Act 2004 (section 15), Immigration Act 2004 (section 3), Customs Act 2015 (section 6), and Air Navigation and Transport Act 2022.
- The revised State Airports Act section 15 identifies separate bye-law-making companies for Dublin and Shannon, and permits different provisions for different airports. It also distinguishes bye-law provisions stated to be penal. This provides a statutory framework for keeping local airport rules separate.
- Added Immigration Act section 3 only as a statutory source lead for appointment/functions of immigration officers; it is not represented as a complete account of admission decisions or immigration powers.
- Added Customs Act section 6 as a source lead for customs-airport designation. Airport-specific current designations and the EU Union Customs Code still require review.
- Added the Air Navigation and Transport Act 2022 as a governance source lead. Its own commencement provision allows different commencement dates, so no unverified assumptions are made about the commencement of every function.
- Corrected the validation workflow's malformed step and restored the homepage smoke-test step. The legal registry validator now runs on both push and pull-request changes to the register/validator.
- The new source register records remain `source_collected`; no new legal teaching conclusion is approved. A statutory text lead, revised text or institutional description is not itself a qualified legal review.
- Registry record count: **14**. Overall project estimate remains **12% provisional**; no credit is claimed for a completed Irish legal foundation, Dublin profile or Shannon profile.


## Ireland airport authority map and operational sources — 22 December 2026

- Expanded the Ireland source register from 14 to **19 records**, adding official institutional/operational records for the IAA, AirNav Ireland, daa/Dublin Airport management, Revenue customs-appointed airports and the Garda Dublin Airport station directory.
- Added `research/IRELAND_AIRPORT_AUTHORITY_MAP.md` to distinguish regulator, air navigation service provider, airport company/operator, customs authority, immigration authorities and police.
- Current official sources inspected show the IAA describes itself as Ireland's civil aviation regulator, while AirNav Ireland describes itself as providing air traffic management and related services. The organisations must not be conflated.
- daa's official profile says its principal activities include operating and managing Dublin and Cork airports. Shannon's separate airport-company framework remains grounded in the State Airports Act 2004 and State Airports (Shannon Group) Act 2014; current corporate/operator identity still needs a fresh primary-source check.
- Revenue's page published 3 June 2026 lists Dublin, Cork and Shannon as Type I customs airports. This is airport appointment information, not a passenger allowance or a prediction of inspection.
- Garda's official station directory confirms a Garda station at Dublin Airport. This is not a full statement of police powers; airport authorised officers and private security remain distinct roles.
- The corrected validation workflow completed successfully on commit `758bb2ba29c9149dbb777df581344f8fdbb11ab5`. All four steps passed: catalogue validator, curriculum validator, legal registry validator and homepage smoke test.
- The later legal-register commit and latest tracker/map commits still require their own validation run and Pages deployment confirmation. A newer Pages deployment was observed in progress; do not infer completion from an earlier run.
- All 19 Ireland register records remain `source_collected`. No legal lesson is approved and Dublin/Shannon profiles remain researching.
- Overall project estimate remains **12% provisional**. The authority map is a research artefact, not completion of the statutory legal foundation or qualified legal review.


## Mobile screenshot defect — airport catalogue loading fallback — 22 December 2026

- Reviewed the user-provided mobile screenshot: the airport selector remained on “Loading airport catalogue…” while the rest of the chat interface rendered.
- Rechecked the current default-branch catalogue. It contains two airport records: Dublin Airport (IE-DUB) and Shannon Airport (IE-SNN), both correctly marked `researching`.
- Updated the homepage catalogue loader to resolve the JSON path against the page base URL, impose an eight-second timeout, validate the returned airport array, and populate a clearly labelled built-in starter list if the network request fails or stalls.
- The fallback preserves the truthful status: Dublin and Shannon are still researching, and no airport-specific rules are promoted as verified. It does not replace the live catalogue when that catalogue loads successfully.
- Commit: `48a52a002e276bb1975d103a33e248fad961a251`.
- The preceding Pages deployment for commit `e61263e8903a534774898b603b55a7c1535e5c01` completed successfully. The new fix still requires its own Actions validation, Pages deployment and a fresh mobile check. No claim is made that the screenshot defect is fixed on the live site until those checks complete.
- Overall project completion remains **12% provisional**. This is a reliability correction, not completion of the legal foundation or an airport profile.
