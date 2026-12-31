# Workday release regression pack

What I would run before accepting a Workday release in the modules I look after: a check on whether the web service requests my integrations send have changed, and 52 regression scripts for Absence, Time Tracking, Payroll and Benefits, including Open Enrollment.

Nothing here has been executed in a tenant. The scripts are a plan, drafted from Workday's public administrator manuals and not yet reviewed line by line. The status tables below say exactly how far each part has got.

## What is here

| Part | What it is |
|---|---|
| [release-review/](release-review/) | A comparison of Workday's Payroll web service between versions 46.2 and 47.1, an impact assessment and a decision log |
| [regression/absence.md](regression/absence.md) | 14 scripts: accruals, limits, carryover, validations, leave of absence |
| [regression/time-tracking.md](regression/time-tracking.md) | 12 scripts: tagging, overtime, approval, period lock, eligibility |
| [regression/payroll.md](regression/payroll.md) | 14 scripts: payroll input, calculation, completion, retro, off-cycle |
| [regression/benefits-open-enrollment.md](regression/benefits-open-enrollment.md) | 12 scripts: a readiness checklist, then one enrollment from initiation to the first payroll |
| [sources.md](sources.md) | The manual chapter each script was drafted from |
| [review-checklist.md](review-checklist.md) | The claim each script rests on, grouped by chapter, for reviewing the scripts against the manuals |

## How the scripts are written

Each script has the same five parts:

- **Protects:** the behaviour that would be wrong if the script failed.
- **Setup:** the configuration and workers it needs. Values in angle brackets come from the tenant under test.
- **Steps** and **Expected:** what to do and what should happen.
- **Source:** the manual chapter the expectation comes from.

Eight of the scripts check a hand-off between modules, because that is where a release most often breaks something nobody was testing: leave to payroll (ABS-13, PAY-14), leave to benefits (BEN-12), leave to time entry (TT-12), time off to the time sheet (TT-09), time to payroll (TT-10), benefits to payroll (BEN-11) and a job change to accruals (ABS-10).

## How I would use it

1. **When a release is announced:** run the release review for every service an integration uses, and record a decision for each change.
2. **When the new release is available in a non-production tenant:** run the scripts there. Record a result, the date and the tenant on each one.
3. **Before the release reaches production:** every script is passed, or failed with a decision recorded against it.

## Status

### Release review

| Service | Compared | Result |
|---|---|---|
| Payroll | Yes, 30 December 2026 | 104 operations: 102 identical, 2 changed, none added, removed or newly required. Nothing my payroll input load sends is affected |
| Absence Management, Time Tracking, Benefits Administration, Human Resources, Staffing | Not yet | The command is in [release-review/README.md](release-review/README.md) |

The four decisions in the [decision log](release-review/payroll-impact-assessment.md#decision-log) were made on 30 December 2026.

### Regression scripts

| File | Scripts | Reviewed by me against the manual | Run in a tenant |
|---|---|---|---|
| absence.md | 14 | No | No |
| time-tracking.md | 12 | No | No |
| payroll.md | 14 | No | No |
| benefits-open-enrollment.md | 12 | No | No |

## What is not verified

- **No script has been run.** I do not have a tenant yet. I have requested a development tenant through Workday's Open Access Beta.
- **No script has been reviewed against its manual chapter yet.** Until the table above says otherwise, treat each expected result as a draft that may misread the manual.
- **The manuals describe delivered behaviour and one training configuration.** A real tenant's configuration decides the actual expected values.
- **The release review compares request schemas only.** It does not cover responses, and it does not cover functional changes in a feature release, which are described in Workday's release notes and not in the schema.

## How it was built

I planned this pack with an AI coding assistant (Claude) and approved the design. The assistant read the manual chapters listed in [sources.md](sources.md), drafted the 52 scripts from them, ran Workday's comparison tool on the two Payroll WSDLs I downloaded, and wrote the impact assessment.

I reviewed the impact assessment and made the four decisions in its decision log.

Still mine to do: review every script against its chapter and correct it, run the comparison for the other five services, and run the scripts once I have a tenant. This section and the status tables are updated as each is done.
