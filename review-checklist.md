# Review checklist

For reviewing the 52 regression scripts against the manual chapters they were drafted from. It is organised by chapter, so each chapter is read once.

## How to use it

1. Open the chapter.
2. For each line below, go to the section named in italics, or use find-in-page on the term given.
3. Read the passage and mark the line: **OK** if the manual says this, **Wrong** with what the manual says instead, or **Not found**.
4. Fix the script, or note the script ID and the correction, then update the [review log](review-log.md) and the table in the [README](README.md).

Each line is the claim a script's expected result rests on, not the whole script.

## Where the section names come from

On 30 December 2026 the AI coding assistant read each chapter again through a page-reading tool. For every claim it recorded the section the tool found it under, and whether the tool found it at all.

That tool summarises a page and can misread it. So the section names tell me where to look, and nothing more. They are not the review. Section names may be sub-headings or tab names, not the chapter's main headings.

Nine scripts came back with a question, and the other 43 came back as found. All 52 have since been checked against the chapter text itself, and each of the nine is marked **Resolved** with the outcome.

## Payroll for Administrators

### [Payroll Input](https://doc.workday.com/workday-education/en-us/course-manuals/payroll-for-administrators/payroll-input.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#payroll-input).

- **PAY-01:** a one-time input needs a start date and an end date, and is processed in the subperiod that includes its end date. A worker in a period not yet calculated shows Not Yet Started. *Payroll Input Tasks, then Payroll Input and Calculation Statuses. Find "Not Yet Started".*
- **PAY-02:** an ongoing input needs only a start date. A mid-period change is prorated. *Payroll Input Tasks. Find "prorate".*
- **PAY-03:** an adjustment adds to or subtracts from a payment, and each adjustment entry is resolved separately. An override overwrites the payment. An override on a component already overridden through payroll input adds to the amount instead. *Payroll Input Tasks. Find "override".*
  - **Resolved:** the tool had raised a question on both wordings. The script now follows the manual on each.
- **PAY-04:** the EIB upload uses the Import Payroll Input web service and is uploaded with Launch / Schedule Integration. There is a report named Payroll Input Not Processed. *Payroll Input Methods, High-Volume Input Using Enterprise Interface Builder (EIB), and Payroll Reports. Find "Import Payroll Input".*
- **PAY-05:** input added after a period has been calculated puts the worker in Requires ReCalculation. *Payroll Input and Calculation Statuses. Find "Requires ReCalculation".*
- **PAY-08:** there is a Run Payroll Audit task and a Payroll Audit Exceptions report. *Payroll Audits.*
- **PAY-09:** there are reports named Payroll Accounting by Period/Pay Group and Fix Operational Journals with Errors. Run Pay Accounting regenerates entries without recalculating payroll. *Payroll Accounting Results. Find "Run Pay Accounting".*

### [Payroll Overview](https://doc.workday.com/workday-education/en-us/course-manuals/payroll-for-administrators/payroll-overview.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#payroll-overview).

- **PAY-06:** Smart Calculation does not pick up pay component configuration changes. Based on Result Status is the option for those. *Pay Calculation Options. Find "Based on Result Status".*
- **PAY-07:** results in Requires ReCalculation, Pending Completion, On Hold or In Error do not complete, and results that are In Progress do. The task is Run Pay Complete. *Payroll Processing Steps, in the row about completing payroll. Find "will not complete".*

### [Retro and Off Cycle Processing](https://doc.workday.com/workday-education/en-us/course-manuals/payroll-for-administrators/retro-and-off-cycle-processing.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#retro-and-off-cycle-processing).

- **PAY-10:** supported retro events are a compensation change, benefit election deductions and payroll input. A worker with one has the retro status Supported Retro to process. Differences go into the next regular period or an off-cycle payment. *Supported and Unsupported Retro, Retro Processing Statuses, and Retro Processing.*
  - **Resolved:** the task is Run Retro Pay Calculation, and step 1 now names it.
- **PAY-11:** a tax authority change is an unsupported event. The worker's retro status is Cannot Process Retro - has unsupported retro events. *Supported and Unsupported Retro, then Retro Processing Statuses. Find "tax authority".*
  - **Resolved:** the same task name as PAY-10.
- **PAY-12:** the order is manual payments, reversals, on-demand calculations, then on-cycle. All off-cycles are completed before any on-cycle calculation is completed. *Off-Cycle Processing.*
- **PAY-13:** a reversal backs out a completed result so it nets to zero. Only completed results can be reversed. *Reversals.*
- **BEN-11:** benefit election deductions are a supported retro event. *Supported and Unsupported Retro.*

