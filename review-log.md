# Review log

The result of checking the regression scripts against the manual chapters they were drafted from, one chapter at a time.

## How the check is done

1. I copy the chapter's text from doc.workday.com.
2. The AI coding assistant compares every claim in [review-checklist.md](review-checklist.md) with that text and records the section that states it.
3. Where a script and the manual differ, the script is corrected and the change is listed here.

The manual's text is not kept in this repository. "Matches" means the manual states the claim. It does not mean the script has been run.

## Progress

| Chapter | Scripts | Checked |
|---|---|---|
| Payroll Input | PAY-01 to PAY-05, PAY-08, PAY-09 | 30 December 2026 |
| Payroll Overview | PAY-06, PAY-07 | 30 December 2026 |
| Retro and Off Cycle Processing | PAY-10 to PAY-13, and part of BEN-11 | 30 December 2026 |
| Time Off Plans and Components | ABS-01, ABS-04 to ABS-10 | 30 December 2026 |
| Calculations for Time Offs | ABS-02, ABS-03 | 30 December 2026 |
| Leave of Absence | ABS-11 to ABS-14, TT-12, PAY-14, BEN-12 | 30 December 2026 |
| Overview of Time Tracking | TT-09 to TT-11, and part of TT-04 | 30 December 2026 |
| Hours Only Setup Components | TT-01 to TT-08 | 30 December 2026 |
| Open Enrollment | BEN-01 to BEN-11 | 30 December 2026 |

## Payroll Input

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-12-18".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| PAY-01 | A one-time input needs a start date and an end date, and is processed in the subperiod that includes its end date | Payroll Input Tasks, under One-Time | Matches |
| PAY-01 | Not Yet Started is the status when the input is for a period that has not been calculated | Payroll Input and Calculation Statuses | Matches |
| PAY-02 | An ongoing input needs only a start date, and a change made during the period is prorated | Payroll Input Tasks, under Ongoing | Matches |
| PAY-03 | An adjustment adds to or subtracts from a payment | Payroll Input Tasks, under Adjustment | Matches |
| PAY-03 | An adjustment "has its own result line" | Payroll Input Tasks, under Adjustment | Corrected. The manual says each adjustment entry is resolved separately. It does not use "result line" for this |
| PAY-03 | An override overwrites a payment | Payroll Input Tasks, under Override | Matches |
| PAY-03 | A further override adds to the amount when one is already in place from payroll input | Payroll Input Tasks, under Override | Matches. Step 3 now states the manual's condition: the first override was entered through payroll input as an ongoing or one-time override |
| PAY-04 | The bulk load is an EIB based on the Import Payroll Input web service | Payroll Input Methods, and High-Volume Input Using Enterprise Interface Builder (EIB) | Matches |
| PAY-04 | The upload is launched with Launch / Schedule Integration | High-Volume Input Using Enterprise Interface Builder (EIB), step 5 | Matches |
| PAY-04 | A report named Payroll Input Not Processed shows unprocessed input | Payroll Reports | Matches |
| PAY-05 | Requires ReCalculation is the status when the input is for a period that has already been calculated | Payroll Input and Calculation Statuses | Matches |
| PAY-08 | There is a Run Payroll Audit task and a Payroll Audit Exceptions report | Payroll Audits | Matches |
| PAY-09 | Payroll Accounting by Period/Pay Group and Fix Operational Journals with Errors are reports. Run Pay Accounting regenerates the accounting entries and does not recalculate payroll | Payroll Accounting Results | Matches |

### Changes made

- **PAY-03:** the expected result no longer says "result line", and step 3 names the manual's condition. The expected result also records the manual's advice for that case, which is to use an adjustment.
- **PAY-01:** "sub-period" changed to "subperiod", which is Workday's spelling.

### Noted for later

The manual says payroll input does not cause proration: an override entered for part of a period applies to the whole subperiod. No script tests this.

