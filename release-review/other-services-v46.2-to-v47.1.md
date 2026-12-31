# Workday web-service request schemas: v46.2 compared with v47.1

Services compared: 5. Operations in v47.1: 542. Identical requests: 509. Changed: 33. New operations: 0. Removed operations: 0. Operations with a newly required element: 0.

Requests only, not responses. Element paths are followed seven levels below the request element. This compares published schemas; it does not test what a tenant answers.

## Absence Management

16 operations in v47.1: 10 identical requests, 6 changed, 0 new, 0 removed.

| Operation | Added | Removed | Retyped | First addition | First removal | Newly required |
|---|---|---|---|---|---|---|
| Enter Time Off | 4 | 0 | 0 | Enter Time Off Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Import Request Leave of Absence Events | 4 | 0 | 0 | Request Leave of Absence Event > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Import Request Return from Leave of Absence Events | 4 | 0 | 0 | Request Return from Leave Event > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Import Time Off Request Event Batch | 4 | 0 | 0 | Enter Time Off Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Request Leave of Absence | 4 | 0 | 0 | Request Leave of Absence Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Request Return from Leave of Absence | 4 | 0 | 0 | Request Return from Leave of Absence Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |

## Time Tracking

10 operations in v47.1: 10 identical requests, 0 changed, 0 new, 0 removed.

## Benefits Administration

47 operations in v47.1: 46 identical requests, 1 changed, 0 new, 0 removed.

| Operation | Added | Removed | Retyped | First addition | First removal | Newly required |
|---|---|---|---|---|---|---|
| Put Health Care Rate | 46 | 0 | 0 | Health Care Rate Data > Health Care Rate Custom Calculated Data |  |  |

## Human Resources

322 operations in v47.1: 315 identical requests, 7 changed, 0 new, 0 removed.

| Operation | Added | Removed | Retyped | First addition | First removal | Newly required |
|---|---|---|---|---|---|---|
| Add Academic Appointment | 0 | 9 | 0 |  | Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Add Workday Account | 0 | 9 | 0 |  | Workday Account for Worker Data > Delegated Authentication Configuration Reference |  |
| Change Legal Name | 4 | 0 | 0 | Change Legal Name Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Change Personal Information | 4 | 0 | 0 | Change Personal Information Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Put Onboarding Plan | 4 | 0 | 0 | Onboarding Plan Data > Onboarding Security Category Reference |  |  |
| Put Service Center Representative Workday Account | 0 | 9 | 0 |  | Service Center Representative Workday Account Data > Workday Account Data > Delegated Authentication Configuration Reference |  |
| Update Workday Account | 0 | 9 | 0 |  | Workday Account for Worker Data > Delegated Authentication Configuration Reference |  |

## Staffing

147 operations in v47.1: 128 identical requests, 19 changed, 0 new, 0 removed.

| Operation | Added | Removed | Retyped | First addition | First removal | Newly required |
|---|---|---|---|---|---|---|
| Add Additional Job | 4 | 7 | 0 | Add Additional Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Bulk Import End Additional Job | 3 | 0 | 0 | End Additional Job Request > End Additional Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Cancel Personnel Action Request Event | 6 | 0 | 0 | Cancel Personnel Action Request Data > Personnel Action Request Data Header |  |  |
| Change Job | 4 | 0 | 0 | Change Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Change Personal Information | 4 | 0 | 0 | Change Personal Information Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Contract Contingent Worker | 0 | 9 | 0 |  | Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Correct Personnel Action Request Event | 6 | 0 | 0 | Correct Personnel Action Request Data > Personnel Action Request Data Header |  |  |
| Edit Service Dates | 4 | 0 | 0 | Edit Service Dates Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Hire Employee | 4 | 16 | 0 | Hire Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Import Add Additional Job | 3 | 3 | 0 | Add Additional Job Information HV > Add Additional Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | Add Additional Job Information HV > Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Import Change Job | 3 | 0 | 0 | Change Job Information HV > Change Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Import Contract Contingent Worker | 0 | 9 | 0 |  | Contract Contingent Worker Information HV > Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Import Hire Employee | 3 | 12 | 0 | Hire Employee Information HV > Hire Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | Hire Employee Information HV > Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference |  |
| Import Personnel Action Status Update | 4 | 0 | 0 | Personnel Action Status Update Item > Personnel Action Request Event Status Reference |  |  |
| Import Terminate Employee | 3 | 0 | 0 | Terminate Employee Information HV > Terminate Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
| Put Legal Authority | 4 | 0 | 0 | Legal Authority Data > Parameter Data > Class Report Field Reference |  |  |
| Put Nature of Action | 6 | 1 | 0 | Nature of Action Data > Legal Authorities Optional | Nature of Action Data > Don t Require Legal Authority and Remark |  |
| Put Remark | 4 | 0 | 0 | Remark Data > Parameter Data > Class Report Field Reference |  |  |
| Terminate Employee | 4 | 0 | 0 | Terminate Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference |  |  |
