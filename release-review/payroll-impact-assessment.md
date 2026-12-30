# Payroll web service: v46.2 to v47.1 impact assessment

What changes for an integration that moves from version 46.2 of Workday's Payroll web service to version 47.1, and what to do about it.

The figures come from [payroll-v46.2-to-v47.1.md](payroll-v46.2-to-v47.1.md), which Workday's `soap-version-compare` example produced from the two published WSDLs on 30 December 2026. This compares request schemas. It says nothing about responses or about how a tenant behaves.

## Summary

| | |
|---|---|
| Operations in v47.1 | 104 |
| Requests identical in both versions | 102 |
| Requests changed | 2 |
| Operations added or removed | 0 |
| Operations with a newly required element | 0 |

No request gained a required element, so no existing request becomes invalid by leaving something out. A request can still become invalid by sending an element that has been removed. That is the case for the two operations below.

## The requests I send

This pack has no production tenant behind it, so "what we send" is the one integration I have built: the payroll input load in [payroll-input-preload-check](https://github.com/pxbrar/payroll-input-preload-check). [sent.json](sent.json) lists every element it writes, read from requests the tool built.

| Operation | Elements in the request schema | Changed between versions | Elements I send that are affected |
|---|---|---|---|
| `Submit_Payroll_Input` | 251 | No | None |
| `Import_Payroll_Input` | 252 | No | None |

The tool's own tests agree: every request it builds validates against both versions.

## What changed

### Put_Payroll_Accounting_Options

40 element paths added and 2 removed, none retyped.

| Change | Element |
|---|---|
| Removed | Payroll Accounting Options General Data > Allocate Net Pay Liability Based on Earning Proration |
| Removed | Payroll Accounting Options General Data > Allocate Net Pay Liability Exclude Negative Result Lines |
| Added, with its children | Payroll Accounting Options Accounting Reallocation Data |
| Added, with its children | Payroll Net Pay Split Options Data |
| Added | Payroll Accounting Options Commitments Data > Calculate Obligation for Periods Overlapping Academic Periods |

- **Who is affected:** only a caller that sends this operation with either removed element. A request that still carries one is not valid against v47.1.
- **My reading:** two net pay liability settings left the general options in the same version that a net pay split structure arrived. That suggests the settings moved, but the schema does not say so. Confirm it in Workday's release notes before relying on it.
- **Check:** search every integration and EIB template that loads payroll accounting options for the two removed element names.

### Put_Payroll_Deduction_Recipient

5 element paths added and 4 removed, none retyped. All of it is inside Payroll Third-Party Payment Configuration Data.

| Change | Element |
|---|---|
| Removed, with its children | Deduction Reference |
| Added, with its children | Pay Component Reference |
| Added | Enable Salary Sacrifice |

- **Who is affected:** only a caller that sends third-party payment configuration with a deduction reference.
- **My reading:** the reference appears to have widened from a deduction to any pay component. Again, the schema shows the change and not the reason.
- **Check:** search integrations that maintain deduction recipients for `Deduction_Reference` inside the third-party payment configuration. Any that send it need `Pay_Component_Reference` instead before they move to v47.1.

## Decision log

"Adopt" means move the integration to v47.1 now. "Defer" means stay on v46.2 until a named change is made. I reviewed the four recommendations on 30 December 2026 and accepted each one.

| # | Item | Recommendation | Reason | Decision |
|---|---|---|---|---|
| 1 | Payroll input load (`Submit_Payroll_Input`, `Import_Payroll_Input`) | Adopt | Request schema identical in both versions, nothing sent is affected, and built requests validate against both | Adopt |
| 2 | `Put_Payroll_Accounting_Options` | No action | Not sent by anything in scope. Listed so the two removed elements are searched for before any future use | No action |
| 3 | `Put_Payroll_Deduction_Recipient` | No action | Not sent by anything in scope. A future integration must use the pay component reference | No action |
| 4 | Regression before adopting item 1 | Run PAY-04 in a tenant on the new version | A schema match does not prove the load behaves the same | Accepted. PAY-04 is not run yet, so item 1 is adopted on the schema evidence only |
