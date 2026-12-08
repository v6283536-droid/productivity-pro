# ProductivityPro – Task & Productivity Management System

A single Python application for managing daily tasks and analysing productivity. Built for a B.Tech CSE project covering all five assessment phases.

## Requirements
- Python 3.9+
- pandas
- matplotlib

## Installation and execution
1. Extract the ZIP file.
2. Open a terminal in the `ProductivityPro` folder.
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Start the interactive application:
   ```bash
   python main.py
   ```
5. Run the demonstration and regenerate charts:
   ```bash
   python main.py --demo
   ```

On some systems use `python3` instead of `python`.

## Application menu
1. Add task
2. Display tasks
3. Update task status, priority or due date
4. Delete task
5. Search by title, description or category
6. Productivity analysis and chart generation
7. Exit

## Task fields and rules
- **Task ID:** automatically generated numeric identifier.
- **Title:** required, cannot be blank.
- **Description:** optional details.
- **Category:** Study, College, Personal, Project, Health or Other.
- **Priority:** High, Medium or Low.
- **Due date:** required in `YYYY-MM-DD` format.
- **Status:** Pending, In Progress or Completed.
- **Created/completed timestamps:** recorded by the application.

Priority is user-selected: High tasks should be handled first, followed by Medium and Low. The application does not silently reorder user tasks.

## Storage and outputs
- `data/tasks.csv` stores records persistently.
- `reports/` contains generated PNG charts.
- `evidence/` contains a demonstration output trace and terminal-style evidence image.
- `PROJECT_REPORT.md` documents design, implementation, testing and results.

## Project phases
1. **Design:** task fields, categories, priority and status rules are defined in this README and report.
2. **Implementation:** add, display, update, delete, search and CSV persistence are implemented in `main.py`.
3. **Analysis:** Pandas calculates task totals, completion rate, overdue count and category totals; Matplotlib creates three charts.
4. **Testing:** invalid menu values, blank titles, malformed dates, unknown IDs, empty datasets and storage errors are handled.
5. **Demonstration:** sample records, output trace, charts and report are included.

## Notes
The sample due dates are demonstration data and may become overdue after the project preparation date. Run `python main.py --demo` to restore the sample dataset and refresh the charts. Running demo replaces `data/tasks.csv` with the included sample records.
