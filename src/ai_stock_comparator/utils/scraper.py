import asyncio
from playwright.async_api import async_playwright

async def fetch_website_contents(url):
    """
    Fetch content from a JavaScript-rendered website using Playwright.
    Handles Cloudflare protection and dynamic content loading.
    Returns truncated text content (up to 5000 chars).
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        
        try:
            # Navigate to the URL with increased timeout
            await page.goto(url, wait_until="networkidle", timeout=30000)
            
            # Wait for dynamic content to load (adjust selector based on actual site structure)
            # Wait a bit for JavaScript to execute
            await asyncio.sleep(2)
            
            # Extract text content, excluding scripts, styles, and navigation
            content = await page.evaluate("""() => {
                // Remove unwanted elements
                const unwanted = document.querySelectorAll('script, style, nav, header, footer, .cookie, .ad, .advertisement');
                unwanted.forEach(el => el.remove());
                
                // Get main content - try common containers
                const mainContent = document.querySelector('main, .main-content, #main, article, .content, [role="main"]');
                const target = mainContent || document.body;
                
                return target ? target.innerText : '';
            }""")
            
            return content[:5000].strip()
            
        except Exception as e:
            print(f"Error fetching {url}: {str(e)}")
            return f"Error: Could not fetch content from {url}"
        finally:
            await browser.close()