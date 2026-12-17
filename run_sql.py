import sqlite3
import pandas as pd

# Connect to HR Database
conn = sqlite3.connect("hr_recruitment.db")

# Store all SQL queries
queries = {

    "1. TOTAL CANDIDATES": """
        SELECT COUNT(*) AS total_candidates
        FROM candidates;
    """,

    "2. TOTAL JOB OPENINGS": """
        SELECT COUNT(*) AS total_job_openings
        FROM job_openings;
    """,

    "3. APPLICATION STATUS ANALYSIS": """
        SELECT status,
               COUNT(*) AS total_applications
        FROM applications
        GROUP BY status
        ORDER BY total_applications DESC;
    """,

    "4. DEPARTMENT-WISE JOB OPENINGS": """
        SELECT department,
               COUNT(*) AS total_jobs
        FROM job_openings
        GROUP BY department
        ORDER BY total_jobs DESC;
    """,

    "5. INTERVIEW SCORE ANALYSIS": """
        SELECT
            ROUND(AVG(score), 2) AS average_score,
            MAX(score) AS highest_score,
            MIN(score) AS lowest_score
        FROM interviews
        WHERE score IS NOT NULL;
    """,

    "6. OFFER ACCEPTANCE ANALYSIS": """
        SELECT offer_status,
               COUNT(*) AS total_offers
        FROM offers
        GROUP BY offer_status;
    """,

    "7. ACCEPTED OFFER SALARY ANALYSIS": """
        SELECT
            COUNT(*) AS accepted_offers,
            ROUND(AVG(salary), 2) AS average_salary,
            MAX(salary) AS highest_salary,
            MIN(salary) AS lowest_salary
        FROM offers
        WHERE offer_status = 'Accepted'
        AND salary IS NOT NULL;
    """,

    "8. INTERVIEWER-WISE ANALYSIS": """
        SELECT
            interviewer,
            COUNT(*) AS total_interviews,
            ROUND(AVG(score), 2) AS average_score
        FROM interviews
        WHERE interviewer IS NOT NULL
        GROUP BY interviewer
        ORDER BY total_interviews DESC;
    """,

    "9. JOB STATUS ANALYSIS": """
        SELECT status,
               COUNT(*) AS total_jobs
        FROM job_openings
        GROUP BY status
        ORDER BY total_jobs DESC;
    """,

    "10. INTERVIEW COUNT ANALYSIS": """
        SELECT
            interview_count,
            COUNT(*) AS total_applications
        FROM applications
        GROUP BY interview_count
        ORDER BY interview_count;
    """,

    "11. CANDIDATE RATING ANALYSIS": """
        SELECT
            ROUND(AVG(candidate_rating), 2) AS average_rating,
            MAX(candidate_rating) AS highest_rating,
            MIN(candidate_rating) AS lowest_rating,
            COUNT(candidate_rating) AS rated_applications
        FROM applications
        WHERE candidate_rating IS NOT NULL;
    """
}

# Execute all queries
for title, query in queries.items():

    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

# Close database connection
conn.close()

print("\nALL 11 SQL ANALYSES COMPLETED SUCCESSFULLY!")