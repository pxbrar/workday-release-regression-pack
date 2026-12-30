# Time Tracking regression scripts

Twelve scripts for time entry, calculation, approval and period control.

Status of every script: **not run**. Review status is tracked in the [README](../README.md).

Sources are chapters of Workday's Time Tracking for Administrators course manual, listed in [sources.md](../sources.md). Values in angle brackets come from your own configuration.

### TT-01 Reported time is tagged and counted

- **Protects:** the default calculation tag on a time entry code. Only tagged time blocks sum into totals.
- **Setup:** a worker on a time entry template whose default time entry code has a default calculation tag.
- **Steps:** 1. As the worker, enter 8 hours on one day. 2. Open View Details on the time block. 3. Read the daily total.
- **Expected:** a calculated time block exists with the default tag, and the 8 hours appear in the daily total.
- **Source:** Hours Only Setup Components.

### TT-02 Weekly overtime is calculated

- **Protects:** a time calculation that tags hours over a weekly threshold.
- **Setup:** a worker eligible for a calculation that tags regular hours over 40 in a week as weekly overtime.
- **Steps:** 1. Enter 45 regular hours across one week. 2. Read the calculated time blocks and the weekly total.
- **Expected:** 40 hours keep the regular tag and 5 hours carry the weekly overtime tag.
- **Source:** Hours Only Setup Components.

### TT-03 Hours are accepted only in the configured increment

- **Protects:** Increment for Hours Entry on the time entry code.
- **Setup:** a time entry code with an increment of 0.25.
- **Steps:** 1. Enter 7.25 hours. 2. Enter 7.1 hours.
- **Expected:** 7.25 is accepted. 7.1 is not, because entries must be in quarter-hour steps.
- **Source:** Hours Only Setup Components.

### TT-04 Time moves through its statuses, and a send-back needs a comment

- **Protects:** the Enter Time business process: Enter Time, Submit Time, Approve Time.
- **Setup:** a worker and their approver.
- **Steps:** 1. Enter time and save it without submitting. 2. Submit it. 3. As the approver, send it back without a comment, then with one. 4. Resubmit and approve.
- **Expected:** the status reads Saved for Later, then Submitted, then Approved. Sending back is refused without a comment and accepted with one.
- **Source:** Overview of Time Tracking; Hours Only Setup Components.

### TT-05 Every worker has one template and one period schedule

- **Protects:** eligibility rules that a release or a reorganisation can cause to overlap.
- **Setup:** none.
- **Steps:** 1. Run Audit - Workers with Multiple Time Entry Templates. 2. Run Audit - Workers with Multiple Time Period Schedules.
- **Expected:** neither report returns a worker.
- **Source:** Hours Only Setup Components.

### TT-06 A locked period stops entry, except for exempt users

- **Protects:** the lock date on the period schedule and the Time Tracking: Exempt from Lockout domain.
- **Setup:** a period that has passed its lock date. One ordinary worker and one user in a group with the exemption domain.
- **Steps:** 1. As each user, try to enter time in the locked period.
- **Expected:** the ordinary worker cannot. The exempt user can. The manual notes that schedules lock in Pacific Time, so run this well clear of the lock time or account for the offset.
- **Source:** Hours Only Setup Components.

### TT-07 A worker sees only the time entry codes they are eligible for

- **Protects:** time code group eligibility.
- **Setup:** a time code group the worker is not eligible for, and a template default code that is in none of their groups.
- **Steps:** 1. As the worker, open time entry and look at the codes offered.
- **Expected:** codes from the ineligible group are absent. The template's default code is still offered.
- **Source:** Hours Only Setup Components.

### TT-08 Auto-fill from schedule needs a work schedule calendar

- **Protects:** work schedule calendar assignment.
- **Setup:** one worker with a work schedule calendar and one without.
- **Steps:** 1. As each worker, use Auto-fill from Schedule for a week.
- **Expected:** the week fills from the schedule for the first worker. It does not for the second.
- **Source:** Hours Only Setup Components.

### TT-09 Approved time off appears on the time sheet

- **Protects:** the hand-off from Absence to Time Tracking.
- **Setup:** a worker with an approved time off request in the test week.
- **Steps:** 1. Open the worker's time entry calendar for that week. 2. Open View Details on the time off block.
- **Expected:** the time off appears on the calendar with the default calculation tag applied.
- **Source:** Overview of Time Tracking.

### TT-10 Approved time reaches payroll and is marked paid

- **Protects:** the hand-off from Time Tracking to Payroll.
- **Setup:** a worker with approved time in a period that payroll then completes.
- **Steps:** 1. Approve the time. 2. Run and complete payroll for the period. 3. Read the status of the time blocks.
- **Expected:** the worker's pay result includes the hours, and the time blocks show Paid.
- **Source:** Overview of Time Tracking.

### TT-11 Time is saved in the worker's time zone

- **Protects:** time zone handling when someone else enters time.
- **Setup:** a worker and a manager in different time zones.
- **Steps:** 1. As the manager, enter time for the worker. 2. As the worker, read the entry.
- **Expected:** the entry shows the hours in the worker's time zone, not the manager's.
- **Source:** Overview of Time Tracking.

### TT-12 A worker on leave is blocked from entering worked time, where that is configured

- **Protects:** the Time Tracking validation that blocks time entry during leave. Being on leave does not block entry by itself.
- **Setup:** a worker on a leave of absence. Note whether a validation exists for this.
- **Steps:** 1. As the worker, try to enter worked time for a day inside the leave.
- **Expected:** if the validation exists, entry is stopped. If it does not, entry is accepted, and that is a gap to raise, not a pass.
- **Source:** Leave of Absence (Absence for Administrators).
