# Absence, Time Tracking, Benefits, Human Resources and Staffing web services: v46.2 to v47.1 impact assessment

What changes for an integration that moves from version 46.2 to version 47.1 of five Workday web services, and what to do about it.

The figures come from two files I produced on my own computer on 30 December 2026:

- [other-services-v46.2-to-v47.1.md](other-services-v46.2-to-v47.1.md), the report from Workday's `soap-version-compare` example.
- [other-services-changes.md](other-services-changes.md), every changed branch, from [list_changes.py](list_changes.py), which calls the same tool's functions.

This compares request schemas. It says nothing about responses or about how a tenant behaves.

## Summary

| Service | Operations in v47.1 | Requests identical | Requests changed |
|---|---|---|---|
| Absence Management | 16 | 10 | 6 |
| Time Tracking | 10 | 10 | 0 |
| Benefits Administration | 47 | 46 | 1 |
| Human Resources | 322 | 315 | 7 |
| Staffing | 147 | 128 | 19 |
| **Total** | **542** | **509** | **33** |

No operation was added or removed. No element was retyped and none became required.

Of the 33 changed requests, 22 only gained elements and 11 lost at least one. Every one of the 29 added branches is optional once its parent is sent.

So, within what the tool compares, a request that is valid on v46.2 becomes invalid on v47.1 only if it sends a removed element. There are four:

- Delegated Authentication Configuration Reference, Delegated Authentication Integration System Reference and Exempt from Delegated Authentication, in 10 operations.
- Don t Require Legal Authority and Remark, as the tool prints the name, in Put Nature of Action.

## The requests I send

None. Nothing I have built calls these five services, so this run has no sent file and no request of mine to check.

This assessment therefore covers two other things: what the owner of an integration on these services would need to check, and which of my regression scripts sit in an area whose request changed.

## What the comparison covers

- **Paths, types and required flags.** The tool compares element and attribute names by path, the name of each element's type, and whether it is required. It does not compare anything else in the schema, such as the values a type allows or how many times an element may repeat.
- **Seven levels.** Paths are followed seven levels below the request element. Five Staffing import operations nest one level deeper and gained 3 paths where the others gained 4, which is consistent with the limit cutting off the deepest path.
- **One branch per request in the report.** The report names the first added and the first removed branch of each changed request. The full list names every branch, and this assessment uses the full list.

## What changed

### 1. Delegated authentication removed from Workday account data

Ten operations. Three elements are removed from the data that creates or updates a Workday account, in every place that data appears in these requests:

- Delegated Authentication Configuration Reference
- Delegated Authentication Integration System Reference
- Exempt from Delegated Authentication

| Service | Operation | Where the account data sits | Paths removed |
|---|---|---|---|
| Human Resources | Add Workday Account | Workday Account for Worker Data | 9 |
| Human Resources | Update Workday Account | Workday Account for Worker Data | 9 |
| Human Resources | Put Service Center Representative Workday Account | Workday Account Data | 9 |
| Human Resources | Add Academic Appointment | The account sub-process for an academic affiliate | 9 |
| Staffing | Contract Contingent Worker | Create Workday Account Sub Process | 9 |
| Staffing | Import Contract Contingent Worker | Create Workday Account Sub Process | 9 |
| Staffing | Hire Employee | Create Workday Account Sub Process, and the academic appointment sub-process | 16 |
| Staffing | Import Hire Employee | The same two places | 12 |
| Staffing | Add Additional Job | The academic appointment sub-process | 7 |
| Staffing | Import Add Additional Job | The academic appointment sub-process | 3 |

That is 12 places across the 10 operations, with the same three elements removed in each. The path counts differ with nesting depth, which is consistent with the seven-level limit.

- **Who is affected:** a caller that sends any of the three elements when it creates or updates a Workday account through one of these operations. That includes an ordinary hire that creates the worker's account in the same request. A request that still carries one is not valid against v47.1.
- **My reading:** delegated authentication is no longer set for each account through these requests. The schema shows the removal and not the reason or the replacement. Confirm it in Workday's release notes before relying on it.
- **Check:** search every hire, contract and account integration, and every EIB template for these operations, for element names that contain `Delegated_Authentication`. That matches all three.

The four Staffing operations that also gained a branch appear again in the next section.

### 2. Personnel action assignment type reference added

Nineteen operations. Each gained one branch, Personnel Action Assignment Type Reference, inside the header of the Personnel Action Request sub-process:

`... > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference`

The header itself is not listed as added, so it is already in v46.2. The new reference is optional once the header is sent.

| Service | Operations |
|---|---|
| Absence Management | Enter Time Off, Import Time Off Request Event Batch, Request Leave of Absence, Import Request Leave of Absence Events, Request Return from Leave of Absence, Import Request Return from Leave of Absence Events |
| Human Resources | Change Legal Name, Change Personal Information |
| Staffing | Hire Employee, Import Hire Employee, Change Job, Import Change Job, Terminate Employee, Import Terminate Employee, Add Additional Job, Import Add Additional Job, Bulk Import End Additional Job, Edit Service Dates, Change Personal Information |

Change Personal Information is published in both Human Resources and Staffing, and the report counts it once in each.

- **Who is affected:** no existing request. A caller that already sends the Personnel Action Request sub-process may leave the new reference out.
- **My reading:** none. The schema does not say what an assignment type is for. That is in Workday's release notes.
- **Check:** nothing to change before moving to v47.1.

### 3. Put Health Care Rate

Benefits Administration. 46 paths added, all inside one new branch: Health Care Rate Data > Health Care Rate Custom Calculated Data. The branch is optional once Health Care Rate Data is sent. Nothing was removed.