## Payroll Overview

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-12-18".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| PAY-06 | Smart Calculation does not pick up configuration changes such as changes to pay components | Pay Calculation Options | Matches |
| PAY-06 | Based on Result Status is the option to use when configuration changes must be picked up | Pay Calculation Options | Matches. Step 2 now says to select the result statuses, as the option requires |
| PAY-06 | The task is Run Pay Calculation | Payroll Processing Steps | Matches |
| PAY-07 | Results in Requires ReCalculation, Pending Completion, On Hold or In Error do not complete, and the task is Run Pay Complete | Payroll Processing Steps, under Complete Payroll | Matches |
| PAY-07 | "The others do" | Payroll Processing Steps, under Complete Payroll | Corrected. The manual says the task completes results that are In Progress. It does not say every other status completes |

### Changes made

- **PAY-07:** the expected result now says results that are In Progress complete.
- **PAY-06:** step 2 says to select the result statuses.

### Noted for later

- A result in Waiting needs a recalculation and a completed retro before payroll can be completed. PAY-07 does not cover that status.
- The manual says some changes that affect payroll results do not move the worker to Requires ReCalculation. No script tests which.

## Retro and Off Cycle Processing

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-12-18".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| PAY-10 | A compensation change, a change in benefit election deductions and payroll input are supported retro events | Supported and Unsupported Retro | Matches |
| PAY-10 | The task is "Retro Pay Calculation" | Retro Processing | Corrected. The task is Run Retro Pay Calculation. Step 3 now names Run Retro Pay Complete, which the Payroll Overview chapter gives as the task that completes a retro |
| PAY-10 | The worker "shows as supported retro to process" | Retro Processing Statuses | Corrected to the status as the manual writes it: Supported Retro to process |
| PAY-10 | Differences go into the next regular period or an off-cycle payment | Retro Processing | Matches |
| PAY-10 | Setup: a compensation change in a completed period | Unprocessed Retro | Corrected. The manual lists two things that leave a supported event unprocessed: an unsupported transaction processed with it, and a date before the worker's No Retro Processing Prior To date. The setup now rules out both |
| PAY-11 | A tax authority change triggers retro and is not a supported event | Supported and Unsupported Retro | Matches |
| PAY-11 | The worker "is flagged as unable to process" | Retro Processing Statuses | Corrected to the status as the manual writes it: Cannot Process Retro - has unsupported retro events |
| PAY-11 | No difference is calculated and a manual adjustment is needed | Supported and Unsupported Retro, and Retro Processing Statuses | Matches |
| PAY-12 | The sequence is manual payments, reversals, on-demand calculations, then on-cycle | Off-Cycle Processing, under Processing Sequence | Matches. The script now says Workday enforces it |
| PAY-12 | "All off-cycles finish before the on-cycle calculation" | Off-Cycle Processing, under Processing Sequence | Corrected. The manual says all off-cycles must be completed before any on-cycle calculation is completed, and that the current payroll must be recalculated for the workers affected |
| PAY-13 | Only completed results can be reversed, and a reversal zeroes out the entry | Reversals | Matches |
| BEN-11 | A change in benefit election deductions is a supported retro event | Supported and Unsupported Retro | Matches. The rest of BEN-11 belongs to the Open Enrollment chapter |

### Changes made

- **PAY-10:** task names, the exact retro status, and two conditions added to the setup.
- **PAY-11:** task name and the exact retro status.
- **PAY-12:** title, steps and expected result now follow the manual: complete the off-cycle, recalculate the on-cycle pay, then read it.

### Noted for later

- An unsupported retro event changes the worker's No Retro Processing Prior To date. No script reads that date before and after.
- Off-cycles processed in their own adjustment run do not affect the regular on-cycle run. PAY-12 assumes the payment is attached to the open period.
- A change in benefit dependents does not trigger retro.

