# Absence regression scripts

Fourteen scripts for time off plans and leave of absence. Each one protects a behaviour that a release or a configuration change could alter without anyone noticing until a balance is wrong.

Status of every script: **not run**. Review status is tracked in the [README](../README.md).

Sources are chapters of Workday's Absence for Administrators course manual, listed in [sources.md](../sources.md). Values in angle brackets come from your own configuration.

## Time off plans

### ABS-01 Accrual is added at the configured point in the period

- **Protects:** the accrual frequency method on the plan.
- **Setup:** two balance-tracked plans, one set to Start of Period and one to End of Period, each with one eligible worker who takes time off in the test period.
- **Steps:** 1. Note each worker's balance before the period. 2. Record the time off. 3. Let the period process. 4. Read each balance and its detail.
- **Expected:** on the Start of Period plan the accrual is added before the time off is subtracted. On the End of Period plan it is added after.
- **Source:** Time Off Plans and Components.

### ABS-02 Tenure-based accrual returns the right tier

- **Protects:** the lookup calculation behind a length-of-service accrual.
- **Setup:** an accrual that uses a lookup calculation keyed on years of service. Note the date the calculation measures service as of, because the manual shows both: its lookup example uses the first day of the period, and its lookup table example uses a calculation as of the period end date. Two workers, one just below a tier boundary and one just above.
- **Steps:** 1. Process a period. 2. Read the accrual each worker received. 3. Repeat for the period in which the first worker's service reaches the boundary.
- **Expected:** each worker receives the amount for their tier. The first worker moves to the higher amount in the first period where their service, measured as of the configured date, has reached the boundary.
- **Source:** Calculations for Time Offs.

### ABS-03 Mid-period hire is prorated by calendar days

- **Protects:** the delivered calculation Prorata: Prorata Percent if Hire Date Mid-Period (based on Calendar Days).
- **Setup:** a plan whose accrual uses that calculation. Hire a worker halfway through a period.
- **Steps:** 1. Complete the hire. 2. Process the period. 3. Read the accrual.
- **Expected:** the accrual is prorated on calendar days. The manual's own example is a hire on 16 June in a June period, which resolves to 0.5. Of the matching hire-or-termination calculation, the manual says it counts straight calendar days and not actual work days.
- **Source:** Calculations for Time Offs.

### ABS-04 Upper limit forfeits the excess

- **Protects:** the plan's upper limit.
- **Setup:** a worker whose balance is within one accrual of the upper limit.
- **Steps:** 1. Process the period. 2. Read the balance and its detail.
- **Expected:** the balance stops at the limit. The part of the accrual above it is removed and shown as forfeited.
- **Source:** Time Off Plans and Components.

### ABS-05 Lower limit splits a request into paid and unpaid

- **Protects:** the plan's lower limit.
- **Setup:** plan A with a lower limit of 0. Plan B with a negative lower limit of <n> hours. One worker on each, with a small balance.
- **Steps:** 1. For each worker, request more time off than the balance holds. 2. Read how the request is split.
- **Expected:** on plan A, units down to a zero balance are paid and the rest are unpaid. On plan B, paid time continues below zero until the balance reaches the negative limit.
- **Source:** Time Off Plans and Components.

### ABS-06 Validation blocks unpaid time off

- **Protects:** the Maximum Unpaid Time Off Units Allowed validation.
- **Setup:** a balance-tracked plan whose time off has that validation set to 0, and set to stop the request rather than warn.
- **Steps:** 1. As the worker, request more time off than the balance holds.
- **Expected:** the request is stopped by the validation. The manual notes this validation applies only to plans that track balances, so confirm the plan does.
- **Source:** Time Off Plans and Components.

### ABS-07 Carryover limit applies on the carryover date

- **Protects:** the carryover limit and when it is applied.
- **Setup:** a plan with a carryover limit of <n>. A worker whose balance at the end of the balance period is above the limit.
- **Steps:** 1. Process through the carryover date. 2. Read the balance detail. 3. Run Carryover Balances for Organization (by Worker).
- **Expected:** only the limit is carried over. The amount above it shows as Carryover Forfeited. Carryover is applied before any accrual on the same day.
- **Source:** Time Off Plans and Components.

### ABS-08 Carried-over time expires, and expiring accruals get a forfeiture adjustment when configured

