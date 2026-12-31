# Release review

Before integrations move to a newer version of a Workday web service, check whether any request they send has changed. This folder holds that check.

## What is here

- [payroll-v46.2-to-v47.1.md](payroll-v46.2-to-v47.1.md): the comparison report for the Payroll service, exactly as the tool wrote it.
- [sent.json](sent.json): the elements my payroll input load sends, for the tool's "requests you send" section. It was read from requests built by [payroll-input-preload-check](https://github.com/pxbrar/payroll-input-preload-check), not typed by hand.
- [payroll-impact-assessment.md](payroll-impact-assessment.md): what the report means, what to check, and the decision log.
- [other-services-v46.2-to-v47.1.md](other-services-v46.2-to-v47.1.md): the comparison report for Absence Management, Time Tracking, Benefits Administration, Human Resources and Staffing, exactly as the tool wrote it.
- [list_changes.py](list_changes.py): a short script that calls the tool's own functions to list every added and removed branch. The report names only the first of each.
- [other-services-changes.md](other-services-changes.md): that script's output for the four services that changed, exactly as it wrote it.
- [other-services-impact-assessment.md](other-services-impact-assessment.md): what the report and the full list mean, which regression scripts sit in the affected areas, and the decision log.

## How the report was produced

With `wws_compare.py` from Workday's `soap-version-compare` example, unmodified (Apache-2.0). It reads the WSDLs Workday publishes for two versions and reports, for every operation, which request elements were added, removed, retyped or made required.

Two runs, both on 30 December 2026.

The Payroll service, on the v46.2 and v47.1 WSDLs I downloaded from Workday's public API directory:

```
python wws_compare.py 46.2 47.1 --services Payroll --sent sent.json --out payroll-v46.2-to-v47.1.md
```

The other five services, on my own computer. The tool downloaded the WSDLs itself:

```
git clone https://github.com/Workday/WorkdayDeveloperProgram
cd WorkdayDeveloperProgram/examples/soap-version-compare
python3 wws_compare.py 46.2 47.1 --services Absence_Management Time_Tracking Benefits_Administration Human_Resources Staffing --out other-services-v46.2-to-v47.1.md
```

This run has no sent file, because nothing I have built calls those services.

Then the full list of changed branches, from the same folder. It read the WSDLs the first command had downloaded:

```
python3 list_changes.py 46.2 47.1 --services Absence_Management Benefits_Administration Human_Resources Staffing --out other-services-changes.md
```

## Follow-ups from the decision logs

Both decision logs are complete. Three decisions leave work for later:

- **Run PAY-04 in a tenant on the new version** before relying on the payroll input load there (Payroll decision 4).
- **Run 15 scripts first in a tenant on the new version**, because they sit in areas whose request changed (second log, decision 3). The assessment lists them.
- **Add a return-from-leave script** once my review of the existing 52 is finished (second log, decision 6). A first look did not find returns in the Leave of Absence chapter, so this script needs another public source before it can be written.