## Time Off Plans and Components

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-12-18".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| ABS-01 | Start of Period adds the accrual before time off is subtracted, and End of Period adds it after | Time Off Plans with Balance Tracking, on the Calculation tab | Matches |
| ABS-04 | An accrual that takes the balance over the upper limit is reduced by the excess, which shows as forfeited | Upper Limits | Matches |
| ABS-05 | Time off up to and including the lower limit is paid, and the rest is unpaid. A limit of 0 means no pay below zero, and a negative limit allows paid time below zero | Lower Limits, and the Calculation tab | Matches |
| ABS-06 | Maximum Unpaid Time Off Units Allowed set to 0 prevents unpaid time off, and applies only to plans that track balances | Time Off, under Data Entry Validation Rules | Matches. The setup now says the validation is set to stop the request, because the manual says a validation can stop a request or only warn |
| ABS-07 | Units over the carryover limit show as Carryover Forfeited, carryover happens before accruals on the same day, and the report Carryover Balances for Organization (by Worker) exists | The Balance tab, and Carryover Limits and Balances | Matches |
| ABS-08 | Carryover can be given an expiration | The Balance tab, and Carryover Limits and Balances | Matches |
| ABS-08 | A forfeiture adjustment is created when carried-over time expires | Time Off, under Forfeiture Options | Corrected. The manual ties the Expiring Accruals forfeiture adjustment to an accrual's expiration date. It does not say expired carryover produces one. The script now tests the two separately |
| ABS-09 | Multiple Time Off Requests Not Allowed for Same Date prevents a second request for a date | Time Off, under Data Entry Validation Rules | Matches. The setup now says the validation is set to stop the request |
| ABS-10 | Change Job has an Automated Accrual Adjustment step | Accrual, on the Calculation tab, under Rounding | Matches. The manual names the step when describing rounding |
| ABS-10 | An accrual is prorated on a change to scheduled hours | Accrual, on the Calculation tab, under Options | Corrected. The manual says Based on as of Date prorates the accrual from the as-of date of a job change when the worker's eligibility changes. The script now uses a job change that alters eligibility |

### Changes made

- **ABS-08:** rewritten to test carryover expiry and accrual expiry on two workers.
- **ABS-10:** setup, steps and expected result now follow the manual's condition.
- **ABS-06 and ABS-09:** setup says the validation is set to stop the request.

### Noted for later

- With the calculation Accrual Date Pause if Worker is Absent, an annual accrual is delayed while the worker is absent and granted when they return. This is the only statement about a return from absence in the three Absence chapters, and a possible source for a return-from-leave script.
- An intermittent time off request is checked in this order: worker eligibility, time off validations, then leave validations.

## Calculations for Time Offs

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2023-06-23".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| ABS-02 | A tenure-based accrual uses a lookup calculation keyed on years of service | What Types of Calculations Can I Define in Workday? | Matches |
| ABS-02 | Service is measured "as of the period end date" | What Types of Calculations Can I Define in Workday?, and Advanced Lookup Tables in Lookup Calculations | Corrected. The lookup example measures service as of the first day of the period. The lookup table example uses a delivered calculation as of the period end date. The date depends on the calculation chosen, so the script no longer assumes one |
| ABS-03 | "The delivered prorata calculations" use calendar days | Proration | Corrected. The manual lists a sample of delivered calculations, each named as based on calendar days. The script now names the one it tests |
| ABS-03 | A hire on 16 June in a June period resolves to 0.5 | Proration | Matches |

### Changes made

- **ABS-02:** setup and expected result.
- **ABS-03:** names the calculation.

