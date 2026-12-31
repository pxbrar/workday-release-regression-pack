# Review checklist

For reviewing the 52 regression scripts against the manual chapters they were drafted from. It is organised by chapter, so each chapter is read once.

## How to use it

1. Open the chapter.
2. For each line below, find the passage that supports it.
3. Mark it: **OK** if the manual says this, **Wrong** with what the manual says instead, or **Not found**.
4. Fix the script, or note the script ID and the correction, then update the review table in the [README](README.md).

Each line is the claim a script's expected result rests on, not the whole script.

## Payroll for Administrators

### [Payroll Input](https://doc.workday.com/workday-education/en-us/course-manuals/payroll-for-administrators/payroll-input.html)

- **PAY-01:** a one-time input needs a start date and an end date, and is processed in the sub-period that contains its end date. A worker in a period not yet calculated shows Not Yet Started.
- **PAY-02:** an ongoing input needs only a start date. A mid-period change is prorated.
- **PAY-03:** an adjustment adds to or subtracts from a payment and gets its own result. An override overwrites the payment. An override on a component already overridden through payroll input adds to the amount instead.
- **PAY-04:** the EIB upload uses the Import Payroll Input web service and is uploaded with Launch / Schedule Integration. There is a report named Payroll Input Not Processed.
- **PAY-05:** input added after a period has been calculated puts the worker in Requires ReCalculation.
- **PAY-08:** there is a Run Payroll Audit task and a Payroll Audit Exceptions report.
- **PAY-09:** there are reports named Payroll Accounting by Period/Pay Group and Fix Operational Journals with Errors. Run Pay Accounting regenerates entries without recalculating payroll.

### [Payroll Overview](https://doc.workday.com/workday-education/en-us/course-manuals/payroll-for-administrators/payroll-overview.html)

- **PAY-06:** Smart Calculation does not pick up pay component configuration changes. Based on Result Status is the option for those.
- **PAY-07:** results in Requires ReCalculation, Pending Completion, On Hold or In Error do not complete.

### [Retro and Off Cycle Processing](https://doc.workday.com/workday-education/en-us/course-manuals/payroll-for-administrators/retro-and-off-cycle-processing.html)

- **PAY-10:** supported retro events are a compensation change, benefit election deductions and payroll input. A worker with one shows as supported retro to process. Differences go into the next regular period or an off-cycle payment.
- **PAY-11:** a tax authority change is an unsupported event. The worker is flagged as unable to process because of an unsupported retro event.
- **PAY-12:** the order is manual payments, reversals, on-demand calculations, then on-cycle. All off-cycles finish before the on-cycle calculation.
- **PAY-13:** a reversal backs out a completed result so it nets to zero. Only completed results can be reversed.
- **BEN-11:** benefit election deductions are a supported retro event.

## Absence for Administrators

### [Time Off Plans and Components](https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/time-off-plans-and-components.html)

- **ABS-01:** Start of Period adds the accrual before time off is subtracted. End of Period adds it after.
- **ABS-04:** when the balance exceeds the upper limit, the excess is removed from the accrual and shown as forfeited.
- **ABS-05:** time off down to the lower limit is paid and time off beyond it is unpaid. A lower limit of 0 means no pay below a zero balance. A negative lower limit allows paid time off below zero.
- **ABS-06:** Maximum Unpaid Time Off Units Allowed, set to 0, blocks unpaid time off. It applies only to plans that track balances.
- **ABS-07:** amounts over the carryover limit show as Carryover Forfeited. Carryover happens before accruals on the same day. There is a report named Carryover Balances for Organization (by Worker).
- **ABS-08:** carryover can expire after a set number of days or months. Enable for Forfeiture Adjustment with the type Expiring Accruals creates a forfeiture adjustment on the expiry date. There is a report named Time off Forfeiture Adjustments for Workers.
- **ABS-09:** there is a validation named Multiple Time Off Requests Not Allowed for Same Date.
- **ABS-10:** Change Job runs an Automated Accrual Adjustment step. Accruals can be prorated by as-of date on a job change.

### [Calculations for Time Offs](https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/calculations-for-time-offs.html)

