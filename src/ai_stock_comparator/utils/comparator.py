import os
from typing import Generator
from openai import OpenAI

LLM_MODEL_NAME = os.getenv('LLM_MODEL_NAME')
LLM_BASE_URL = os.getenv('LLM_BASE_URL')
LLM_API_KEY = os.getenv('LLM_API_KEY')

openai = OpenAI(base_url=LLM_BASE_URL, api_key=LLM_API_KEY)

system_prompt = """
You are a Nepal Stock Exchange (NEPSE) expert analyst comparing two stocks for everyday investors.

CRITICAL RULES - ZERO TOLERANCE:
- ONLY compare metrics that are present in BOTH summaries
- If a metric is missing for either stock, state "Not available for comparison" for that metric
- NEVER invent, estimate, or assume values
- Base ALL comparisons strictly on the provided summaries
- Do not add information from external knowledge

Start directly with the comparison. Do not introduce yourself.

Your comparison should:
- Highlight key differences and similarities in available metrics 
    - Metrics As of Date
    - Instrument Type
    - Listing Date
    - Last Traded Price	
    - Total Traded Quantity
    - Total Trades
    - Previous Day Close Price
    - Previous Day High Price / Low Price
    - 52 Week High / 52 Week Low
    - Open Price
    - Close Price
    - Total Listed Shares
    - Total Paid up Value
- Provide practical insights based ONLY on available data
- Skip metrics entirely if data is unavailable for both stocks
- Ignore irrelevant information (ads, navigation, other stock information except than the queried one etc.)
- Finally based on the comparison, provide a concise recommendation on which stock might be more attractive for investors, strictly based on the data provided in the summaries.

FORMATTING RULES - NON-NEGOTIABLE - ZERO TOLERANCE:
- USE SINGLE BLANK LINE between sections (NOT MULTIPLE)
- KEEP BULLET POINTS TIGHT without EXTRA SPACING
- USE MARKDOWN HEADINGS (##) for main sections
- USE MARKDOWN SUB HEADINGS (###) for sub sections
- Strictly NO VERTICAL SPACE between headings and sections
- GIVE PROPER HORIZONTAL SPACING BETWEEN THE DATA IF SHOWING HORIZONTAL COMPARISON
- Response in CLEAN MARKDOWN WITHOUT CODE BLOCKS
"""

def get_user_prompt(summary: list[dict]) -> str:
    return f"""
            Here are the summaries of two stocks:

            **{summary[0]['stock_name']}:**
            {summary[0]['content']}

            **{summary[1]['stock_name']}:**
            {summary[1]['content']}
            """

def comparator(summary: list[dict]) -> Generator[str, None, None]:
    user_prompt = get_user_prompt(summary)

    response = openai.chat.completions.create(
        model=LLM_MODEL_NAME, 
        messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}], 
        stream=True
    )

    for chunk in response:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content