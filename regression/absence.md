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
- **Setup:** an accrual that uses a lookup calculation keyed on years of service as of the period end date. Two workers, one just below a tier boundary and one just above.
- **Steps:** 1. Process a period. 2. Read the accrual each worker received. 3. Repeat for the period in which the first worker's service reaches the boundary.
- **Expected:** each worker receives the amount for their tier. The first worker moves to the higher amount in the period whose end date falls on or after the boundary.
- **Source:** Calculations for Time Offs.

### ABS-03 Mid-period hire is prorated by calendar days

- **Protects:** the delivered prorata calculation.
- **Setup:** a plan whose accrual uses a delivered prorata calculation. Hire a worker halfway through a period.
- **Steps:** 1. Complete the hire. 2. Process the period. 3. Read the accrual.
- **Expected:** the accrual is prorated on calendar days, not work days. The manual's own example is a hire on 16 June in a June period, which resolves to 0.5.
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
- **Setup:** a balance-tracked plan with that validation set to 0.
- **Steps:** 1. As the worker, request more time off than the balance holds.
- **Expected:** the request is stopped by the validation. The manual notes this validation applies only to plans that track balances, so confirm the plan does.
- **Source:** Time Off Plans and Components.

### ABS-07 Carryover limit applies on the carryover date

- **Protects:** the carryover limit and when it is applied.
- **Setup:** a plan with a carryover limit of <n>. A worker whose balance at the end of the balance period is above the limit.
- **Steps:** 1. Process through the carryover date. 2. Read the balance detail. 3. Run Carryover Balances for Organization (by Worker).
- **Expected:** only the limit is carried over. The amount above it shows as Carryover Forfeited. Carryover is applied before any accrual on the same day.
- **Source:** Time Off Plans and Components.

### ABS-08 Carried-over time expires, with a forfeiture adjustment when configured

- **Protects:** carryover expiry and the forfeiture adjustment that pays out expiring time.
- **Setup:** a plan whose carryover expires after <n> months. On the time off, Enable for Forfeiture Adjustment is selected with the type Expiring Accruals. A worker with carried-over time they do not use.
- **Steps:** 1. Process through the expiry date. 2. Read the balance. 3. Run Time off Forfeiture Adjustments for Workers.
- **Expected:** the unused carried-over units are gone from the balance on the expiry date, and a forfeiture adjustment for that worker appears on the report with that date.
- **Source:** Time Off Plans and Components.

### ABS-09 A second request for the same date is stopped

- **Protects:** the Multiple Time Off Requests Not Allowed for Same Date validation.
- **Setup:** a time off with that validation. A worker with an existing request for a date.
- **Steps:** 1. As the worker, request the same time off for the same date again.
- **Expected:** the second request is stopped.
- **Source:** Time Off Plans and Components.

### ABS-10 A job change adjusts the accrual

- **Protects:** the Automated Accrual Adjustment step in Change Job, and proration on a job change.
- **Setup:** a plan with proration by as-of date on a job change. A worker on that plan.
- **Steps:** 1. Run Change Job for the worker with a change to their scheduled hours, effective mid-period. 2. Check the business process history for the accrual adjustment step. 3. Process the period and read the accrual.
- **Expected:** the Automated Accrual Adjustment step runs as part of Change Job, and the accrual for the period reflects the change from its effective date.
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
- **Setup:** a leave type with both flags set, and the accrual exclusion they depend on. A worker placed on that leave across a full period.
- **Steps:** 1. Process the time off period and read the accrual. 2. Run a pay calculation for the period and read the worker's result.
- **Expected:** no time off accrual for the period on leave. Regular payroll processing stops for the worker, apart from any earnings or deductions a run category is configured to keep.
- **Source:** Leave of Absence.

### ABS-14 Intermittent time off reduces both balances

- **Protects:** the link between a time off and a leave type.
- **Setup:** a time off linked to a leave type that tracks a balance. A worker with a balance on both.
- **Steps:** 1. Record intermittent time off under the leave. 2. Read the time off plan balance and the leave balance. 3. Repeat with enough time off to use up the leave balance while the time off plan still has a balance.
- **Expected:** both balances go down. In step 3 the leave validation fails even though the time off plan has a balance, because the two are evaluated separately.
- **Source:** Leave of Absence.
