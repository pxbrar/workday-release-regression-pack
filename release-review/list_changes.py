"""List every added and removed branch in the requests that changed between two Workday web-service versions.

Workday's wws_compare.py names only the first added and the first removed branch of each changed operation, and it
reports a new element as required only when it is required all the way down from the request element. This script
calls the same functions and prints what that leaves out: every branch, and for each added one whether it is required
once its parent is sent.

It does no comparing of its own. Run it from the folder that holds wws_compare.py
(examples/soap-version-compare in Workday/WorkdayDeveloperProgram):

    python3 list_changes.py 46.2 47.1 --services Staffing Human_Resources --out changes.md

It reads the WSDLs wws_compare.py has already downloaded to ~/.wws-compare, and downloads any that are missing.
"""
import argparse
import sys
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description="List every changed branch between two published Workday web-service versions.")
    ap.add_argument("old", help="the version in use, for example 46.2")
    ap.add_argument("new", help="the version to compare with, for example 47.1")
    ap.add_argument("--services", nargs="+", required=True, help="service names as they appear in the WSDL URL")
    ap.add_argument("--cache", default=str(Path.home() / ".wws-compare"), help="where wws_compare.py keeps downloaded WSDLs")
    ap.add_argument("--tool-dir", default=".", help="the folder that holds wws_compare.py")
    ap.add_argument("--out", help="write the list to this Markdown file instead of the screen")
    args = ap.parse_args()

    sys.path.insert(0, str(Path(args.tool_dir).resolve()))
    try:
        import wws_compare as w
    except ImportError:
        raise SystemExit(f"wws_compare.py was not found in {Path(args.tool_dir).resolve()}. Run this from that folder or pass --tool-dir.")

    cache = Path(args.cache)
    lines = [f"# Every changed branch: v{args.old} compared with v{args.new}", "",
             "Written by `list_changes.py`, which calls the functions in Workday's `wws_compare.py` and adds no comparison of its own. "
             "A branch is named by its highest element; its children are not listed. "
             f"Paths are followed {w.MAX_DEPTH} levels below the request element, as in the report.", "",
             "\"Required once its parent is sent\" is read from the newer schema: the element has no `minOccurs=\"0\"` and is not "
             "one of several alternatives, or the attribute has `use=\"required\"`.", ""]
    operations = 0
    for service in args.services:
        old_raw, new_raw = w.fetch(service, args.old, cache), w.fetch(service, args.new, cache)
        label = service.replace("_", " ")
        lines += [f"## {label}", ""]
        if old_raw is None or new_raw is None:
            lines += ["Not published for one of the two versions.", ""]
            continue
        old, new = w.Schema(old_raw), w.Schema(new_raw)
        found = False
        for op in sorted(set(old.operations) & set(new.operations)):
            a, b = old.request(op), new.request(op)
            if a is None or b is None:
                continue
            res = w.compare(a, b)
            if not res["changed"]:
                continue
            found = True
            operations += 1
            lines += [f"### {op.replace('_', ' ')}", "",
                      f"{res['added_count']} paths added, {res['removed_count']} removed, {len(res['retyped'])} retyped.", "",
                      "| Change | Branch | Required once its parent is sent |", "|---|---|---|"]
            lines += [f"| Added | {w.words(p)} | {'Yes' if b[p][2] else 'No'} |" for p in res["added"]]
            lines += [f"| Removed | {w.words(p)} | |" for p in res["removed"]]
            lines += [f"| Retyped | {w.words(p)}: {a[p][0]} to {b[p][0]} | |" for p in res["retyped"]]
            lines += [f"| Now required | {w.words(p)} | Yes |" for p in res["now_required"]]
            lines.append("")
        if not found:
            lines += ["No request changed.", ""]
    text = "\n".join(lines)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8", newline="\n")
        print(f"list written to {args.out}: {operations} changed operations")
    else:
        sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()
