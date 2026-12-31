# Payroll regression scripts

Fourteen scripts for payroll input, calculation, completion, retro and off-cycle processing.

Status of every script: **not run**. Review status is tracked in the [README](../README.md).

Sources are chapters of Workday's Payroll for Administrators course manual, listed in [sources.md](../sources.md). Values in angle brackets come from your own configuration.

## Payroll input

### PAY-01 A one-time input is processed in the right subperiod

- **Protects:** one-time payroll input, which needs a start date and an end date.
- **Setup:** a worker in an open period that has not been calculated.
- **Steps:** 1. Add a one-time input with Add Payroll Input by Worker. 2. Read the worker's calculation status. 3. Run Pay Calculation. 4. Read the pay result.
- **Expected:** the status is Not Yet Started before calculation. The input is processed in the subperiod that includes its end date.
- **Source:** Payroll Input.

### PAY-02 An ongoing input continues, and a mid-period change is prorated

- **Protects:** ongoing payroll input, which needs only a start date.
- **Setup:** a worker with an ongoing input for a deduction.
- **Steps:** 1. Calculate two consecutive periods. 2. Change the ongoing amount effective mid-period. 3. Calculate that period.
- **Expected:** the input applies in both periods without being re-entered. The changed period is prorated.
- **Source:** Payroll Input.

### PAY-03 Adjustment adds to a payment and override replaces it

- **Protects:** the difference between Adjustment and Override.
- **Setup:** a worker with a pay component that already produces an amount.
- **Steps:** 1. Add an input as an adjustment and calculate. 2. Remove it, add the same amount as an override and calculate. 3. With an ongoing or one-time override already in place from payroll input, add a second override for the same pay component and calculate.
- **Expected:** the adjustment adds to or subtracts from the payment, and each adjustment entry is resolved separately. The override overwrites the payment. In step 3, the manual says the second override adds to the amount instead of replacing it, and that an adjustment is the option to use there. This is the case to watch.
- **Source:** Payroll Input.

### PAY-04 A bulk load of payroll input arrives complete

