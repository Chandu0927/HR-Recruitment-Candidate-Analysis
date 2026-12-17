import pandas as pd
import os

# Folder paths
input_folder = "data"
output_folder = "cleaned_data"

os.makedirs(output_folder, exist_ok=True)

files = [
    "candidates.csv",
    "job_openings.csv",
    "applications.csv",
    "interviews.csv",
    "offers.csv"
]

for file in files:

    print("\nCleaning:", file)

    input_path = os.path.join(input_folder, file)
    output_path = os.path.join(output_folder, file)

    df = pd.read_csv(input_path)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove extra spaces from text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )

    # Convert date columns
    date_columns = [
        "applied_at",
        "created_at",
        "application_date",
        "interviewed_at",
        "offered_at"
    ]

    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(
                df[col], errors="coerce"
            )

    # Save cleaned dataset
    df.to_csv(output_path, index=False)

    print("Rows:", len(df))
    print("Missing values:")
    print(df.isnull().sum())
    print("Saved:", output_path)

print("\nAll datasets processed successfully!")
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned data
applications = pd.read_csv("cleaned_data/applications.csv")

# Application status analysis
status_counts = applications["status"].value_counts()

# Create bar chart
plt.figure(figsize=(9, 5))
status_counts.plot(kind="bar")

plt.title("HR Recruitment - Application Status")
plt.xlabel("Application Status")
plt.ylabel("Number of Applications")
plt.xticks(rotation=0)

plt.tight_layout()
os.makedirs("visualizations",exist_ok=True)

# Save chart
plt.savefig("visualizations/application_status.png")

plt.show()

print("Chart saved successfully!")
# Department-wise Job Openings Chart

jobs = pd.read_csv("cleaned_data/job_openings.csv")

department_counts = jobs["department"].value_counts()

plt.figure(figsize=(10, 5))

department_counts.plot(kind="bar")

plt.title("Department-wise Job Openings")
plt.xlabel("Department")
plt.ylabel("Number of Job Openings")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/department_jobs.png")

plt.show()

print("Department chart saved successfully!")
# Interview Score Distribution

interviews = pd.read_csv("cleaned_data/interviews.csv")

scores = interviews["score"].dropna()

plt.figure(figsize=(10, 5))

plt.hist(scores, bins=10, edgecolor="black")

plt.title("Interview Score Distribution")
plt.xlabel("Interview Score")
plt.ylabel("Number of Interviews")

plt.tight_layout()

plt.savefig("visualizations/interview_score_distribution.png")

plt.show()

print("Interview score chart saved successfully!")
# 4. Offer Status Analysis

offers = pd.read_csv("cleaned_data/offers.csv")

plt.figure(figsize=(7, 5))
offers["offer_status"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Offer Acceptance Analysis")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/offer_status.png")
plt.close()


# 5. Interview Count Analysis

applications = pd.read_csv("cleaned_data/applications.csv")

plt.figure(figsize=(8, 5))
applications["interview_count"].value_counts().sort_index().plot(
    kind="bar"
)
plt.title("Interview Count Analysis")
plt.xlabel("Interview Count")
plt.ylabel("Number of Applications")
plt.tight_layout()
plt.savefig("visualizations/interview_count.png")
plt.close()


# 6. Candidate Rating Analysis

plt.figure(figsize=(8, 5))
applications["candidate_rating"].dropna().plot(
    kind="hist", bins=10, edgecolor="black"
)
plt.title("Candidate Rating Distribution")
plt.xlabel("Candidate Rating")
plt.ylabel("Number of Applications")
plt.tight_layout()
plt.savefig("visualizations/candidate_rating.png")
plt.close()


print("charts generated successfully!")