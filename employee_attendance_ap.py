import pandas as pd
from datetime import datetime
import os
from PIL import Image, ImageTk

# Load employee records from Excel
EMPLOYEE_FILE = "employees.xlsx"
ATTENDANCE_FILE = "attendance.xlsx"

# Read employee data
try:
    df_employees = pd.read_excel(EMPLOYEE_FILE)
except FileNotFoundError:
    print("Employee file not found. Make sure 'employees.xlsx' exists.")
    exit()

# Ensure required columns exist
if not {'Employee ID', 'Name'}.issubset(df_employees.columns):
    print("Employee file must have 'Employee ID' and 'Name' columns.")
    exit()

# Ask for user input
user_input = input("Enter your Employee ID or Name: ").strip()

# Validate user
matched = df_employees[
    (df_employees['Employee ID'].astype(str).str.lower() == user_input.lower()) |
    (df_employees['Name'].str.lower() == user_input.lower())
]

if matched.empty:
    print("Access denied. You are not a registered employee.")
else:
    name = matched.iloc[0]['Name']
    emp_id = matched.iloc[0]['Employee ID']
    print(f"Welcome, {name}! You have been marked present.")

    # Prepare attendance record
    now = datetime.now()
    record = {
        "Employee ID": emp_id,
        "Name": name,
        "Date": now.strftime("%Y-%m-%d"),
        "Time": now.strftime("%H:%M:%S"),
        "Status": "Present"
    }

    # Load or create attendance sheet
    if os.path.exists(ATTENDANCE_FILE):
        df_attendance = pd.read_excel(ATTENDANCE_FILE)
    else:
        df_attendance = pd.DataFrame(columns=["Employee ID", "Name", "Date", "Time", "Status"])

    # Append and save
    df_attendance = pd.concat([df_attendance, pd.DataFrame([record])], ignore_index=True)
    df_attendance.to_excel(ATTENDANCE_FILE, index=False)

    print("Attendance recorded successfully.")
