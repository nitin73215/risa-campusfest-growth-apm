# CampusFest Growth Center | RISA Labs Growth APM

**Nitin Kumar · Roll No. 22134019 · IIT BHU**  
**Challenge A — Attendee Growth | Bengaluru | Two-day festival scenario**

## Submission and launch
1. Extract the complete ZIP before opening any file.
2. Open `CampusFest_Growth_Strategy_3slides.pdf` (exactly three slides).
3. Double-click `demo/index.html` in Chrome or Edge. It is a self-contained HTML demo; no installation, account, API key or network is required. If your browser blocks file URLs or file-local storage, run `python -m http.server 8000` from the extracted folder and open `http://localhost:8000/demo/` instead. Use the same browser/profile and origin to retain changes.
4. Start at Overview, edit a campaign in Campaigns, then use Growth analyst and Tasks. To restore the example, select Reset demo and confirm. No cloud deployment is included. You can host the demo folder on a static website if a link is required by the submission portal.

The application includes a reproducible, anonymized projection of the selected Challenge A source rows (`demo/seed-data.json`, IDs and timestamps only), so the demo is independent of original workbooks and internet connectivity. Original source workbooks and the assignment brief are not included. `demo/engine.js`, `demo/ui.js` and `demo/seed-data.json` are the source assets; the built `index.html` embeds all three.

## Research and evidence
The supplied Attendee Dataset is fictional history (15 Jan–20 Apr 2025; festival 12–13 Apr 2025; INR; Asia/Kolkata). Sources: Event, Targets, Campaigns, Daily Marketing, People, Registrations and Check-ins. Bengaluru is a strategic campus-first choice: partner societies, college communities, technical interests and student creators are assumed to support targeted peer distribution. No city census, verified venue, actual partner roster or external conversion benchmark is asserted. Segment estimates are testable reach assumptions, not published TAM. The plan assumes a ten-week execution window and two festival days.

## Historical audit and calculation definitions
- People: 3,625 external IDs. Registrations: 2,840 total distinct registration/person IDs, of which 40 are internal and 2,800 external. **All external attendance funnel denominators use 2,800**, correcting the earlier mixed-population 2,840 denominator.
- 3,270 admitted external check-in events yield 2,050 distinct external people; repeat scans/days are deduplicated. Show-up = 2,050 / 2,800 = 73.2143%. Identified-to-registration = 2,800 / 3,625 = 77.24%.
- Marketing spend = ₹274,000. Historical CAC = ₹274,000 / 2,050 = ₹133.66 (attributed average, not causal incremental cost). Marketing rows total 668,711 reported reach, 32,188 clicks, 24,736 landing sessions and 5,574 registration starts. Reach is summed exposure, not unique people; intermediate stage counts are events, so adjacent stage ratios are descriptive, not true linked-cohort conversion.
- Revised historical Targets row (15 March): external identified target 3,600, registration target 3,200, unique external visitors target 2,200, spend budget ₹300,000. The dashboard compares external registration count with the provided registration goal; the workbook does not explicitly identify the target's population definition.
- Campaign historical external registrations/attendees: C01 520/390, C02 680/340, C03 350/175, C04 450/385, C05 350/275, C06 250/195, C07 200/165. Source rows are joined by person_id and filtered for external people. Campaign attribution is descriptive.

## Base, stretch and audience model
Base at historical conversion needs ceil(3,000 × 2,800 / 2,050) = 4,098 registrations and ceil(4,098 × 3,625 / 2,800) = 5,306 identified people. Actual plan targets 4,117 registrations (baseline 2,800 + 1,317 modeled incremental) and 3,000 attendees (2,050 + 950). Implied future registration-to-attendance rate is 72.87%; baseline spend ₹274k + ₹126k incremental = ₹400k. Blended CAC = ₹400,000/3,000 = ₹133.33; incremental forecast CAC = ₹126,000/950 = ₹132.63. Historical CAC benchmark for 3,000 ≈ ₹400,976. Forecast total reported exposures = historical 668,711 + incremental 79,000 = 747,711 (not unique reach).

Stretch at historical conversion needs ceil(3,700 × 2,800 / 2,050) = 5,054 registrations and ceil(5,054 × 3,625 / 2,800) = 6,544 identified people; 900,000 summed exposure hypothesis and ₹494,537 historical-CAC benchmark. Base segment assumptions: partner campus students 3,100; other students/young professionals 1,500; alumni/local interest groups 706. Stretch: 3,800 / 1,850 / 894 respectively. Validate reach with partner rosters and opt-in source codes. The assumed 4,000 unique-person capacity leaves 300 seats in stretch; verify daily/peak occupancy, venue safety and staffing separately. Stretch is a scenario, not an automatic expansion approval.

