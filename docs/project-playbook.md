# Using GitHub Projects for data delivery

## Walk one request through the board

| When | Accountable role | What to do in GitHub | Evidence for the next person |
| --- | --- | --- | --- |
| A request arrives | Analyst | Open an intake issue. Ask what decision changes, who makes it and by when. Add it to Backlog. | Current process, requester and a sample of the manual work |
| Sponsor accepts discovery | Sponsor and analyst | Link an objective to the request and three epics to the objective. | Baseline, target, time window, guardrail and named decision owner |
| Discovery | Analyst and source owners | Write scope, exclusions and questions separately from solution assumptions. | Reviewed interview notes and boundary examples |
| Design | Analyst and engineer | Agree on grain, natural keys, unit/time zone, late-data policy, lineage and functional and non-functional requirements. | Solution decision, source contract and acceptance cases |
| Ready for delivery | Delivery lead | Choose a story with a testable outcome and clear owner. Identify upstream dependencies. Set Status to Ready. | Reviewed design and a specific acceptance test |
| Build | Engineer and analyst | Set In progress. Link changes to the task and keep data tests next to the transformation. | Pull request, reproducible sample and expected output |
| Review and release | Peer, UAT owner and release owner | Move to In review. Record actual vs expected, business acceptance and the rollback trigger. Close the issue when its own agreed evidence is sufficient. | Review link, approval, release identifier and rollback point |
| Support and benefits | Support owner and sponsor | Open an incident for a stale or incorrect output. Link prevention work. Measure the objective after the pilot. Triage enhancement requests separately. | Runbook, incident timeline, observed benefit and decision |

## Running the board

- **Backlog** is the status board. Use **Ready** when someone can pick up the item without clarifying its grain, scope or acceptance. **In progress** identifies active work. **In review** identifies work waiting for a reviewer. Use **Done** after attaching evidence.
- **Team items** is the table for changing Status, Start date and Target date. Assign real teammates when a project starts. The demonstration uses accountable roles in the issue bodies.
- **Roadmap** reads Start date and Target date from each item. The three dated epics span discovery (23 Nov–2 Dec 2026), build (30 Nov–11 Dec) and release/support (10–24 Dec). Overlap allows design review and handover. These are illustrative dates.
- Link a pull request with `Closes #N` when merging it actually completes the issue. Use `Refs #N` when release or business validation is still pending.
- For another child, open the parent issue and use **Add sub-issue** to create or attach an existing issue. For dependencies across branches, add a blocking relationship or name the prerequisite issue explicitly.
- During a stand-up, ask the owner of each In review item what evidence the reviewer still needs. During a service review, compare stale runs, reconciliation differences and handover gaps with the objective.
