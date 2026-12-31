# Workday release regression pack

What I would run before accepting a Workday release in the modules I look after: a check on whether the web service requests my integrations send have changed, and 52 regression scripts for Absence, Time Tracking, Payroll and Benefits, including Open Enrollment.

Nothing here has been executed in a tenant. The scripts are a plan, drafted from Workday's public administrator manuals. Each one has been checked against the text of its chapter. The status tables below say exactly how far each part has got.

## What is here

| Part | What it is |
|---|---|
| [release-review/](release-review/) | A comparison of six Workday web services between versions 46.2 and 47.1, with two impact assessments and their decision logs |
| [regression/absence.md](regression/absence.md) | 14 scripts: accruals, limits, carryover, validations, leave of absence |
| [regression/time-tracking.md](regression/time-tracking.md) | 12 scripts: tagging, overtime, approval, period lock, eligibility |
| [regression/payroll.md](regression/payroll.md) | 14 scripts: payroll input, calculation, completion, retro, off-cycle |
| [regression/benefits-open-enrollment.md](regression/benefits-open-enrollment.md) | 12 scripts: a readiness checklist, then one enrollment from initiation to the first payroll |
| [sources.md](sources.md) | The manual chapter each script was drafted from |
| [review-checklist.md](review-checklist.md) | The claim each script rests on, grouped by chapter, for checking the scripts against the manuals |
| [review-log.md](review-log.md) | The result of that check for each chapter, and every correction it led to |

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
| Absence Management, Time Tracking, Benefits Administration, Human Resources, Staffing | Yes, 30 December 2026 | 542 operations: 509 identical, 33 changed, none added, removed or reported as newly required. Time Tracking did not change. Nothing I have built calls these services |

The four decisions in the [Payroll decision log](release-review/payroll-impact-assessment.md#decision-log) and the six in the [second decision log](release-review/other-services-impact-assessment.md#decision-log) were made on 30 December 2026.

Across the five services, every added element is optional, and four elements were removed: three for delegated authentication on Workday accounts, in 10 operations, and one setting in Put Nature of Action. The second assessment also found 16 of the 52 scripts in an area whose request changed, and one gap: no script covers a return from leave. I have decided to add one after my review of the existing scripts.

### Regression scripts

| File | Scripts | Checked against the chapter text | Run in a tenant |
|---|---|---|---|
| absence.md | 14 | 14 of 14 | No |
| time-tracking.md | 12 | 12 of 12 | No |
| payroll.md | 14 | 14 of 14 | No |
| benefits-open-enrollment.md | 12 | 12 of 12 | No |

All nine chapters were checked on 30 December 2026. The check found at least one claim the manual does not support as written in 18 of the 52 scripts, and each was corrected. How the check was done, and every correction, is in the [review log](review-log.md).

## What is not verified

- **No script has been run.** I do not have a tenant yet. I have requested a development tenant through Workday's Open Access Beta.
- **The check against the manuals compared wording, not behaviour.** It confirms each script says what its chapter says. Where a chapter is silent, the script says so and asks for the result to be recorded.
- **The manuals describe delivered behaviour and one training configuration.** A real tenant's configuration decides the actual expected values.
- **The release review compares request schemas only.** It does not cover responses, and it does not cover functional changes in a feature release, which are described in Workday's release notes and not in the schema. Within a request it compares element paths, type names and required flags, seven levels deep, and nothing else.

## How it was built

I planned this pack with an AI coding assistant (Claude) and approved the design. The assistant read the manual chapters listed in [sources.md](sources.md), drafted the 52 scripts from them, ran Workday's comparison tool on the two Payroll WSDLs I downloaded, and wrote the impact assessment.

I reviewed the Payroll impact assessment and made the four decisions in its decision log.

I ran the comparison for the other five services on my own computer, and then `list_changes.py`, which the assistant wrote to list every changed branch. The assistant read both outputs, checked them against each other and against the sample report Workday publishes with the tool, and wrote the second impact assessment with its recommendations. I accepted the six recommendations.

The check against the manuals works like this. I copy a chapter's text from doc.workday.com and give it to the assistant. It compares each claim in the checklist with that text, records where the manual states it, and corrects the script where the two differ. The manual's text is not kept in this repository.

Still to do: a return-from-leave script, which needs a public source first, and running the scripts once I have a tenant. This section and the status tables are updated as each is done.