## Absence for Administrators

### [Time Off Plans and Components](https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/time-off-plans-and-components.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#time-off-plans-and-components).

- **ABS-01:** Start of Period adds the accrual before time off is subtracted. End of Period adds it after. *Calculation Information. Find "Start of Period".*
- **ABS-04:** when the balance exceeds the upper limit, the excess is removed from the accrual and shown as forfeited. *Upper Limits. Find "Forfeited".*
- **ABS-05:** time off down to the lower limit is paid and time off beyond it is unpaid. A lower limit of 0 means no pay below a zero balance. A negative lower limit allows paid time off below zero. *Lower Limits, and Calculation Information.*
- **ABS-06:** Maximum Unpaid Time Off Units Allowed, set to 0, blocks unpaid time off. It applies only to plans that track balances. *Data Entry Validation Rules. Find "Maximum Unpaid".*
- **ABS-07:** amounts over the carryover limit show as Carryover Forfeited. Carryover happens before accruals on the same day. There is a report named Carryover Balances for Organization (by Worker). *Balance Information, and Carryover Limits and Balances. Find "Carryover Forfeited".*
- **ABS-08:** carryover can expire after a set number of days or months. Enable for Forfeiture Adjustment with the Forfeiture Type Expiring Accruals creates a forfeiture adjustment on the accrual expiration date. There is a report named Time off Forfeiture Adjustments for Workers. *Carryover Limits and Balances, and Forfeiture Options. Find "Expiring Accruals".*
- **ABS-09:** there is a validation named Multiple Time Off Requests Not Allowed for Same Date. *Data Entry Validation Rules.*
- **ABS-10:** Change Job has an Automated Accrual Adjustment step. An accrual with Based on as of Date is prorated from the as-of date of a job change that alters the worker's eligibility. *Calculation Information, in the part about accruals. Find "Automated Accrual Adjustment" and "as of Date".*

### [Calculations for Time Offs](https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/calculations-for-time-offs.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#calculations-for-time-offs).

- **ABS-02:** a tenure-based accrual uses a lookup calculation keyed on years of service. The date service is measured as of depends on the calculation. *What Types of Calculations Can I Define in Workday? Find "years of service".*
  - **Resolved:** the manual's lookup example uses the first day of the period, and its lookup table example uses the period end date. The script no longer assumes either.
- **ABS-03:** the delivered calculation Prorata: Prorata Percent if Hire Date Mid-Period (based on Calendar Days) resolves to 0.5 for a hire on 16 June in a June period. *Proration. Find "resolves to".*
  - **Resolved:** the manual's list is a sample, so the script now names the one calculation it tests.

### [Leave of Absence](https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/leave-of-absence.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#leave-of-absence).

- **ABS-11:** with Do Not Allow Request selected, the worker must correct or cancel. With it cleared, the worker gets a warning and the request routes to the approver. *Leave of Absence Rules, in the part about hard and soft errors. Find "Do Not Allow Request".*
- **ABS-12:** a worker must meet the Additional Criteria on the first day of leave, and the leave type prompt shows only the types they are eligible for. *Leave Types with Balance Tracking, on the Details tab, then Leave of Absence Rules. Find "Additional Criteria".*
- **ABS-13 and PAY-14:** Payroll Effect stops regular payroll processing, and run category settings can keep some earnings or deductions. Absence Accrual Effect can stop time off accrual through an eligibility exclusion. *Leave Types with Balance Tracking, on the Details tab. Find "Payroll Effect".*
- **ABS-14:** intermittent time off is deducted from both the time off plan and the leave balance. A leave validation can fail while the time off plan still has a balance. *Coordinated Leaves and Time Off. Find "intermittent".*
- **TT-12:** being on leave does not stop worked-time entry by itself. A Time Tracking validation has to be built to block it. *Leave of Absence Rules, in the part about timing and application of leave rules. Find "Time Tracking".*
  - **Resolved:** the manual states both, in a note on Time Tracking. The tool had missed the first.
- **BEN-12:** Benefit Effect might require a change to the worker's benefits, and the change is made by reporting a life event. *Leave Types with Balance Tracking, on the Details tab. Find "Benefit Effect".*

The chapter does not describe returning a worker from leave.

## Time Tracking for Administrators

### [Overview of Time Tracking](https://doc.workday.com/workday-education/en-us/course-manuals/time-tracking-for-administrators/overview-of-time-tracking.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#overview-of-time-tracking).

