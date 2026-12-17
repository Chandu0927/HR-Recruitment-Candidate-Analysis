import pandas as pd
import sqlite3
import os

folder = "cleaned_data"

conn = sqlite3.connect("hr_recruitment.db")

files = {
    "candidates": "candidates.csv",
    "job_openings": "job_openings.csv",
    "applications": "applications.csv",
    "interviews": "interviews.csv",
    "offers": "offers.csv"
}

for table, file in files.items():

    path = os.path.join(folder, file)
    df = pd.read_csv(path)

    df.to_sql(table, conn, if_exists="replace", index=False)

    print(table, "loaded successfully")

conn.close()

print("\nSQLite Database Created Successfully!")