- **Protects:** carryover expiry, accrual expiry, and the forfeiture adjustment for expiring accruals.
- **Setup:** worker A is on a plan whose carryover expires after <n> months, with carried-over time they do not use. Worker B has unused time from an accrual that has an expiration set, on a plan whose time off has Enable for Forfeiture Adjustment selected with the Forfeiture Type Expiring Accruals.
- **Steps:** 1. Process through each expiry date. 2. Read both balances. 3. Run Time off Forfeiture Adjustments for Workers.
- **Expected:** worker A's unused carried-over units are gone from the balance once the carryover has expired. Worker B has a forfeiture adjustment on the report, effective on the accrual expiration date. The manual ties that adjustment to expiring accruals. It does not say expired carryover produces one, so record what the report shows for worker A.
- **Source:** Time Off Plans and Components.

### ABS-09 A second request for the same date is stopped

- **Protects:** the Multiple Time Off Requests Not Allowed for Same Date validation.
- **Setup:** a time off with that validation, set to stop the request rather than warn. A worker with an existing request for a date.
- **Steps:** 1. As the worker, request the same time off for the same date again.
- **Expected:** the second request is stopped.
- **Source:** Time Off Plans and Components.

### ABS-10 A job change adjusts the accrual

- **Protects:** the Automated Accrual Adjustment step on Change Job, and proration of an accrual when a job change alters the worker's eligibility.
- **Setup:** an accrual with the option Based on as of Date, on a plan the worker is in. The Change Job business process includes the Automated Accrual Adjustment step. A job change is planned for the worker that changes their eligibility for that accrual, effective mid-period.
- **Steps:** 1. Run Change Job for the worker. 2. Check the business process history for the Automated Accrual Adjustment step. 3. Process the period and read the accrual.
- **Expected:** the Automated Accrual Adjustment step runs as part of Change Job, and the accrual for the period is prorated from the as-of date of the job change. If the accrual has a rounding definition, the manual says it is applied in that step.
- **Source:** Time Off Plans and Components.

## Leave of absence

### ABS-11 A leave validation is a hard stop or a warning, as configured

- **Protects:** the Do Not Allow Request setting on a leave type validation.
- **Setup:** two leave types with the same validation. On one, Do Not Allow Request is selected. On the other it is cleared.
- **Steps:** 1. As a worker, submit a request on each leave type that breaks the validation.
- **Expected:** with the setting selected, the worker has to correct or cancel the request. With it cleared, the worker sees a warning and the request goes to the approver, who can accept or deny it.
- **Source:** Leave of Absence.

### ABS-12 A leave type is offered only to eligible workers

- **Protects:** leave type eligibility, which is checked on the first day of leave.
- **Setup:** a leave type with Additional Criteria. One worker who meets them on the first day of the requested leave and one who does not.
- **Steps:** 1. As each worker, open the leave request and look at the leave types offered.
- **Expected:** the leave type appears for the first worker only.
- **Source:** Leave of Absence.

### ABS-13 A leave stops what its effect flags say it stops

- **Protects:** the Payroll Effect and Absence Accrual Effect flags on a leave type. This is the cross-module script most worth running after a release.
- **Setup:** a leave type with both flags set, and time off eligibility criteria that exclude a worker on such a leave from accruing. A worker placed on that leave across a full period.
- **Steps:** 1. Process the time off period and read the accrual. 2. Run a pay calculation for the period and read the worker's result.
- **Expected:** no time off accrual for the period on leave. Regular payroll processing stops for the worker, apart from any earnings or deductions a run category is configured to keep.
- **Source:** Leave of Absence.

### ABS-14 Intermittent time off reduces both balances

- **Protects:** the link between a time off and a leave type.
- **Setup:** a time off selected as an intermittent time off on a leave type that tracks a balance. The leave type has a validation that checks for a sufficient balance. A worker with a balance on both.
- **Steps:** 1. Record intermittent time off under the leave. 2. Read the time off plan balance and the leave balance. 3. Repeat with enough time off to use up the leave balance while the time off plan still has a balance.
- **Expected:** both balances go down. In step 3 the leave validation fails even though the time off plan has a balance, because the two are evaluated separately.
- **Source:** Leave of Absence.
