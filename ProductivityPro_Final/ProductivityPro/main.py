"""
ProductivityPro - Task & Productivity Management System
B.Tech CSE Project | Python, Pandas, Matplotlib, CSV
Run: python main.py
Demo/report: python main.py --demo
"""
from __future__ import annotations
import csv
import os
import sys
from datetime import datetime, date
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
REPORT_DIR = ROOT / "reports"
CSV_FILE = DATA_DIR / "tasks.csv"
FIELDS = ["task_id", "title", "description", "category", "priority",
          "due_date", "status", "created_at", "completed_at"]
CATEGORIES = ["Study", "College", "Personal", "Project", "Health", "Other"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]


def ensure_storage():
    DATA_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def load_tasks():
    ensure_storage()
    try:
        df = pd.read_csv(CSV_FILE, dtype={"task_id": str})
        for col in FIELDS:
            if col not in df.columns:
                df[col] = ""
        return df[FIELDS].fillna("")
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=FIELDS)
    except (OSError, pd.errors.ParserError) as exc:
        print(f"Storage error: {exc}")
        return pd.DataFrame(columns=FIELDS)


def save_tasks(df):
    ensure_storage()
    try:
        df[FIELDS].to_csv(CSV_FILE, index=False, encoding="utf-8")
        return True
    except (OSError, PermissionError) as exc:
        print(f"Could not save records: {exc}")
        return False


def next_id(df):
    ids = pd.to_numeric(df["task_id"], errors="coerce").dropna()
    return str(int(ids.max()) + 1) if not ids.empty else "1"


def valid_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def ask_choice(prompt, choices):
    while True:
        value = input(prompt).strip().title()
        if value in choices:
            return value
        print("Invalid choice. Choose: " + ", ".join(choices))


