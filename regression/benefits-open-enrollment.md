# Benefits and Open Enrollment regression scripts

Twelve scripts. The first is a readiness checklist to complete before Open Enrollment is initiated. The rest follow one enrollment from initiation to the first payroll of the new plan year.

Status of every script: **not run**. Review status is tracked in the [README](../README.md).

Sources are chapters of Workday's Benefits for Administrators course manual, listed in [sources.md](../sources.md). Values in angle brackets come from your own configuration.

## Readiness

### BEN-01 Open Enrollment setup is complete before initiation

- **Protects:** the setup an Open Enrollment event depends on. A gap here shows up as missing elections weeks later.
- **Setup:** the configuration intended for the new plan year.
- **Steps:** confirm each of the following and record who confirmed it.
  1. An Open Enrollment event type exists for every benefit group being processed. Groups can share one event type or use different ones.
  2. The benefit plan year definition is based on when the current plan year ends, and includes every coverage type and plan on offer.
  3. Enrollment event rules set the coverage begin date, the changes allowed for each coverage type, and the defaults.
  4. Benefit group membership, which comes from eligibility rules, returns the expected workers.
  5. Plans and their rates are updated for the new year, and cross-plan dependencies are reviewed for any new plan.
  6. Payroll period schedules for the new year are loaded. They set the pay periods used for FSA and HSA.
- **Expected:** all six confirmed.
- **Source:** Open Enrollment.

## Running the event

### BEN-02 Initiation creates an event for every member of the group

- **Protects:** Initiate Open Enrollment.
- **Setup:** BEN-01 complete. A benefit group with a known number of members.
- **Steps:** 1. Run Initiate Open Enrollment for the group and its event type, with an Open Until date and an Event Date. 2. Open the Open Enrollment Status Report.
- **Expected:** the report shows one event per member. The plan year definitions on the events follow from the Event Date.
- **Source:** Open Enrollment.

### BEN-03 A worker can elect, save, submit and change until the event closes

- **Protects:** the Change Benefits for Open Enrollment business process from the worker's side.
- **Setup:** a worker with an open event, where Open Enrollment is configured to let employees enter their own elections.
- **Steps:** 1. Open the event from the inbox and choose elections. 2. Save for later. 3. Return and submit. 4. Use Change Open Enrollment to alter one election and submit again.
- **Expected:** each step is accepted, and the status report shows the worker as submitted with the latest elections.
- **Source:** Open Enrollment.

### BEN-04 A reminder reaches workers who have not submitted

- **Protects:** Send Reminder Emails.
- **Setup:** an open event with at least one worker who has submitted and one who has not.
- **Steps:** 1. Run Send Reminder Emails for the event statuses that mean a worker has not submitted. 2. Check which of the two received it.
- **Expected:** the worker who has not submitted receives the reminder, and the worker who has submitted does not.
- **Source:** Open Enrollment.

### BEN-05 A worker hired during Open Enrollment gets an event

- **Protects:** coordination between the hire and Open Enrollment.
- **Setup:** an Open Enrollment event that has already been initiated.
- **Steps:** 1. Hire a worker who is eligible for the benefit group and complete the hire. 2. Run Eligible Workers with no Open Enrollment.
- **Expected:** an Open Enrollment event is created for the worker when the hire closes, and the report does not list them.
- **Source:** Open Enrollment.

### BEN-06 A termination before the event date cancels the worker's event

- **Protects:** coordination between Terminate Employee and Open Enrollment, where Terminate Employee is linked to a benefit event.
- **Setup:** a worker with an open event. Terminate them with a date before the Open Enrollment event date.
- **Steps:** 1. Complete the termination. 2. Read the worker's benefit events.
- **Expected:** the worker's benefits are terminated, and their Open Enrollment event is reprocessed and cancelled because they are no longer eligible.
- **Source:** Open Enrollment.

## Closing and finalizing

### BEN-07 A worker who does not submit gets the configured default

- **Protects:** the enrollment event rule and default rule for workers who take no action.
- **Setup:** two workers with open events and existing elections. One has saved changes without submitting. One has done nothing.
- **Steps:** 1. Close the event. 2. Read both workers' elections and event status.
- **Expected:** the unsubmitted changes are ignored. Each worker's current elections are waived or continued as the rules are configured. Each event shows a closed status. The manual names Closed with Changes and Closed with No Changes without saying which applies to unsubmitted changes, so record it.
- **Source:** Open Enrollment.

### BEN-08 Closing stops worker changes but not administrator changes

- **Protects:** Close Open Enrollment. The event does not close by itself on its closing date. It is closed manually or by a schedule.
- **Setup:** an open event.
- **Steps:** 1. Close it from the status report. 2. As a worker, look for the enrollment task and the Enroll in Benefits button. 3. As the benefits administrator, edit one worker's enrollment.
- **Expected:** the worker can no longer change elections. The administrator still can, until the event is finalized.
- **Source:** Open Enrollment.

### BEN-09 Finalizing activates the elections

- **Protects:** Finalize Open Enrollment, which has to be run unless Finalize Events After Closing was selected when the close was scheduled.
- **Setup:** a closed event.
- **Steps:** 1. Run Finalize Open Enrollment. 2. Read a worker's elections as of the Event Date with View Benefit Statement. 3. Open the worker's enrollment from the Open Enrollment Status Report and read which button is offered.
- **Expected:** the elections are active from the Event Date. The Correct button is offered in place of Change Elections, because a change after finalizing is a correction.
- **Source:** Open Enrollment.

### BEN-10 A reopened event keeps the worker's earlier elections

- **Protects:** Reopen Open Enrollment, where the event type has it enabled.
- **Setup:** a worker whose event is closed or finalized, on an event type with Enable Reopen of Open Enrollment Event selected, inside the Days in Reopen Period.
- **Steps:** 1. Reopen the worker's Open Enrollment. 2. Read the new event.
- **Expected:** the earlier event is rescinded and a new one is created that starts from the worker's earlier elections.
- **Source:** Open Enrollment.

## After the event

### BEN-11 New elections reach the first payroll of the plan year

- **Protects:** the hand-off from Benefits to Payroll.
- **Setup:** a finalized event. A worker whose election changed.
- **Steps:** 1. Calculate the first pay period of the new plan year. 2. Read the worker's benefit deductions.
- **Expected:** the deductions match the new elections. If an election is corrected after the period completes, the change is a supported retro event and is picked up by the retro calculation.
- **Source:** Open Enrollment; Payroll Overview and Retro and Off Cycle Processing (Payroll for Administrators).

### BEN-12 A leave with a benefit effect is followed by a benefit change

- **Protects:** the hand-off from Absence to Benefits.
- **Setup:** a leave type with Benefit Effect set. A worker placed on that leave.
- **Steps:** 1. Complete the leave request. 2. Read the worker's benefit elections. 3. Report a life event for the worker and update the elections through it. 4. Read the elections again.
- **Expected:** the elections after step 4 reflect the update. The manual says a leave with this effect might require a change to the worker's benefits, and that the change is made by reporting a life event. It does not describe an automatic change, so record whether anything had changed at step 2.
- **Source:** Leave of Absence (Absence for Administrators).