- **TT-04:** the time block statuses include Saved for Later, Submitted, Sent Back, Approved and Paid. The manual says to enter a comment when sending entries back. *Time Blocks, in the status table. Find "Sent Back".*
- **TT-09:** requested time off gets the default calculation tag. *Time Entry. Find "default calculation tag".*
  - **Resolved:** the manual says the default calculation tag is applied to time off, and that tagged time offs sum in totals. It does not describe how time off is shown on the calendar, so the script now checks the totals.
- **TT-10:** approved time is routed to payroll, and a time block shows Paid once it has been paid through Workday Payroll. *Time Entry, then Time Blocks. Find "Paid".*
- **TT-11:** time is saved in the worker's time zone, even when a manager in another zone enters it. *Time Blocks. Find "time zone".*

### [Hours Only Setup Components](https://doc.workday.com/workday-education/en-us/course-manuals/time-tracking-for-administrators/hours-only-setup-components.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#hours-only-setup-components).

- **TT-01:** only time blocks with calculation tags sum into totals, so a time entry code needs a default calculation tag. *Additional Totals. Find "default calculation tag".*
- **TT-02:** the example calculation tags regular hours over 40 with a weekly overtime tag. *Calculation Tags. Find "Weekly Overtime".*
- **TT-03:** an Increment for Hours Entry of 0.25 means quarter-hour intervals, and an entry outside the increment is refused. *Increment for Hours Entry.*
- **TT-04:** Enter Time has three steps: Enter Time, Submit Time and Approve Time. *Enter Time Business Process.*
- **TT-05:** there are reports named Audit - Workers with Multiple Time Entry Templates and Audit - Workers with Multiple Time Period Schedules. *Eligibility for Time Entry Templates, and Eligibility for Period Schedules. Find "Audit -".*
- **TT-06:** period schedules have lock dates, lock in Pacific Time, and users who are exempt need the Time Tracking: Exempt from Lockout domain. *Open and Closed Dates for Time Entry. Find "Pacific".*
- **TT-07:** time codes are assigned to groups, not workers. A worker can always use the template's default time entry code. *Worker Eligibility and Time Code Groups, then Time Entry Template. Find "default".*
  - **Resolved:** the exception is in the manual. The script's setup now rules out project time entry.
- **TT-08:** Auto-fill from Schedule requires the worker to have a work schedule calendar. *The calendar section of the template. Find "Auto-fill".*

## Benefits for Administrators

### [Open Enrollment](https://doc.workday.com/workday-education/en-us/course-manuals/benefits-for-administrators/open-enrollment.html)

Checked against the chapter text on 30 December 2026. The result is in the [review log](review-log.md#open-enrollment).

- **BEN-01:** the six setup items: an event type for every benefit group being processed, shared or separate, a plan year definition that includes all coverage types, enrollment event rules, benefit group membership from eligibility rules, updated plans and rates with dependencies reviewed, and payroll period schedules for the new year. *Setting Up Open Enrollment.*
  - **Resolved:** the manual says groups can use different event types or share one. Item 1 now says so.
- **BEN-02:** Initiate Open Enrollment takes an Open Until date and an Event Date, and plan year definitions populate from the Event Date. There is an Open Enrollment Status Report. *Setting Up Open Enrollment, then Open Enrollment Elections. Find "Open Until".*
- **BEN-03:** a worker can Save for Later, and after submitting can use Change Open Enrollment until the event closes. *Open Enrollment Elections. Find "Change Open Enrollment".*
- **BEN-04:** there is a Send Reminder Emails task, which sends to the event statuses selected. *Open Enrollment Process. Find "Send Reminder".*
- **BEN-05:** a worker who becomes eligible after the event has started gets an event automatically when the hire closes. There is a report named Eligible Workers with no Open Enrollment. *Adding and Removing Employees From Open Enrollment.*
- **BEN-06:** where Terminate Employee is linked to a benefit event, a termination dated before the Open Enrollment event date terminates benefits, and the Open Enrollment event is reprocessed and cancelled. *Adding and Removing Employees From Open Enrollment. Find "Terminate".*
- **BEN-07:** unsubmitted changes are ignored. Current elections are waived or continued according to the enrollment event rule and default rule. *Closing Open Enrollment.*
- **BEN-08:** the event does not close by itself on its closing date. It is closed manually or by a schedule. After closing, workers cannot change elections but administrators can until finalization. *Closing Open Enrollment.*
- **BEN-09:** Finalize Open Enrollment is run manually unless Finalize Events After Closing was selected when scheduling the close. After finalizing, changes need Correct, not Change Elections. *Finalizing Open Enrollment. Find "Finalize Events After Closing".*
- **BEN-10:** reopening rescinds the earlier event, creates a new one and keeps the worker's earlier elections. *Reopen Open Enrollment.*
