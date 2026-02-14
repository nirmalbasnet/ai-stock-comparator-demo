# AI Stock Comparator

An intelligent stock comparison tool for the Nepal Stock Exchange (NEPSE) that uses AI to analyze and compare stocks. The application scrapes stock data from NEPSE, summarizes key metrics using Large Language Models (LLMs), and provides clear, actionable comparisons to help investors make informed decisions.

## Features

- **Stock Data Scraping**: Automatically fetches real-time stock data from NEPSE
- **AI-Powered Summarization**: Uses LLMs to extract and summarize key metrics from stock data
- **Intelligent Comparison**: Compares two stocks side-by-side with AI-generated insights
- **Real-time Streaming**: Streams comparison results in real-time for better user experience
- **Simple UI**: Simple UI to start with

## Tech Stack

- **Backend**: FastAPI (Python 3.12+)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **AI/LLM**: OpenAI-compatible API (supports OpenAI, local models via Ollama, etc.)
- **Web Scraping**: BeautifulSoup4, Requests
- **Templating**: Jinja2

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.12 or higher** - [Download Python](https://www.python.org/downloads/)
- **uv** (Python package manager) - [Install uv](https://docs.astral.sh/uv/getting-started/installation/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **LLM API Access** - OpenAI API key or a local LLM server (e.g., Ollama)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/nirmalbasnet/ai-stock-comparator.git
cd ai-stock-comparator
```

### 2. Set Up Virtual Environment

Using `uv` (recommended):

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
uv pip install -e .
```

This will install all required packages:

- `fastapi` - Web framework
- `uvicorn[standard]` - ASGI server
- `openai` - LLM client
- `beautifulsoup4` (bs4) - Web scraping
- `requests` - HTTP client
- `jinja2` - Template engine

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```bash
touch .env
```

Add the following environment variables to your `.env` file:

```env
# LLM Configuration
LLM_MODEL_NAME=gpt-4o-mini
LLM_BASE_URL=http://localhost:11434/v1
LLM_API_KEY=your-api-key-here

# NEPSE Configuration
NEPSE_COMPANY_DETAILS_URL=https://www.nepalstock.com.np/company/detail
```

#### Environment Variables Explained

| Variable                    | Description                     | Example                                                               |
| --------------------------- | ------------------------------- | --------------------------------------------------------------------- |
| `LLM_MODEL_NAME`            | The LLM model to use            | `gpt-4o-mini`, `gpt-4`, `llama3.2`                                    |
| `LLM_BASE_URL`              | Base URL for the LLM API        | `https://api.openai.com/v1` or `http://localhost:11434/v1` for Ollama |
| `LLM_API_KEY`               | Your API key for authentication | Your API key or `ollama` for local models                             |
| `NEPSE_COMPANY_DETAILS_URL` | NEPSE company details page URL  | `https://www.nepalstock.com.np/company/detail`                        |

#### Using Local LLMs (Ollama)

Set up local LLM:

1. Install [Ollama](https://ollama.ai/)
2. Pull a model: `ollama pull <MODEL_NAME>`
3. Run a model: `ollama run <MODEL_NAME>`
4. Update your `.env`:

```env
LLM_MODEL_NAME=<MODEL_NAME>
LLM_BASE_URL=http://localhost:11434/v1
LLM_API_KEY=ollama // it can be any string
```

## Running the Application

Start the server with auto-reload:

```bash
uv run uvicorn src.ai_stock_comparator.main:app --reload
```

### Access the Application

Once the server is running, open your browser and navigate to:

```
http://localhost:8000
```

## Project Structure

```
ai-stock-comparator/
├── src/
│   └── ai_stock_comparator/
│       ├── __init__.py
│       ├── main.py                    # FastAPI application entry point
│       ├── models/
│       │   └── CompareRequest.py      # Pydantic models for request validation
│       ├── pages/
│       │   └── index.html             # Frontend UI
│       └── utils/
│           ├── comparator.py          # AI-powered stock comparison logic
│           ├── load_env.py            # Environment variable loader
│           ├── scraper.py             # Web scraping functionality
│           ├── summarizer.py          # AI-powered stock summarization
│           └── url_formatter.py       # URL formatting utilities
├── .env                               # Environment configuration (create this)
├── pyproject.toml                     # Project dependencies and metadata
└── README.md                          # This file
```

## How It Works

1. **User Selection**: User selects two stocks from the Nepal Stock Exchange
2. **Data Fetching**: Application scrapes stock data from NEPSE website
3. **AI Summarization**: LLM extracts and summarizes key metrics for each stock
4. **AI Comparison**: LLM compares the two stocks and provides insights
5. **Streaming Response**: Results are streamed to the frontend in real-time

## API Endpoints

### `GET /`

Returns the main HTML page with the stock comparison interface.

### `POST /compare`

Compares two stocks and streams the comparison results.

**Request Body:**

```json
{
  "stockOne": {
    "stockId": 178,
    "stockName": "Nepal Life Insurance Co. Ltd."
  },
  "stockTwo": {
    "stockId": 9199,
    "stockName": "Reliable Nepal Life Insurance Limited"
  }
}
```

**Response:** Streams markdown-formatted comparison text

## Usage Example

1. Open the application in your browser
2. Select the first stock from the "Stock 1" dropdown
3. Select the second stock from the "Stock 2" dropdown
4. Click the "Compare" button
5. View the real-time streaming comparison results

## Troubleshooting

### Common Issues

**Issue: `ModuleNotFoundError: No module named 'ai_stock_comparator'`**

- Solution: Make sure you installed the package with `uv pip install -e .`

**Issue: `openai.AuthenticationError: Invalid API key`**

- Solution: Check your `.env` file and ensure `LLM_API_KEY` is set correctly

**Issue: `Connection error when connecting to LLM`**

- Solution: Verify `LLM_BASE_URL` is correct and the service is running

**Issue: `422 Unprocessable Entity` when comparing stocks**

- Solution: Ensure the request body format matches the expected schema (object with `stockOne` and `stockTwo`, not an array)

**Issue: Stock data not loading**

- Solution: Check if NEPSE website is accessible and `NEPSE_COMPANY_DETAILS_URL` is correct

## Development

### Adding New Stocks

To add more stocks to the dropdown, edit [index.html](src/ai_stock_comparator/pages/index.html) and add new `<option>` elements:

```html
<option value="STOCK_ID">Stock Name</option>
```

### Modifying AI Prompts

- Edit [summarizer.py](src/ai_stock_comparator/utils/summarizer.py) to change summarization behavior
- Edit [comparator.py](src/ai_stock_comparator/utils/comparator.py) to modify comparison logic

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Data sourced from [Nepal Stock Exchange (NEPSE)](https://www.nepalstock.com.np)
- Built with FastAPI and OpenAI-compatible LLM APIs

## Support

For issues, questions, or contributions, please open an issue on the GitHub repository.
