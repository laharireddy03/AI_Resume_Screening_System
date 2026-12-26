
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# Load datasets
candidate_df = pd.read_csv("candidate_information.csv")
matching_df = pd.read_csv(
    "resume_matching_percentages.csv",
    index_col=0
)
ranking_df = pd.read_csv("candidate_rankings.csv")
skill_gap_df = pd.read_csv("skill_gap_analysis.csv")

# Dashboard title
st.title("AI-Powered Resume Screening System")
st.subheader("Resume and Job-Role Matching Dashboard")

st.divider()

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Candidates", len(candidate_df))
col2.metric("Total Job Roles", matching_df.shape[1])
col3.metric("Total Matches", matching_df.size)

st.divider()

# Candidate matching
st.header("Candidate Job Matching")

st.dataframe(
    matching_df.round(2),
    width="stretch"
)

# Candidate rankings
st.header("Candidate Rankings")

selected_job = st.selectbox(
    "Select Job Role",
    ranking_df["job_role"].dropna().unique()
)

job_ranking = ranking_df[
    ranking_df["job_role"] == selected_job
].sort_values("rank")

st.dataframe(
    job_ranking,
    width="stretch"
)

# Candidate details
st.header("Candidate Details")

selected_resume = st.selectbox(
    "Select Candidate Resume",
    candidate_df["resume_file"].dropna().unique()
)

candidate = candidate_df[
    candidate_df["resume_file"] == selected_resume
].iloc[0]

st.write("**Candidate Name:**", candidate["candidate_name"])
st.write("**Email:**", candidate["email"])
st.write("**Phone:**", candidate["phone"])
st.write("**Education:**", candidate["education"])
st.write("**Experience:**", candidate["experience"])
st.write("**Skills:**", candidate["skills"])

# Skill gap analysis
st.header("Skill Gap Analysis")

candidate_gaps = skill_gap_df[
    skill_gap_df["resume_file"] == selected_resume
]

st.dataframe(
    candidate_gaps,
    width="stretch"
)

# Matching chart
st.header("Candidate Matching Chart")

fig, ax = plt.subplots(figsize=(12, 5))

matching_df.plot(
    kind="bar",
    ax=ax
)

ax.set_xlabel("Candidate Resume")
ax.set_ylabel("Matching Percentage")
ax.set_title("Candidate Job Matching Percentages")

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

st.success("Resume Screening Dashboard Loaded Successfully!")
