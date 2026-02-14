import os
from ai_stock_comparator.models.CompareRequest import StockCompareRequest

NEPSE_COMPANY_DETAILS_URL = os.getenv('NEPSE_COMPANY_DETAILS_URL')

def format_url(request: StockCompareRequest) -> list[str]:
    """
    Format a URL for comparing two stocks based on the request data.
    """
    stock_one_id = request.stockOne.id
    stock_two_id = request.stockTwo.id
    return [f"""{NEPSE_COMPANY_DETAILS_URL}/{stock_one_id}""", f"""{NEPSE_COMPANY_DETAILS_URL}/{stock_two_id}"""]
