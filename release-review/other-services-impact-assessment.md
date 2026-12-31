# Absence, Time Tracking, Benefits, Human Resources and Staffing web services: v46.2 to v47.1 impact assessment

What changes for an integration that moves from version 46.2 to version 47.1 of five Workday web services, and what to do about it.

The figures come from [other-services-v46.2-to-v47.1.md](other-services-v46.2-to-v47.1.md), which I produced on my own computer on 30 December 2026 with Workday's `soap-version-compare` example. This compares request schemas. It says nothing about responses or about how a tenant behaves.

## Summary

| Service | Operations in v47.1 | Requests identical | Requests changed |
|---|---|---|---|
| Absence Management | 16 | 10 | 6 |
| Time Tracking | 10 | 10 | 0 |
| Benefits Administration | 47 | 46 | 1 |
| Human Resources | 322 | 315 | 7 |
| Staffing | 147 | 128 | 19 |
| **Total** | **542** | **509** | **33** |

No operation was added or removed, and the report lists no newly required element.

Of the 33 changed requests, 22 only gained elements and 11 lost at least one. The 11 matter most: a request that still sends a removed element is not valid against v47.1.

## The requests I send

None. Nothing I have built calls these five services, so this run has no sent file and no request of mine to check.

This assessment therefore covers two other things: what the owner of an integration on these services would need to check, and which of my regression scripts sit in an area whose request changed.

## What the report does not show

Three limits shape everything below. All three are described in the tool's README.

- **One branch per operation.** For each changed request the report names the first added branch and the first removed branch, and counts the rest. Any other branch is counted but not named.
- **"Newly required" is narrow.** It lists an added element only when that element is required all the way down from the request element. An added element that is required only once its optional parent is sent is not listed. So the report's zero does not settle whether a caller who already sends the parent must now send the new element.
- **Seven levels.** Paths are followed seven levels below the request element. Five Staffing import operations nest one level deeper and gained 3 paths where the others gained 4, which is consistent with the limit cutting off the deepest path.