## Prioritization and experimentation
ICE-lite = incremental attendees × confidence / effort (unitless subjective effort; larger = harder). Scores and resource assignments appear on slide 2. Five planned contributions sum to +950 unique external attendees, conditional on successful execution and deduplication. Prioritize P1–P3; P4 and P5 forecast CAC exceed ₹170 and are gated pilot allocations, not instructions to spend the entire amount. Reallocate unused money only after holdout evidence and budget/capacity approval. The 3,000 base is the target scenario at portfolio level, not a guarantee that the gated bets can deliver as allocated.

Universal decision rules: minimum 50 registrations, verified check-ins, CAC ≤₹134 to scale, >₹170 to stop, intermediate values change; show-up ≥72% (P2 ≥80%), start-to-registration ≥45% (P3 ≥65%); >10% capacity headroom and budget compliance. Require weekly volume and positive holdout lift before actual scale. The app computes numerical decision candidates from entered metrics; weekly volume, duplicates, attribution, holdout and venue checks are manual gates, not invented observations. The PDF defines per-bet risks, tests, and corrective actions. Historical spend and attendees are baseline-equivalent scenario inputs, not realized new-event performance. Recorded actuals begin at zero and only represent new incremental campaigns. Source workbook is read-only in the app; changing forecast/actual inputs updates current analytics and queries.

## Complete analyst workflow
1. Ask **Which historical campaign has the highest show-up rate?** The engine uses the workbook and ranks C04 first (385/450 = 85.6%).
2. Ask **What about its cost?** The remembered campaign is C04, spend ₹31,000.
3. Ask **How much did C02 spend in March?** It filters dated marketing rows (₹33,600). Or ask **How many attendees from 5,000 registrations?** (≈3,661 using historical show-up).
4. Edit P1 spend from ₹23,000 to ₹24,000 in Forecast inputs. Ask **What is the budget?** It reports ₹401,000 projected total and ₹1,000 overrun. Restore the original amount. In Recorded actuals, enter registrations first and then attendees (attendees cannot exceed registrations); set spend to test the decision thresholds.
5. Ask **Create a task to review C02 attribution**. Click Confirm and add task; switch to Tasks and assign owner/deadline. Cancel creates nothing. Ask **What are the current open tasks?**. Refresh to test local persistence.
6. Ask **What is the audience age distribution?** The engine explicitly refuses because no age distribution exists.

## Implementation, tools, project influences
Plain HTML/CSS/JavaScript, browser localStorage, Python/openpyxl for workbook projection, ReportLab for PDF, Node for analytical tests. No paid plans or live services. AI-assisted development with ChatGPT. Influences from prior projects: customer-churn RAG's data-grounding and uncertainty handling; fake-job threshold optimization's operating cutoffs; LPBF anomaly/feature analysis's diagnostic decomposition; engineering simulations' editable scenarios. The copilot is an offline deterministic natural-language query engine with entity/metric/date recognition, live aggregation, context and confirmed actions. It is **not a trained LLM** or a full natural-language-to-SQL model. It does not use canned numerical responses; all metrics are computed from data, but it has limited language coverage. There is no real-time ingestion, user login, cloud synchronization, automatic causal estimation, demographics or verified future venue information.

## Reproduction and verification
`node tests/test_engine.js` — 11 regression checks for data dedup, totals, arbitrary numerical input, IDs, comparisons, context, what-if, date filters, uncertainty, tasks and changed data. All 11 passed during finalization. `python tests/build_demo.py` embeds source into the single HTML; `python tests/build_pdf.py` (requires ReportLab and DejaVu fonts) regenerates the strategy. PDF rendered and visually checked all three pages. `python tests/test_browser.py` is the Chromium end-to-end test (requires playwright and Chromium); this environment blocked navigation with ERR_BLOCKED_BY_ADMINISTRATOR, so browser UI and persistence are not independently verified. Run the manual workflow above on your computer before submitting. The browser test uses an intercepted localhost origin for repeatable offline testing. Source-row projection retains IDs and activity dates, not names. Original workbooks are excluded from this repository.