- **Who is affected:** no existing request.
- **Check:** nothing to change. If rates for a new plan year are loaded through this operation, the load is still worth validating against v47.1 before Open Enrollment setup. That is item 5 of BEN-01.

### 4. Personnel action requests, their setup data, and onboarding plans

Seven operations outside the four modules this pack covers. Every added branch is optional once its parent is sent.

| Service | Operation | Paths added | Paths removed | Added branches | Removed branch |
|---|---|---|---|---|---|
| Staffing | Cancel Personnel Action Request Event | 6 | 0 | Cancel Personnel Action Request Data > Personnel Action Request Data Header | |
| Staffing | Correct Personnel Action Request Event | 6 | 0 | Correct Personnel Action Request Data > Personnel Action Request Data Header | |
| Staffing | Import Personnel Action Status Update | 4 | 0 | Personnel Action Status Update Item > Personnel Action Request Event Status Reference | |
| Staffing | Put Legal Authority | 4 | 0 | Legal Authority Data > Parameter Data > Class Report Field Reference | |
| Staffing | Put Remark | 4 | 0 | Remark Data > Parameter Data > Class Report Field Reference | |
| Staffing | Put Nature of Action | 6 | 1 | Nature of Action Data > Legal Authorities Optional. Nature of Action Data > Remarks Optional. Nature of Action Data > Parameter Data > Class Report Field Reference | Nature of Action Data > Don t Require Legal Authority and Remark |
| Human Resources | Put Onboarding Plan | 4 | 0 | Onboarding Plan Data > Onboarding Security Category Reference | |

Put Nature of Action is the eleventh request that lost an element. One setting is gone and two with similar names arrived, which suggests it was split in two. The schema does not say so. A caller that still sends the removed element is not valid against v47.1.

## Cross-check

- **Against Workday's own run.** Workday publishes a sample report with the tool, for the same two versions. Four of my five sections (Absence Management, Time Tracking, Human Resources and Staffing) are identical to the same sections of that sample, line for line. Benefits Administration is not in the sample, so that section has no second source. This shows my run reproduced Workday's. It is the same tool both times, so it is not an independent check of the schemas.
- **Totals.** The five sections add up to the figures in the report's first line, and the tables hold 33 rows for the 33 changed requests.
- **The full list against the report.** Both name the same 33 operations with the same path counts, and the first added and first removed branch in the report is the first in the list every time.
- **The listing script.** Before this run it was tested on the two Payroll schemas, where its output matches the Payroll report: the same two operations, the same counts and the same branches.

The AI coding assistant ran these checks.

## Regression scripts in the affected areas

The scripts run tasks in the Workday interface, not web service calls. A changed request suggests that area was worked on in this version, and nothing more. I matched scripts to operations by name. I have not confirmed in a tenant that each task and operation start the same business process.

| Changed requests | Scripts in that area |
|---|---|
| Enter Time Off, Import Time Off Request Event Batch | ABS-05, ABS-06, ABS-09, ABS-14. In setup: TT-09 |
| Request Leave of Absence, Import Request Leave of Absence Events | ABS-11, ABS-12, BEN-12. In setup: ABS-13, ABS-14, PAY-14, TT-12 |
| Request Return from Leave of Absence, Import Request Return from Leave of Absence Events | None |
| Change Job, Import Change Job | ABS-10 |
| Terminate Employee, Import Terminate Employee | BEN-06 |
| Hire Employee, Import Hire Employee | ABS-03, BEN-05 |
| Put Health Care Rate | BEN-01, item 5 |
| The other 20 changed requests | None. No script uses them |

That is 16 of the 52 scripts. Time Tracking's own service did not change, but TT-09 and TT-12 depend on time off and leave.

## Coverage gap

Two return-from-leave requests changed, and no script in the pack returns a worker from leave. ABS-11 to ABS-14 cover requesting a leave and its effects while the worker is away. Nothing checks that accruals, pay and benefits resume when the worker comes back.

## Open question

One is left: what each change is for. That is not in the schema. It is in Workday's release notes.

Two earlier questions are closed by the full list. Every removed branch is now named, and no added branch is required once its parent is sent.

## Decision log

"No action" means nothing in scope has to change. I accepted the six recommendations on 30 December 2026.

| # | Item | Recommendation | Reason | Decision |
|---|---|---|---|---|
| 1 | Time Tracking | No action | All 10 requests are identical in both versions | No action |
| 2 | Delegated authentication removed from 10 operations | No action now. Before any hire, contract or account integration moves to v47.1, search it for the three delegated authentication elements | Nothing in scope sends these operations. Apart from one setting in Put Nature of Action, these are the only removals in the five services | Accepted. Nothing in scope to search yet |
| 3 | Assignment type reference added to 19 operations | No action on integrations. In a tenant on the new version, run the 15 scripts in those areas first | The reference is optional, so no existing request is affected. The scripts are where a change in behaviour would show | Accepted. The scripts are not run yet, because I have no tenant |
| 4 | Put Health Care Rate | No action. Check a rate load against v47.1 as part of BEN-01 item 5 | One optional branch added and nothing removed. Nothing in scope loads rates by web service | Accepted |
| 5 | Personnel action requests, setup data and onboarding plans (7 operations) | No action | Outside the four modules and not sent by anything in scope | No action |
| 6 | No script covers a return from leave | Add one script once the review of the existing 52 is finished, drafted from the Leave of Absence chapter if it covers returns | Two return-from-leave requests changed and the pack would not notice a problem there | Accepted. The script is not written yet |
