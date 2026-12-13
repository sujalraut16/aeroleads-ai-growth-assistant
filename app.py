import streamlit as st
import pandas as pd
from io import StringIO

st.set_page_config(page_title="B2B SEO Opportunity Research Assistant", page_icon="📈", layout="wide")

st.title("B2B SEO Opportunity Research Assistant")
st.caption("A transparent, AI-assisted growth experiment prototype for B2B contact-data products.")

st.info(
    "This prototype ranks keyword opportunities using editable heuristic inputs. "
    "It does not access AeroLeads systems, scrape search engines, publish content, or measure live traffic."
)

DEFAULT = pd.DataFrame([
    {"keyword":"B2B contact database","intent":"Commercial","relevance":5,"difficulty":4,"business_value":5,"content_fit":5,"notes":"Core product category"},
    {"keyword":"how to find decision makers at companies","intent":"Informational","relevance":5,"difficulty":3,"business_value":4,"content_fit":5,"notes":"Educational guide with product workflow"},
    {"keyword":"email finder for sales teams","intent":"Commercial","relevance":5,"difficulty":4,"business_value":5,"content_fit":5,"notes":"High-intent product use case"},
    {"keyword":"B2B data enrichment tool","intent":"Commercial","relevance":5,"difficulty":4,"business_value":5,"content_fit":5,"notes":"Directly related to enrichment workflow"},
    {"keyword":"lead generation for recruiting agencies","intent":"Informational","relevance":4,"difficulty":3,"business_value":3,"content_fit":4,"notes":"Potential vertical-specific use case"},
    {"keyword":"CRM contact enrichment","intent":"Commercial","relevance":5,"difficulty":3,"business_value":5,"content_fit":5,"notes":"Connects data enrichment with CRM workflows"},
    {"keyword":"sales prospecting checklist","intent":"Informational","relevance":4,"difficulty":2,"business_value":3,"content_fit":4,"notes":"Useful downloadable checklist"},
    {"keyword":"AeroLeads alternatives","intent":"Comparison","relevance":5,"difficulty":4,"business_value":5,"content_fit":4,"notes":"Comparison page; requires balanced factual research"},
    {"keyword":"how to verify business email addresses","intent":"Informational","relevance":5,"difficulty":3,"business_value":4,"content_fit":5,"notes":"Educational content around email status and data quality"},
    {"keyword":"B2B prospecting tools for small businesses","intent":"Commercial","relevance":5,"difficulty":4,"business_value":4,"content_fit":5,"notes":"Audience-specific buying guide"},
])

def score_row(row):
    intent_weight = {"Commercial": 1.0, "Comparison": 0.95, "Informational": 0.75, "Navigational": 0.6}
    intent_score = intent_weight.get(str(row["intent"]), 0.7)
    # Higher difficulty lowers the score. Inputs use 1-5 scales.
    difficulty_factor = (6 - float(row["difficulty"])) / 5
    raw = (
        float(row["relevance"]) * 0.30
        + float(row["business_value"]) * 0.30
        + float(row["content_fit"]) * 0.20
        + (float(row["relevance"]) * intent_score) * 0.20
    ) * difficulty_factor
    return round(raw * 20, 1)

def brief_for(row):
    intent = row["intent"]
    if intent == "Commercial":
        structure = ["Problem and target audience", "Key capabilities to evaluate", "Workflow walkthrough", "Selection checklist", "Relevant product CTA"]
    elif intent == "Comparison":
        structure = ["Comparison criteria", "Verified feature-by-feature table", "Best-fit use cases", "Limitations and caveats", "Transparent next step"]
    else:
        structure = ["Definition and context", "Step-by-step process", "Common mistakes", "Practical checklist", "Relevant product workflow"]
    return f"""# Content brief: {row['keyword']}

**Search intent:** {intent}  
**Opportunity score:** {score_row(row)}/100  
**Why it may fit:** {row['notes']}

## Intended reader
B2B sales, marketing, recruiting, or revenue-operations professionals researching contact discovery and prospecting workflows.

## Suggested outline
""" + "\n".join(f"{i}. {x}" for i, x in enumerate(structure, 1)) + """

## Evidence required before publication
- Confirm every product feature against current AeroLeads documentation.
- Use screenshots or demonstrations only when permission and access are available.
- Do not promise guaranteed email deliverability or complete data coverage.
- Distinguish illustrative examples from real customer results.
- Add sources and a last-reviewed date.

## Measurement plan
- Organic impressions and clicks for the target query cluster.
- Search result click-through rate.
- Engaged visits to the page.
- Clicks on the relevant product CTA.
- Signups or qualified enquiries attributable to the page, if analytics access is available.

## Drafting prompt
Use the prompt pack in `prompts/` to turn this brief into a sourced, human-reviewed draft.
"""

st.subheader("1. Edit or upload keyword ideas")
uploaded = st.file_uploader("Upload a CSV with columns: keyword,intent,relevance,difficulty,business_value,content_fit,notes", type=["csv"])
if uploaded:
    try:
        df = pd.read_csv(uploaded)
    except Exception as e:
        st.error(f"Could not read CSV: {e}")
        df = DEFAULT.copy()
else:
    df = DEFAULT.copy()

required = ["keyword","intent","relevance","difficulty","business_value","content_fit","notes"]
missing = [c for c in required if c not in df.columns]
if missing:
    st.error("Missing columns: " + ", ".join(missing))
    df = DEFAULT.copy()

edited = st.data_editor(
    df[required],
    num_rows="dynamic",
    use_container_width=True,
    column_config={
        "intent": st.column_config.SelectboxColumn(options=["Informational","Commercial","Comparison","Navigational"]),
        "relevance": st.column_config.NumberColumn(min_value=1,max_value=5,step=1),
        "difficulty": st.column_config.NumberColumn(min_value=1,max_value=5,step=1),
        "business_value": st.column_config.NumberColumn(min_value=1,max_value=5,step=1),
        "content_fit": st.column_config.NumberColumn(min_value=1,max_value=5,step=1),
    }
)

if not edited.empty:
    results = edited.copy()
    results["opportunity_score"] = results.apply(score_row, axis=1)
    results = results.sort_values("opportunity_score", ascending=False).reset_index(drop=True)

    st.subheader("2. Ranked opportunities")
    st.dataframe(results, use_container_width=True, hide_index=True)
    st.caption("Scoring is a prioritization heuristic, not measured keyword volume, ranking difficulty, or forecast traffic.")

    csv = results.to_csv(index=False).encode("utf-8")
    st.download_button("Download ranked opportunities (CSV)", csv, "ranked_keyword_opportunities.csv", "text/csv")

    st.subheader("3. Generate a content brief")
    options = results["keyword"].tolist()
    selected = st.selectbox("Choose a keyword", options)
    chosen = results[results["keyword"] == selected].iloc[0]
    brief = brief_for(chosen)
    st.markdown(brief)
    st.download_button("Download content brief (Markdown)", brief, "content_brief.md", "text/markdown")

st.divider()
st.subheader("Experiment integrity")
st.write(
    "This tool creates a prioritized research queue and content briefs. "
    "Keyword scores are based on manually supplied assumptions. Validate search demand, competition, "
    "SERP intent, and product claims with reliable sources before publishing."
)
