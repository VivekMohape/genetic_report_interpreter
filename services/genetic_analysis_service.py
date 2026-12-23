import streamlit as st
import instructor
from openai import OpenAI
from datetime import date
from models.genetic_report import GeneticReportResponse

# Groq is OpenAI-compatible, but the client calls OpenAI unless base_url is set.
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# Load your API key from Streamlit secrets
client = instructor.from_openai(
    OpenAI(api_key=st.secrets["GROQ_API_KEY"], base_url=GROQ_BASE_URL)
)

def analyze_genetic_report(report_text: str, report_id: str) -> GeneticReportResponse:
    messages = [
        {"role": "system", "content": "You are a medical genomics assistant. Return structured data on variants."},
        {"role": "user", "content": f"Interpret this genetic report:\n\n{report_text}"}
    ]

    result = client.chat.completions.create(
        # Hard-coded model
        model="openai/gpt-oss-120b",
        response_model=GeneticReportResponse,
        messages=messages
    )

    result.interpretation_date = str(date.today())
    result.report_id = report_id
    # instructor returns a wrapped subclass that st.cache_data cannot pickle, so convert it
    # back to the plain model.
    return GeneticReportResponse.model_validate(result.model_dump())
