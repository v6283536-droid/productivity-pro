# ProductivityPro – Project Report

## 1. Introduction
ProductivityPro is a menu-driven Python application that helps a student organise tasks, monitor deadlines and understand work completion patterns. It combines file handling, modular functions, input validation, Pandas analysis and Matplotlib visualisation.

## 2. Problem statement and objectives
Students often manage academic, personal and project activities in separate notes. This can make it difficult to identify priorities, track progress and review productivity. The system provides one persistent task register and a small analytics dashboard.

Objectives:
- Maintain a structured list of tasks.
- Support create, read, update, delete and search operations.
- Store data between application sessions using CSV.
- Calculate completion and overdue metrics.
- Present status, category and completion-trend charts.
- Handle common invalid input and file errors gracefully.

## 3. System design
**Input → Validation → Task operations → CSV storage → Pandas analysis → Charts and summary**

Each task has an ID, title, description, category, priority, due date, status, creation timestamp and completion timestamp. Categories are Study, College, Personal, Project, Health and Other. Priority levels are High, Medium and Low. Status values are Pending, In Progress and Completed.

CSV was selected because it is human-readable, portable and directly supported by Pandas. The application is launched through one entry point, `main.py`.

## 4. Implementation
The source is organised into functions for storage, validation, task operations, analytics and demonstration. The main menu calls these functions and saves changes after modifying operations. Pandas reads the CSV and groups records for analysis. Matplotlib produces:
- Tasks by status.
- Tasks by category.
- Daily task completion trend.

## 5. Testing and exception handling
| Test | Input / condition | Expected handling |
|---|---|---|
| Valid add | Non-empty title and valid date | Record is assigned an ID and saved |
| Blank title | Empty title | Reject task |
| Invalid date | `12/31/2026` | Reject; request `YYYY-MM-DD` |
| Invalid menu | `9` or text | Show menu validation message |
| Unknown ID | ID not in CSV | Show “Task ID not found” |
| Empty search | Blank search term | Ask for a search term |
| Empty dataset | No task rows | Show no-data message |
| Missing CSV | File does not exist | Create CSV with headers |
| Malformed/unreadable CSV | Parser or file error | Display storage error and continue with empty data |
| Delete cancellation | User enters `n` | Keep record unchanged |

## 6. Demonstration results
The included sample dataset contains seven records across five categories. It includes Completed, In Progress and Pending tasks so that status analysis is meaningful. The demo output trace is stored in `evidence/demo_output.txt`.

The metrics are calculated dynamically from the CSV:
- Total tasks = number of records.
- Completion rate = completed tasks ÷ total tasks × 100.
- Overdue tasks = tasks whose due date is before today and whose status is not Completed.
- Category summary = number of records in each category.

Charts are saved as PNG files in `reports/`.

## 7. Limitations and future scope
This version is a local, single-user, command-line application. Future improvements could include a graphical interface, recurring reminders, user accounts, export to PDF and automatic priority recommendations.

## 8. Conclusion
ProductivityPro demonstrates core Python programming, modular design, CSV file handling, Pandas data analysis, Matplotlib charting and exception handling in one usable application. It meets the five project phases and provides reproducible sample evidence through the demo mode.
