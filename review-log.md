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
| Payroll Overview | PAY-06, PAY-07 | Not yet |
| Retro and Off Cycle Processing | PAY-10 to PAY-13, and part of BEN-11 | Not yet |
| Time Off Plans and Components | ABS-01, ABS-04 to ABS-10 | Not yet |
| Calculations for Time Offs | ABS-02, ABS-03 | Not yet |
| Leave of Absence | ABS-11 to ABS-14, TT-12, PAY-14, BEN-12 | Not yet |
| Overview of Time Tracking | TT-09 to TT-11, and part of TT-04 | Not yet |
| Hours Only Setup Components | TT-01 to TT-08 | Not yet |
| Open Enrollment | BEN-01 to BEN-11 | Not yet |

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
