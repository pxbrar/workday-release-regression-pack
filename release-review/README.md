# Release review

Before integrations move to a newer version of a Workday web service, check whether any request they send has changed. This folder holds that check.

## What is here

- [payroll-v46.2-to-v47.1.md](payroll-v46.2-to-v47.1.md): the comparison report for the Payroll service, exactly as the tool wrote it.
- [sent.json](sent.json): the elements my payroll input load sends, for the tool's "requests you send" section. It was read from requests built by [payroll-input-preload-check](https://github.com/pxbrar/payroll-input-preload-check), not typed by hand.
- [payroll-impact-assessment.md](payroll-impact-assessment.md): what the report means, what to check, and the decision log.

## How the report was produced

With `wws_compare.py` from Workday's `soap-version-compare` example, unmodified (Apache-2.0). It reads the WSDLs Workday publishes for two versions and reports, for every operation, which request elements were added, removed, retyped or made required.

Run on 30 December 2026 for the Payroll service only, on the v46.2 and v47.1 WSDLs I downloaded from Workday's public API directory:

```
python wws_compare.py 46.2 47.1 --services Payroll --sent sent.json --out payroll-v46.2-to-v47.1.md
```

## Still to do

The other services this pack covers have not been compared yet. This is mine to run. The tool downloads the WSDLs itself and needs only Python 3.10 or later:

```
git clone https://github.com/Workday/WorkdayDeveloperProgram
cd WorkdayDeveloperProgram/examples/soap-version-compare
python wws_compare.py 46.2 47.1 --services Absence_Management Time_Tracking Benefits_Administration Human_Resources Staffing --out other-services-v46.2-to-v47.1.md
```

A service name that is not published for a version is reported as such and skipped. The report then goes in this folder, with an impact assessment and decisions for anything that changed.