## Leave of Absence

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-12-18".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| ABS-11 | With Do Not Allow Request selected, the worker must correct or cancel. With it cleared, the worker gets a warning and the request goes to an approver | Leave of Absence Rules, under Validations: Hard and Soft Errors | Matches |
| ABS-12 | Additional Criteria must be met on the first day of the requested leave, and the prompt shows only leave types the worker is eligible for | Leave Types with Balance Tracking, on the Details tab, and Leave of Absence Rules | Matches |
| ABS-13 and PAY-14 | Payroll Effect stops regular payroll processing, except what the run category is configured to keep | Leave Types with Balance Tracking, on the Details tab | Matches |
| ABS-13 | Absence Accrual Effect works with time off eligibility criteria that exclude accrual during the leave | Leave Types with Balance Tracking, on the Details tab | Matches. The setup wording is clearer |
| ABS-14 | Intermittent time off is deducted from both balances, and a leave validation can trigger while the time off plan has a balance | Coordinated Leaves and Time Off | Matches. The setup now includes the balance validation the script relies on |
| TT-12 | Being on leave does not stop worked-time entry by itself, and a Time Tracking validation can be built to stop it | Leave of Absence Rules, in a note on Time Tracking | Matches |
| BEN-12 | A benefit election change "is prompted through a life event" | Leave Types with Balance Tracking, on the Details tab | Corrected. The manual says the change is made by reporting a life event and updating the elections. It does not describe a prompt or an automatic change |

### Changes made

- **BEN-12:** title, steps and expected result.
- **ABS-13 and ABS-14:** setup wording.

### Noted for later

- The chapter does not describe returning a worker from leave.
- Under Payroll Effect, one sentence says that leaving the checkbox clear means the leave "will affect" regular payroll processing. The next sentence says selecting it stops processing. The scripts rely on the second.

## Overview of Time Tracking

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-07-10".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| TT-04 | Time blocks have the statuses Saved for Later, Submitted, Sent Back and Approved | Time Blocks | Matches. The expected result now uses the labels the manual says are displayed: Not Submitted, Submitted, Needs Attention and Approved |
| TT-04 | A send-back "is refused without a comment" | Time Blocks | Corrected. The manual says to enter a comment when sending entries back. It does not say a send-back without one is refused |
| TT-09 | Workday applies the configured default calculation tag to time off | Time Entry | Matches |
| TT-09 | Approved time off "appears on the calendar", and View Details opens the time off block | Time Entry, and Time Blocks | Corrected. The manual does not describe how time off is shown on the time entry calendar. The script now checks the totals, which the Hours Only chapter says include tagged time offs |
| TT-10 | Submitted and approved time is routed to payroll, and Paid means time paid through Workday Payroll | Time Entry, and Time Blocks | Matches. The manual does not say at which payroll step a block becomes Paid, so the script asks for that to be recorded |
| TT-11 | Time is saved in the worker's time zone even when a manager in another time zone enters it | Time Blocks | Matches |

### Changes made

- **TT-04:** displayed labels, the approval routing in the setup, and the send-back comment.
- **TT-09:** rewritten around totals.
- **TT-10:** setup and expected result.

## Hours Only Setup Components

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-07-10".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| TT-01 | Hours take the time entry code's default calculation tag, and only tagged time sums in totals | Calculation Tags, and Time Entry Template under Additional Totals | Matches. The setup now says the template's totals include the tag |
| TT-02 | A calculation can tag regular hours over 40 with a Weekly Overtime calculation tag | Calculation Tags | Matches. The manual gives this as an example |
| TT-03 | With an increment of 0.25, time must be entered in multiples of 0.25 hours | Time Entry Codes, under Increment for Hours Entry | Matches. The expected result now adds what the manual says happens otherwise: an error message, and the time is not saved |
| TT-04 | The required steps are Enter Time, Submit Time and Approve Time | Enter Time Business Process | Matches. The manual says approval routing is configured, so the setup now says so |
| TT-05 | The two audit reports exist, and a worker should have one template and one period schedule | Time Entry Template, and Time Period Schedules | Matches |
| TT-06 | Lock Time Entry stops entry, exempt users need the Time Tracking: Exempt from Lockout domain, and schedules lock in Pacific Time | Time Period Schedules, under Open and Closed Dates for Time Entry | Matches. The setup now places the test between the lock and the unlock or close, because a closed period is closed to everyone |
| TT-07 | Time codes belong to time code groups, and a worker can still use the template's default time entry code | Eligibility, and Time Entry Codes | Matches |
| TT-07 | The default code is "still offered", with no exception | Time Entry Template, under Default Time Entry Code | Corrected. The manual says the default code is not available for entry when project time is enabled on the template |
| TT-08 | Auto-fill from Schedule needs the worker to be assigned to a work schedule calendar | Time Entry Template, under Entry Methods, and Configure Template Entry Options | Matches. The manual does not say what a worker without one sees, so the script asks for that to be recorded |

