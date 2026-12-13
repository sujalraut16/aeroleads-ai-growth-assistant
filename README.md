# B2B SEO Opportunity Research Assistant

A small, transparent prototype for prioritizing B2B SEO content opportunities and creating content briefs. It is designed as a portfolio experiment relevant to AeroLeads' B2B contact-data product.

## What it does
- Loads an editable list of keyword ideas.
- Scores each idea using visible, manually editable inputs.
- Ranks opportunities.
- Creates a downloadable content brief.
- Includes a prompt pack for AI-assisted research, clustering, drafting, fact-checking, and reporting.

## Important limitations
- The sample keyword list is a hypothesis set, not verified keyword research.
- Scores are heuristic priorities, not actual search volume, keyword difficulty, ranking probability, or traffic forecasts.
- The app does not connect to AeroLeads, Google Search Console, Google Analytics, keyword APIs, or CRM systems.
- It does not scrape websites, send outreach, publish pages, or run background agents.
- No growth results have been measured by this prototype.

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the app:
   `streamlit run app.py`
6. Open the local URL shown in the terminal (usually http://localhost:8501).

## Suggested practical workflow
1. Review AeroLeads' public product pages and documentation.
2. Replace the sample keywords with a researched list.
3. Edit relevance, difficulty, business value, and content fit scores.
4. Download the ranked CSV.
5. Generate a content brief for the top opportunity.
6. Use the prompts in `prompts/` with ChatGPT, Claude, Gemini, or another AI tool.
7. Fact-check the draft against official sources before publication.
8. If access to analytics is granted, measure impressions, clicks, CTA clicks, and signups after publishing.

## Suggested GitHub repository description
A transparent AI-assisted B2B SEO research prototype that ranks content opportunities and generates evidence-aware briefs.

## License
For portfolio and learning use. Review third-party site terms and privacy requirements before collecting or processing data.