- **Protects:** the EIB load that uses the Import Payroll Input web service.
- **Setup:** an inbound EIB for Import Payroll Input. A file of <n> inputs under one batch ID, already checked with [payroll-input-preload-check](https://github.com/pxbrar/payroll-input-preload-check).
- **Steps:** 1. Upload the file with Launch / Schedule Integration. 2. Count the inputs that exist for the batch ID. 3. Calculate, then run Payroll Input Not Processed.
- **Expected:** <n> inputs exist for the batch. After calculation, none of them is on the Payroll Input Not Processed report.
- **Source:** Payroll Input. The request elements this load sends are unchanged between v46.2 and v47.1: see [release-review](../release-review/payroll-impact-assessment.md).

## Calculation and completion

### PAY-05 Input added after calculation flags the worker for recalculation

- **Protects:** calculation statuses.
- **Setup:** a worker whose pay for the open period has been calculated.
- **Steps:** 1. Add a payroll input. 2. Read the status. 3. Run Pay Calculation. 4. Read the result.
- **Expected:** the status changes to Requires ReCalculation, and after calculation the result includes the input.
- **Source:** Payroll Input.

### PAY-06 A pay component change needs a calculation based on result status

- **Protects:** the choice of pay calculation option. Smart Calculation does not pick up pay component configuration changes.
- **Setup:** a calculated period. A change to a pay component's configuration.
- **Steps:** 1. Run Pay Calculation with Smart Calculation and read a result that uses the component. 2. Run it again with Based on Result Status, selecting the status those results are in, and read the same result.
- **Expected:** the result is unchanged after step 1 and reflects the new configuration after step 2.
- **Source:** Payroll Overview.

### PAY-07 Payroll does not complete results that are not ready

- **Protects:** the completion step.
- **Setup:** a pay run with at least one result in each of Requires ReCalculation, On Hold and In Error.
- **Steps:** 1. Run Pay Complete. 2. Read the status of those results and of the rest.
- **Expected:** results in Requires ReCalculation, Pending Completion, On Hold or In Error do not complete. Results that are In Progress do.
- **Source:** Payroll Overview.

### PAY-08 The payroll audit runs and its exceptions are explained

- **Protects:** the audit rules, which are configuration and can stop matching after a change.
- **Setup:** a calculated period.
- **Steps:** 1. Run Payroll Audit. 2. Open Payroll Audit Exceptions.
- **Expected:** the audit completes. Every exception listed has an explanation recorded, and a control worker set up to break a rule appears on the report.
- **Source:** Payroll Input.

### PAY-09 Accounting entries are produced without errors

- **Protects:** payroll accounting.
- **Setup:** a calculated on-cycle period.
- **Steps:** 1. Open Payroll Accounting by Period/Pay Group. 2. Open Fix Operational Journals with Errors.
- **Expected:** entries exist for the period, and no journals are listed with errors. Run Pay Accounting regenerates entries if needed and does not recalculate payroll.
- **Source:** Payroll Input.

## Retro and off-cycle

### PAY-10 A supported retro event is calculated and carried forward

- **Protects:** retro processing for supported events: a compensation change, benefit election deductions and payroll input.
- **Setup:** a worker with a compensation change effective in a completed period, on or after their No Retro Processing Prior To date. The worker has no unsupported event in that window, because the manual says a supported and an unsupported transaction processed together leave the retro unprocessed.
- **Steps:** 1. Start the Run Retro Pay Calculation task. 2. Open the Retro Calculation Processing Report and read the worker's retro status and differences. 3. Complete the retro with Run Retro Pay Complete. 4. Calculate the next regular period.
- **Expected:** the worker's retro status is Supported Retro to process, with a difference for the completed period. After completion the difference is in the next regular pay result.
- **Source:** Retro and Off Cycle Processing.

### PAY-11 An unsupported retro event is flagged, not calculated

- **Protects:** the handling of unsupported events, such as a tax authority change.
- **Setup:** a worker with a tax authority change effective in a completed period.
- **Steps:** 1. Start the Run Retro Pay Calculation task. 2. Read the worker's retro status on the Retro Calculation Processing Report.
- **Expected:** the worker's retro status is Cannot Process Retro - has unsupported retro events, and no difference is calculated. A manual adjustment is then needed.
- **Source:** Retro and Off Cycle Processing.

### PAY-12 Off-cycle payments are completed before the on-cycle run

- **Protects:** the processing sequence Workday enforces: manual payments, then reversals, then on-demand calculations, then on-cycle.
- **Setup:** an open period with one on-demand additional payment pending for a worker.
- **Steps:** 1. Calculate and complete the on-demand payment. 2. Recalculate the worker's on-cycle pay. 3. Read the worker's on-cycle result.
- **Expected:** the on-demand payment completes first. The manual says the current payroll has to be recalculated for a worker affected by an off-cycle transaction. After that, the on-cycle result takes the payment into account.
- **Source:** Retro and Off Cycle Processing.

### PAY-13 A reversal nets a completed result to zero

- **Protects:** reversals, which apply only to completed results.
- **Setup:** one completed pay result and one in-progress result.
- **Steps:** 1. Reverse the completed result. 2. Try to reverse the in-progress result.
- **Expected:** the completed result and its reversal net to zero. The in-progress result cannot be reversed.
- **Source:** Retro and Off Cycle Processing.

### PAY-14 A worker on a leave with a payroll effect is not paid regular pay

- **Protects:** the hand-off from Absence to Payroll. Same behaviour as ABS-13, checked from the payroll side.
- **Setup:** a worker on a leave type with Payroll Effect set, across a full pay period.
- **Steps:** 1. Calculate the period. 2. Read the worker's result.
- **Expected:** regular payroll processing has stopped for the worker, apart from components a run category is configured to keep.
- **Source:** Leave of Absence (Absence for Administrators).
