import pandas as pd
import os

folder = "cleaned_data"

candidates = pd.read_csv(f"{folder}/candidates.csv")
jobs = pd.read_csv(f"{folder}/job_openings.csv")
applications = pd.read_csv(f"{folder}/applications.csv")
interviews = pd.read_csv(f"{folder}/interviews.csv")
offers = pd.read_csv(f"{folder}/offers.csv")

print("HR DATA VALIDATION REPORT")

# Primary key checks
print("\nDuplicate IDs:")
for name, df in [
    ("Candidates", candidates),
    ("Jobs", jobs),
    ("Applications", applications),
    ("Interviews", interviews),
    ("Offers", offers)
]:
    print(name, df["id"].duplicated().sum())

# Foreign key checks
print("\nRelationship Checks:")

print(
    "Invalid Candidate IDs:",
    (~applications["candidate_id"].isin(candidates["id"])).sum()
)

print(
    "Invalid Job IDs:",
    (~applications["job_opening_id"].isin(jobs["id"])).sum()
)

print(
    "Invalid Interview Application IDs:",
    (~interviews["application_id"].isin(applications["id"])).sum()
)

print(
    "Invalid Offer Application IDs:",
    (~offers["application_id"].isin(applications["id"])).sum()
)

print("\nApplication Status:")
print(applications["status"].value_counts(dropna=False))

print("\nOffer Status:")
print(offers["offer_status"].value_counts(dropna=False))

print("\nVALIDATION COMPLETED!")