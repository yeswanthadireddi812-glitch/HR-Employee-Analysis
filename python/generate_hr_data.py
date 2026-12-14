
import pandas as pd
import numpy as np
import os

np.random.seed(42)

# Generate 10,000 employee records
n = 10000

departments = ["IT", "HR", "Sales", "Finance", "Marketing", "Operations"]
roles = [
    "Data Analyst", "Software Engineer", "HR Executive",
    "Sales Executive", "Accountant", "Manager",
    "Business Analyst", "Support Engineer"
]

data = {
    "Employee_ID": [f"EMP{i:05d}" for i in range(1, n + 1)],
    "Age": np.random.randint(21, 61, n),
    "Gender": np.random.choice(["Male", "Female"], n),
    "Department": np.random.choice(departments, n),
    "Job_Role": np.random.choice(roles, n),
    "Education": np.random.choice(
        ["B.Tech", "MBA", "B.Com", "M.Tech", "Degree"], n
    ),
    "Experience_Years": np.random.randint(0, 26, n),
    "Salary": np.random.randint(18000, 150001, n),
    "Joining_Date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2016-01-01", "2026-11-30"), n
        )
    ),
    "Job_Satisfaction": np.random.randint(1, 6, n),
    "Performance_Rating": np.random.randint(1, 6, n),
    "Overtime": np.random.choice(["Yes", "No"], n),
    "Work_Life_Balance": np.random.randint(1, 6, n),
    "Attrition": np.random.choice(
        ["Yes", "No"], n, p=[0.18, 0.82]
    )
}

df = pd.DataFrame(data)

# Add inconsistent department names
df.loc[10:19, "Department"] = "Information Technology"
df.loc[20:29, "Department"] = "Human Resources"
df.loc[30:39, "Department"] = "Sales "

# Add missing values
for column in ["Age", "Gender", "Department", "Salary",
               "Job_Satisfaction", "Experience_Years"]:
    indexes = np.random.choice(df.index, 50, replace=False)
    df.loc[indexes, column] = np.nan

# Add 20 duplicate records
duplicates = df.sample(20, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Shuffle records
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save dataset
output_path = "data/raw/HR_Employee_Data.csv"
os.makedirs("data/raw", exist_ok=True)
df.to_csv(output_path, index=False)

print("HR DATASET CREATED SUCCESSFULLY!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Saved location:", output_path)
print("\nFirst 5 records:")
print(df.head())
