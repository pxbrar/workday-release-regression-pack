# Every changed branch: v46.2 compared with v47.1

Written by `list_changes.py`, which calls the functions in Workday's `wws_compare.py` and adds no comparison of its own. A branch is named by its highest element; its children are not listed. Paths are followed 7 levels below the request element, as in the report.

"Required once its parent is sent" is read from the newer schema: the element has no `minOccurs="0"` and is not one of several alternatives, or the attribute has `use="required"`.

## Absence Management

### Enter Time Off

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Enter Time Off Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Import Request Leave of Absence Events

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Request Leave of Absence Event > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Import Request Return from Leave of Absence Events

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Request Return from Leave Event > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Import Time Off Request Event Batch

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Enter Time Off Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Request Leave of Absence

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Request Leave of Absence Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Request Return from Leave of Absence

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Request Return from Leave of Absence Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

## Benefits Administration

### Put Health Care Rate

46 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Health Care Rate Data > Health Care Rate Custom Calculated Data | No |

## Human Resources

### Add Academic Appointment

0 paths added, 9 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Removed | Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Exempt from Delegated Authentication | |

### Add Workday Account

0 paths added, 9 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Removed | Workday Account for Worker Data > Delegated Authentication Configuration Reference | |
| Removed | Workday Account for Worker Data > Delegated Authentication Integration System Reference | |
| Removed | Workday Account for Worker Data > Exempt from Delegated Authentication | |

### Change Legal Name

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Change Legal Name Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Change Personal Information

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Change Personal Information Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Put Onboarding Plan

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Onboarding Plan Data > Onboarding Security Category Reference | No |

### Put Service Center Representative Workday Account

0 paths added, 9 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Removed | Service Center Representative Workday Account Data > Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Service Center Representative Workday Account Data > Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Service Center Representative Workday Account Data > Workday Account Data > Exempt from Delegated Authentication | |

### Update Workday Account

0 paths added, 9 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Removed | Workday Account for Worker Data > Delegated Authentication Configuration Reference | |
| Removed | Workday Account for Worker Data > Delegated Authentication Integration System Reference | |
| Removed | Workday Account for Worker Data > Exempt from Delegated Authentication | |

## Staffing

### Add Additional Job

4 paths added, 7 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Add Additional Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |
| Removed | Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Exempt from Delegated Authentication | |

### Bulk Import End Additional Job

3 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | End Additional Job Request > End Additional Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Cancel Personnel Action Request Event

6 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Cancel Personnel Action Request Data > Personnel Action Request Data Header | No |

### Change Job

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Change Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Change Personal Information

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Change Personal Information Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Contract Contingent Worker

0 paths added, 9 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Removed | Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Exempt from Delegated Authentication | |

### Correct Personnel Action Request Event

6 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Correct Personnel Action Request Data > Personnel Action Request Data Header | No |

### Edit Service Dates

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Edit Service Dates Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Hire Employee

4 paths added, 16 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Hire Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |
| Removed | Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Exempt from Delegated Authentication | |
| Removed | Hire Employee Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Hire Employee Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Hire Employee Data > Create Workday Account Sub Process > Create Workday Account Data > Exempt from Delegated Authentication | |

### Import Add Additional Job

3 paths added, 3 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Add Additional Job Information HV > Add Additional Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |
| Removed | Add Additional Job Information HV > Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Add Additional Job Information HV > Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Add Additional Job Information HV > Add Additional Job Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Exempt from Delegated Authentication | |

### Import Change Job

3 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Change Job Information HV > Change Job Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Import Contract Contingent Worker

0 paths added, 9 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Removed | Contract Contingent Worker Information HV > Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Contract Contingent Worker Information HV > Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Contract Contingent Worker Information HV > Contract Contingent Worker Data > Create Workday Account Sub Process > Create Workday Account Data > Exempt from Delegated Authentication | |

### Import Hire Employee

3 paths added, 12 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Hire Employee Information HV > Hire Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |
| Removed | Hire Employee Information HV > Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Hire Employee Information HV > Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Hire Employee Information HV > Hire Employee Data > Add Academic Appointment Sub Process > Add Academic Appointment Data > Create Workday Account Sub Business Process for Academic Affiliate > Create Workday Account Data > Exempt from Delegated Authentication | |
| Removed | Hire Employee Information HV > Hire Employee Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Configuration Reference | |
| Removed | Hire Employee Information HV > Hire Employee Data > Create Workday Account Sub Process > Create Workday Account Data > Delegated Authentication Integration System Reference | |
| Removed | Hire Employee Information HV > Hire Employee Data > Create Workday Account Sub Process > Create Workday Account Data > Exempt from Delegated Authentication | |

### Import Personnel Action Status Update

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Personnel Action Status Update Item > Personnel Action Request Event Status Reference | No |

### Import Terminate Employee

3 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Terminate Employee Information HV > Terminate Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |

### Put Legal Authority

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Legal Authority Data > Parameter Data > Class Report Field Reference | No |

### Put Nature of Action

6 paths added, 1 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Nature of Action Data > Legal Authorities Optional | No |
| Added | Nature of Action Data > Parameter Data > Class Report Field Reference | No |
| Added | Nature of Action Data > Remarks Optional | No |
| Removed | Nature of Action Data > Don t Require Legal Authority and Remark | |

### Put Remark

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Remark Data > Parameter Data > Class Report Field Reference | No |

### Terminate Employee

4 paths added, 0 removed, 0 retyped.

| Change | Branch | Required once its parent is sent |
|---|---|---|
| Added | Terminate Employee Data > Personnel Action Request Sub Process > Personnel Action Request Data > Personnel Action Request Data Header > Personnel Action Assignment Type Reference | No |
