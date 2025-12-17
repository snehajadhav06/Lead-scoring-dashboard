import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lead Scoring Dashboard", layout="wide")

st.title("🔬 3D In-Vitro Lead Intelligence Dashboard")
st.caption("Business-driven lead identification, enrichment & ranking")

# Load data
df = pd.read_csv("leads.csv")

# Scoring function
def calculate_score(row):
    score = 0

    # Role Fit
    if any(keyword in row["title"] for keyword in ["Director", "Head", "VP"]):
        score += 30

    # Scientific Intent
    if row["published_recent_paper"]:
        score += 40

    # Company Intent
    if row["company_funded"]:
        score += 20

    # Keyword relevance
    if any(k in row["keywords"] for k in ["3D", "Liver", "Hepatic"]):
        score += 10

    # Location hub
    if row["location"] in ["Boston", "Cambridge", "Basel"]:
        score += 10

    return min(score, 100)

# Apply scoring
df["Probability Score"] = df.apply(calculate_score, axis=1)

# Rank leads
df = df.sort_values(by="Probability Score", ascending=False)
df["Rank"] = range(1, len(df) + 1)

# Search
search = st.text_input("🔍 Search by Title, Company or Location")

if search:
    df = df[df.apply(lambda row: search.lower() in row.astype(str).str.lower().to_string(), axis=1)]

# Display table
st.dataframe(
    df[[
        "Rank",
        "Probability Score",
        "name",
        "title",
        "company",
        "location"
    ]],
    use_container_width=True
)

# Export
csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download CSV",
    csv,
    "ranked_leads.csv",
    "text/csv"
)

st.success("Leads ranked successfully. High score = high intent 🚀")
