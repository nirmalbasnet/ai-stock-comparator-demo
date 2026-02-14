import ai_stock_comparator.utils.load_env  # noqa: F401
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from ai_stock_comparator.models.CompareRequest import StockCompareRequest

from ai_stock_comparator.utils.summarizer import summarizer
from ai_stock_comparator.utils.comparator import comparator
from ai_stock_comparator.utils.url_formatter import format_url
from ai_stock_comparator.utils.scraper import fetch_website_contents

app = FastAPI()


templates = Jinja2Templates(directory='src/ai_stock_comparator/pages')

@app.get('/', response_class=HTMLResponse)
def main(request: Request):
    return templates.TemplateResponse('index.html', {'request': request})

@app.post('/compare')
async def compare_stocks(request: StockCompareRequest):
    urls = format_url(request)
    
    stock_one_content = await fetch_website_contents(urls[0])
    stock_one_summary = summarizer(request.stockOne, stock_one_content)
  
    stock_two_content = await fetch_website_contents(urls[1])
    stock_two_summary = summarizer(request.stockTwo, stock_two_content)

    async def stream_comparison():
        if (stock_one_summary and stock_two_summary):
            stock_dict = [{
                'stock_name': request.stockOne.name,
                'content': stock_one_summary
            }, {
                'stock_name': request.stockTwo.name,
                'content': stock_two_summary
            }]
            
            # Stream the comparison from LLM
            for chunk in comparator(stock_dict):
                yield chunk
                    
        else:
            yield 'Something went wrong. Please try again later.'

    return StreamingResponse(stream_comparison(), media_type='text/plain')



