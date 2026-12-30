# Workday web-service request schemas: v46.2 compared with v47.1

Services compared: 1. Operations in v47.1: 104. Identical requests: 102. Changed: 2. New operations: 0. Removed operations: 0. Operations with a newly required element: 0.

Requests only, not responses. Element paths are followed seven levels below the request element. This compares published schemas; it does not test what a tenant answers.

## The requests you send

- **Import Payroll Input** (Payroll): nothing you send is affected
- **Submit Payroll Input** (Payroll): nothing you send is affected

## Payroll

104 operations in v47.1: 102 identical requests, 2 changed, 0 new, 0 removed.

| Operation | Added | Removed | Retyped | First addition | First removal | Newly required |
|---|---|---|---|---|---|---|
| Put Payroll Accounting Options | 40 | 2 | 0 | Payroll Accounting Options Data > Payroll Accounting Options Accounting Reallocation Data | Payroll Accounting Options Data > Payroll Accounting Options General Data > Allocate Net Pay Liability Based on Earning Proration |  |
| Put Payroll Deduction Recipient | 5 | 4 | 0 | Payroll Deduction Recipient Data > Deduction Recipient Snapshot Data > Payroll Third-Party Payment Configuration Data > Enable Salary Sacrifice | Payroll Deduction Recipient Data > Deduction Recipient Snapshot Data > Payroll Third-Party Payment Configuration Data > Deduction Reference |  |
