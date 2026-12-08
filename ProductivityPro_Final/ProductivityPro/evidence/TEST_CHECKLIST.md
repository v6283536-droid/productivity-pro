# Test checklist

| ID | Test | Expected result | Status |
|---|---|---|---|
| T01 | Run `python main.py --demo` | Sample records load; summary and charts generated | Passed |
| T02 | Select menu option `9` | Invalid menu choice message | Manual test |
| T03 | Add task with blank title | Task rejected | Manual test |
| T04 | Enter date `31-12-2026` | Invalid date message | Manual test |
| T05 | Update a nonexistent ID | Task ID not found | Manual test |
| T06 | Search for `Python` | Matching task(s) displayed | Passed in demo |
| T07 | Run analytics with sample data | Summary and PNG charts generated | Passed |
| T08 | Run after deleting CSV | CSV header file recreated | Manual test |

Run manual tests through `python main.py`. Demo mode is reproducible and resets the CSV to the included sample records.
