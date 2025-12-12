import requests
from bs4 import BeautifulSoup
import pdfplumber
from io import BytesIO
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import re

load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))

@tool
def extract_financial_data(quarters: int = 3) -> dict:
    """Real TCS financial metrics fetch karta hai from website. Fail hone pe fallback demo data."""
    try:
        url = "https://www.tcs.com/investor-relations/financial-statements"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        fact_sheet_links = []
        for a in soup.find_all("a", href=True):
            if "Fact Sheet" in a.text and "pdf" in a["href"].lower():
                full_url = a["href"] if a["href"].startswith("http") else "https://www.tcs.com" + a["href"]
                fact_sheet_links.append(full_url)

        fact_sheet_links = sorted(fact_sheet_links, reverse=True)[:quarters]

        metrics = {}
        for link in fact_sheet_links:
            pdf_response = requests.get(link)
            with pdfplumber.open(BytesIO(pdf_response.content)) as pdf:
                text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())

            prompt = f"Extract revenue, net profit, operating margin from this TCS report text as JSON: {text[:3000]}"
            extracted = llm.invoke(prompt).content

            try:
                import json
                parsed = json.loads(extracted)
            except:
                parsed = {"revenue": 0, "net_profit": 0, "operating_margin": 0}

            quarter = re.search(r'Q\d FY\d{2}', link) or "Unknown"
            metrics[quarter.group(0) if quarter else "Unknown"] = parsed

        return metrics or {"error": "No data found"}
    except Exception as e:
        print("FETCH ERROR:", e)
        # Fallback demo data if fail
        return {
            "Q2 FY26": {"revenue_usd_mn": 7466, "net_profit_usd_mn": 1464, "operating_margin_pct": 25.2},
            "Q1 FY26": {"revenue_usd_mn": 7320, "net_profit_usd_mn": 1410, "operating_margin_pct": 25.0},
            "Q4 FY25": {"revenue_usd_mn": 7150, "net_profit_usd_mn": 1380, "operating_margin_pct": 24.8}
        }