### Changes made

- **TT-07:** setup and expected result.
- **TT-01, TT-03, TT-06 and TT-08:** setup or expected result made exact.

## Open Enrollment

Checked on 30 December 2026 against the page as it stood that day. It showed "Last Updated: 2026-07-10".

| Script | Claim | Section that states it | Result |
|---|---|---|---|
| BEN-01 | "An event type for each benefit group" | Setting Up Open Enrollment | Corrected. The manual says each group can use a different event type, and that groups with the same event type and dates can be initiated together. Item 1 now says groups can share one |
| BEN-01 | Items 2 to 6: plan year definition, enrollment event rules, benefit group membership, plans, rates and dependencies, and payroll period schedules | Setting Up Open Enrollment | Matches |
| BEN-02 | Initiation takes the benefit groups, the event type, an Open Until date and an Event Date, and plan year definitions populate from the Event Date | Setting Up Open Enrollment, under Initiate Open Enrollment | Matches |
| BEN-03 | A worker can Save for Later, and after submitting can use Change Open Enrollment until the event closes | Open Enrollment Elections | Matches. The setup now says employee entry is configured |
| BEN-04 | Send Reminder Emails reaches workers who have not submitted | Open Enrollment Elections, under Send Reminder Email | Corrected. The task sends to the event statuses selected. The step now selects the statuses that mean not submitted |
| BEN-05 | A worker who becomes eligible after the event starts gets an event when the hire closes, and the report Eligible Workers with no Open Enrollment exists | Adding and Removing Employees From Open Enrollment | Matches |
| BEN-06 | Where Terminate Employee is linked to a benefit event, a termination before the event date terminates benefits, and the Open Enrollment event is reprocessed and cancelled | Adding and Removing Employees From Open Enrollment | Matches |
| BEN-07 | Unsubmitted changes are ignored, and current elections are waived or continued by the enrollment event rule and default rule | Closing Open Enrollment | Matches |
| BEN-07 | The event shows "closed with no changes" | Closing Open Enrollment | Corrected. The manual names two closed statuses without saying which applies, so the script asks for it to be recorded |
| BEN-08 | Closing "never runs automatically" | Closing Open Enrollment | Corrected. The manual says the event does not close by itself on its closing date. It is closed manually or by a schedule |
| BEN-08 | After closing, workers cannot change elections and administrators can until the event is finalized | Closing Open Enrollment | Matches |
| BEN-09 | Finalizing is manual unless Finalize Events After Closing was selected, it activates the elections, and later changes use Correct in place of Change Elections | Finalizing Open Enrollment, and Open Enrollment Process | Matches. Step 3 now reads which button is offered |
| BEN-10 | Reopening rescinds the earlier event and creates a new one that keeps the earlier elections | Reopen Open Enrollment | Matches |
| BEN-10 | Setup: "a submitted event" | Reopen Open Enrollment | Corrected. The manual says closed or finalized events can be reopened, within the Days in Reopen Period, where the event type has Enable Reopen of Open Enrollment Event selected |
| BEN-11 | Deductions follow the new elections | Payroll Overview, under Sources of Payroll Data | Matches. The Open Enrollment chapter does not cover payroll, so the source line now names the Payroll Overview chapter, which lists benefit elections as a source of payroll data |

### Changes made

- **BEN-01, BEN-04, BEN-07, BEN-08 and BEN-10:** corrected as above.
- **BEN-03, BEN-09 and BEN-11:** setup, step or source line made exact.

## Summary

All 52 scripts were checked on 30 December 2026. "Corrected" in the tables above marks a claim the manual does not support as it was written. That happened in 18 scripts, and every one was fixed the same day. The other 34 match their chapter, some with the setup or wording made more exact.