The first two are open questions, listed [below](#open-questions) with the command that answers them.

## What changed

### 1. Delegated authentication removed from Workday account data

Ten operations. In each, the first removed branch is Delegated Authentication Configuration Reference, inside the data that creates or updates a Workday account.

| Service | Operation | Paths removed | Paths added |
|---|---|---|---|
| Human Resources | Add Workday Account | 9 | 0 |
| Human Resources | Update Workday Account | 9 | 0 |
| Human Resources | Put Service Center Representative Workday Account | 9 | 0 |
| Human Resources | Add Academic Appointment | 9 | 0 |
| Staffing | Contract Contingent Worker | 9 | 0 |
| Staffing | Import Contract Contingent Worker | 9 | 0 |
| Staffing | Hire Employee | 16 | 4 |
| Staffing | Import Hire Employee | 12 | 3 |
| Staffing | Add Additional Job | 7 | 4 |
| Staffing | Import Add Additional Job | 3 | 3 |

- **Who is affected:** a caller that sends delegated authentication elements when it creates or updates a Workday account through one of these operations. A request that still carries one is not valid against v47.1.
- **What the report leaves open:** it names one removed branch per operation, and the counts run from 3 to 16. In the two hire operations and the two additional job operations, the branch it names is inside the academic appointment sub-process. So I cannot say from the report what else was removed, or where. Workday's README for the tool shows a second removed element in Update Workday Account: Exempt from Delegated Authentication.
- **My reading:** delegated authentication is no longer set for each account through these requests. The schema shows the removal and not the reason or the replacement. Confirm it in Workday's release notes before relying on it.
- **Check:** search every hire, contract and account integration, and every EIB template for these operations, for element names that contain `Delegated_Authentication`.

The four Staffing operations that also gained paths appear again in the next section.

### 2. Personnel action assignment type reference added

Nineteen operations. In each, the first added branch is Personnel Action Assignment Type Reference, inside the header of the Personnel Action Request sub-process:

`... > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference`

The header itself is not reported as added, so it is already in v46.2. Each operation gained 4 paths, or 3 in the five Staffing import operations, which is consistent with this one reference and its children.

| Service | Operations |
|---|---|
| Absence Management | Enter Time Off, Import Time Off Request Event Batch, Request Leave of Absence, Import Request Leave of Absence Events, Request Return from Leave of Absence, Import Request Return from Leave of Absence Events |
| Human Resources | Change Legal Name, Change Personal Information |
| Staffing | Hire Employee, Import Hire Employee, Change Job, Import Change Job, Terminate Employee, Import Terminate Employee, Add Additional Job, Import Add Additional Job, Bulk Import End Additional Job, Edit Service Dates, Change Personal Information |

Change Personal Information is published in both Human Resources and Staffing, and the report counts it once in each.

- **Who is affected:** a caller that already sends the Personnel Action Request sub-process on one of these operations. A caller that does not send the sub-process does not send this header.
- **What the report leaves open:** whether the new reference is required once the header is sent. See "Newly required is narrow" above.
- **My reading:** none. The schema does not say what an assignment type is for. That is in Workday's release notes.
- **Check:** search integrations on these 19 operations for `Personnel_Action_Request_Sub_Process`. Any that send it need the answer to the open question before they move to v47.1.

### 3. Put Health Care Rate

Benefits Administration. 46 paths added and none removed. The first added branch is Health Care Rate Data > Health Care Rate Custom Calculated Data.

- **Who is affected:** a caller that loads health care rates through this operation. Nothing was removed, so no element such a caller sends has gone.
- **What the report leaves open:** whether the new branch is required once Health Care Rate Data is sent, and what the other added paths are.
- **Check:** if rates for a new plan year are loaded through this operation, validate the load against v47.1 before Open Enrollment setup. That is item 5 of BEN-01.

### 4. Personnel action requests, their setup data, and onboarding plans

Seven operations outside the four modules this pack covers.

| Service | Operation | Added | Removed | First added branch | First removed branch |
|---|---|---|---|---|---|
| Staffing | Cancel Personnel Action Request Event | 6 | 0 | Cancel Personnel Action Request Data > Personnel Action Request Data Header | |
| Staffing | Correct Personnel Action Request Event | 6 | 0 | Correct Personnel Action Request Data > Personnel Action Request Data Header | |
| Staffing | Import Personnel Action Status Update | 4 | 0 | Personnel Action Status Update Item > Personnel Action Request Event Status Reference | |
| Staffing | Put Legal Authority | 4 | 0 | Legal Authority Data > Parameter Data > Class Report Field Reference | |
| Staffing | Put Remark | 4 | 0 | Remark Data > Parameter Data > Class Report Field Reference | |
| Staffing | Put Nature of Action | 6 | 1 | Nature of Action Data > Legal Authorities Optional | Nature of Action Data > Don t Require Legal Authority and Remark |
| Human Resources | Put Onboarding Plan | 4 | 0 | Onboarding Plan Data > Onboarding Security Category Reference | |

Put Nature of Action is the eleventh request that lost an element. One element is gone and the first added one has a similar name, which suggests a replacement. The schema does not say so.

## Cross-check

- **Against Workday's own run.** Workday publishes a sample report with the tool, for the same two versions. Four of my five sections (Absence Management, Time Tracking, Human Resources and Staffing) are identical to the same sections of that sample, line for line. Benefits Administration is not in the sample, so that section has no second source. This shows my run reproduced Workday's. It is the same tool both times, so it is not an independent check of the schemas.
- **Totals.** The five sections add up to the figures in the report's first line, and the tables hold 33 rows for the 33 changed requests.

The AI coding assistant ran both checks.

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

## Open questions

1. Every removed branch in the 11 requests that lost elements.
2. Whether Personnel Action Assignment Type Reference and Health Care Rate Custom Calculated Data are required once their parents are sent.
3. What each change is for. That is not in the schema. It is in Workday's release notes.

[list_changes.py](list_changes.py) answers the first two. It calls the comparison tool's own functions and prints every branch, with a required flag on each added one. From the tool's folder:

```
python3 list_changes.py 46.2 47.1 --services Absence_Management Benefits_Administration Human_Resources Staffing --out other-services-changes.md
```

It has not been run for these services yet. It was tested on the two Payroll schemas, where its output matches the Payroll report: the same two operations, the same counts and the same branches.

## Decision log

"No action" means nothing in scope has to change. The Decision column is mine to fill in.

| # | Item | Recommendation | Reason | Decision |
|---|---|---|---|---|
| 1 | Time Tracking | No action | All 10 requests are identical in both versions | Pending |
| 2 | Delegated authentication removed from 10 operations | No action now. Before any hire, contract or account integration moves to v47.1, search it for delegated authentication elements | Nothing in scope sends these operations. Of everything in this report, this is the change most likely to make an existing request invalid | Pending |
| 3 | Assignment type reference added to 19 operations | No action on integrations. In a tenant on the new version, run the 15 scripts in those areas first | Nothing in scope sends the sub-process. The scripts are where a change in behaviour would show | Pending |
| 4 | Put Health Care Rate | No action. Check a rate load against v47.1 as part of BEN-01 item 5 | Additions only, and nothing in scope loads rates by web service | Pending |
| 5 | Personnel action requests, setup data and onboarding plans (7 operations) | No action | Outside the four modules and not sent by anything in scope | Pending |
| 6 | No script covers a return from leave | Add one script once the review of the existing 52 is finished, drafted from the Leave of Absence chapter if it covers returns | Two return-from-leave requests changed and the pack would not notice a problem there | Pending |