def add_task(df, title=None, description="", category=None, priority=None, due_date=None):
    title = title if title is not None else input("Task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return df
    description = description if title is not None and description != "" else (
        input("Description: ").strip() if description == "" else description)
    category = category or ask_choice("Category (Study/College/Personal/Project/Health/Other): ", CATEGORIES)
    priority = priority or ask_choice("Priority (High/Medium/Low): ", PRIORITIES)
    due_date = due_date or input("Due date (YYYY-MM-DD): ").strip()
    if not valid_date(due_date):
        print("Invalid date. Use YYYY-MM-DD (example: 2026-12-20).")
        return df
    record = {field: "" for field in FIELDS}
    record.update(task_id=next_id(df), title=title, description=description,
                  category=category, priority=priority, due_date=due_date,
                  status="Pending", created_at=datetime.now().strftime("%Y-%m-%d %H:%M"))
    return pd.concat([df, pd.DataFrame([record])], ignore_index=True)


def display_tasks(df):
    if df.empty:
        print("No tasks found.")
        return
    view = df.copy()
    print("\n" + "=" * 108)
    print(view[["task_id", "title", "category", "priority", "due_date", "status"]].to_string(index=False))
    print("=" * 108)


def update_task(df, task_id=None, new_status=None):
    task_id = task_id or input("Enter task ID to update: ").strip()
    matches = df.index[df["task_id"].astype(str) == str(task_id)].tolist()
    if not matches:
        print("Task ID not found.")
        return df
    idx = matches[0]
    if new_status is None:
        print("1. Change status  2. Change priority  3. Change due date")
        option = input("Select field: ").strip()
        if option == "1":
            new_status = ask_choice("New status (Pending/In Progress/Completed): ", STATUSES)
        elif option == "2":
            df.at[idx, "priority"] = ask_choice("New priority (High/Medium/Low): ", PRIORITIES)
        elif option == "3":
            d = input("New due date (YYYY-MM-DD): ").strip()
            if not valid_date(d):
                print("Invalid date.")
                return df
            df.at[idx, "due_date"] = d
        else:
            print("Invalid option.")
            return df
    if new_status is not None:
        if new_status not in STATUSES:
            print("Invalid status.")
            return df
        df.at[idx, "status"] = new_status
        df.at[idx, "completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M") if new_status == "Completed" else ""
    print("Task updated.")
    return df


def delete_task(df, task_id=None, confirm=True):
    task_id = task_id or input("Enter task ID to delete: ").strip()
    matches = df.index[df["task_id"].astype(str) == str(task_id)].tolist()
    if not matches:
        print("Task ID not found.")
        return df
    if confirm and input("Delete this task? (y/n): ").strip().lower() != "y":
        print("Deletion cancelled.")
        return df
    return df.drop(matches[0]).reset_index(drop=True)


def search_tasks(df, term=None):
    term = term if term is not None else input("Search title/description/category: ").strip()
    if not term:
        print("Enter a search term.")
        return
    mask = df[["title", "description", "category"]].astype(str).apply(
        lambda col: col.str.contains(term, case=False, na=False)).any(axis=1)
    display_tasks(df[mask])


def analytics(df, save=True):
    if df.empty:
        print("No data available for analysis.")
        return {}
    total = len(df)
    completed = int((df.status == "Completed").sum())
    pending = int((df.status == "Pending").sum())
    in_progress = int((df.status == "In Progress").sum())
    rate = completed / total * 100
    overdue = int(((pd.to_datetime(df.due_date, errors="coerce").dt.date < date.today()) &
                   (df.status != "Completed")).sum())
    print("\nPRODUCTIVITY SUMMARY")
    print(f"Total tasks: {total} | Completed: {completed} | In progress: {in_progress}")
    print(f"Pending: {pending} | Overdue: {overdue} | Completion rate: {rate:.1f}%")
    print("\nTasks by category:")
    print(df.groupby("category").size().to_string())
    if save:
        REPORT_DIR.mkdir(exist_ok=True)
        status_counts = df.status.value_counts().reindex(STATUSES, fill_value=0)
        plt.figure(figsize=(7, 4))
        status_counts.plot(kind="bar")
        plt.title("Tasks by Status")
        plt.xlabel("Status"); plt.ylabel("Number of tasks")
        plt.xticks(rotation=0); plt.tight_layout()
        plt.savefig(REPORT_DIR / "tasks_by_status.png", dpi=150); plt.close()

        category_counts = df.groupby("category").size().sort_values(ascending=False)
        plt.figure(figsize=(7, 4))
        category_counts.plot(kind="bar")
        plt.title("Tasks by Category")
        plt.xlabel("Category"); plt.ylabel("Number of tasks")
        plt.xticks(rotation=25, ha="right"); plt.tight_layout()
        plt.savefig(REPORT_DIR / "tasks_by_category.png", dpi=150); plt.close()

        trend = df.copy()
        trend["created_date"] = pd.to_datetime(trend["created_at"], errors="coerce").dt.date
        trend["completed_flag"] = (trend["status"] == "Completed").astype(int)
        daily = trend.groupby("created_date")["completed_flag"].sum().sort_index()
        if not daily.empty:
            plt.figure(figsize=(7, 4))
            daily.plot(kind="line", marker="o")
            plt.title("Daily Task Completion Trend")
            plt.xlabel("Created date"); plt.ylabel("Tasks completed")
            plt.grid(True, alpha=.3); plt.tight_layout()
            plt.savefig(REPORT_DIR / "completion_trend.png", dpi=150); plt.close()
    return {"total": total, "completed": completed, "in_progress": in_progress,
            "pending": pending, "overdue": overdue, "completion_rate": round(rate, 1)}


def seed_sample_data():
    sample = [
        ["1","Complete Python file handling assignment","Write and test CSV programs","Study","High","2026-12-08","Completed","2026-12-01 09:00","2026-12-05 17:00"],
        ["2","Prepare physics practical viva","Revise laser and Newton rings","College","High","2026-12-09","In Progress","2026-12-02 10:00",""],
        ["3","Build ProductivityPro project","Implement task manager and analytics","Project","High","2026-12-12","In Progress","2026-12-03 11:00",""],
        ["4","Morning workout","Gym and mobility session","Health","Medium","2026-12-07","Completed","2026-12-04 06:00","2026-12-04 07:00"],
        ["5","Organise study notes","Arrange semester notes by subject","Personal","Low","2026-12-15","Pending","2026-12-05 16:00",""],
        ["6","Practice Python functions","Solve five beginner problems","Study","Medium","2026-12-10","Pending","2026-12-05 18:00",""],
        ["7","Review project documentation","Check README and test cases","Project","Medium","2026-12-13","Completed","2026-12-06 08:00","2026-12-06 12:00"],
    ]
    pd.DataFrame(sample, columns=FIELDS).to_csv(CSV_FILE, index=False)


def run_demo():
    seed_sample_data()
    df = load_tasks()
    print("PRODUCTIVITYPRO - DEMONSTRATION")
    print("Sample records loaded successfully.")
    display_tasks(df)
    print("\nSearch test: 'Python'")
    mask = df.title.str.contains("Python", case=False, na=False)
    display_tasks(df[mask])
    print("\nAnalytics and charts:")
    stats = analytics(df)
    print("\nGenerated charts: reports/tasks_by_status.png, tasks_by_category.png, completion_trend.png")
    print("Demo completed successfully.")
    return stats


def main():
    ensure_storage()
    if "--demo" in sys.argv:
        run_demo()
        return
    print("\nWelcome to ProductivityPro")
    while True:
        print("\n1 Add task  2 Display tasks  3 Update task  4 Delete task")
        print("5 Search tasks  6 Productivity analysis  7 Exit")
        choice = input("Choose an option (1-7): ").strip()
        df = load_tasks()
        if choice == "1":
            df = add_task(df)
            save_tasks(df)
        elif choice == "2":
            display_tasks(df)
        elif choice == "3":
            df = update_task(df); save_tasks(df)
        elif choice == "4":
            df = delete_task(df); save_tasks(df)
        elif choice == "5":
            search_tasks(df)
        elif choice == "6":
            analytics(df)
        elif choice == "7":
            print("Thank you for using ProductivityPro!")
            break
        else:
            print("Invalid menu choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