- **ABS-02:** a tenure-based accrual uses a lookup calculation keyed on years of service as of the period end date.
- **ABS-03:** the delivered prorata calculations use calendar days, not work days. The example of a hire on 16 June in a June period resolves to 0.5.

### [Leave of Absence](https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/leave-of-absence.html)

- **ABS-11:** with Do Not Allow Request selected, the worker must correct or cancel. With it cleared, the worker gets a warning and the request routes to the approver.
- **ABS-12:** a worker must meet the Additional Criteria on the first day of leave, and the leave type prompt shows only the types they are eligible for.
- **ABS-13 and PAY-14:** Payroll Effect stops regular payroll processing, and run category settings can keep some earnings or deductions. Absence Accrual Effect can stop time off accrual through an eligibility exclusion.
- **ABS-14:** intermittent time off is deducted from both the time off plan and the leave balance. A leave validation can fail while the time off plan still has a balance.
- **TT-12:** being on leave does not stop worked-time entry by itself. A Time Tracking validation has to be built to block it.
- **BEN-12:** Benefit Effect may require a benefit election change through a life event.

## Time Tracking for Administrators

### [Overview of Time Tracking](https://doc.workday.com/workday-education/en-us/course-manuals/time-tracking-for-administrators/overview-of-time-tracking.html)

- **TT-04:** the statuses run Saved for Later, Submitted, Approved, Paid. A comment is required when sending time back.
- **TT-09:** requested time off gets the default calculation tag.
- **TT-10:** approved time is routed to payroll, and a time block shows Paid once it has been paid through Workday Payroll.
- **TT-11:** time is saved in the worker's time zone, even when a manager in another zone enters it.

### [Hours Only Setup Components](https://doc.workday.com/workday-education/en-us/course-manuals/time-tracking-for-administrators/hours-only-setup-components.html)

- **TT-01:** only time blocks with calculation tags sum into totals, so a time entry code needs a default calculation tag.
- **TT-02:** the example calculation tags regular hours over 40 with a weekly overtime tag.
- **TT-03:** an Increment for Hours Entry of 0.25 means quarter-hour intervals. Check whether the manual says an entry outside the increment is refused: the script assumes it is.
- **TT-04:** Enter Time has three steps: Enter Time, Submit Time and Approve Time.
- **TT-05:** there are reports named Audit - Workers with Multiple Time Entry Templates and Audit - Workers with Multiple Time Period Schedules.
- **TT-06:** period schedules have lock dates, lock in Pacific Time, and users who are exempt need the Time Tracking: Exempt from Lockout domain.
- **TT-07:** time codes are assigned to groups, not workers. A worker can always use the template's default time entry code.
- **TT-08:** Auto-fill from Schedule requires the worker to have a work schedule calendar.

## Benefits for Administrators

### [Open Enrollment](https://doc.workday.com/workday-education/en-us/course-manuals/benefits-for-administrators/open-enrollment.html)

- **BEN-01:** the six setup items: an event type per benefit group, a plan year definition that includes all coverage types, enrollment event rules, benefit group membership from eligibility rules, updated plans and rates with dependencies reviewed, and payroll period schedules for the new year.
- **BEN-02:** Initiate Open Enrollment takes an Open Until date and an Event Date, and plan year definitions populate from the Event Date. There is an Open Enrollment Status Report.
- **BEN-03:** a worker can Save for Later, and after submitting can use Change Open Enrollment until the event closes.
- **BEN-04:** there is a Send Reminder Emails task.
- **BEN-05:** a worker who becomes eligible after the event has started gets an event automatically when the hire closes. There is a report named Eligible Workers with no Open Enrollment.
- **BEN-06:** where Terminate Employee is linked to a benefit event, a termination dated before the Open Enrollment event date terminates benefits, and the Open Enrollment event is reprocessed and cancelled.
- **BEN-07:** unsubmitted changes are ignored. Current elections are waived or continued according to the enrollment event rule and default rule.
- **BEN-08:** closing is never automatic. After closing, workers cannot change elections but administrators can until finalization.
- **BEN-09:** Finalize Open Enrollment is run manually unless Finalize Events After Closing was selected when scheduling the close. After finalizing, changes need Correct, not Change Elections.
- **BEN-10:** reopening rescinds the earlier event, creates a new one and keeps the worker's earlier elections.
