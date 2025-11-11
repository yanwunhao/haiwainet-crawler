import requests
from bs4 import BeautifulSoup


def fetch_html(url):
    """
    Fetch HTML content from a given URL

    Args:
        url: The URL to fetch content from

    Returns:
        tuple: (status_code, html_content)
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = response.apparent_encoding
        return response.status_code, response.text
    except Exception as e:
        print(f"Error: {e}")
        return None, None


def save_to_file(content, filename="output.html"):
    """
    Save content to a file

    Args:
        content: The content to save
        filename: The output filename
    """
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Content saved to {filename}")


def parse_html(html_content):
    """
    Parse HTML content with BeautifulSoup

    Args:
        html_content: The HTML content to parse

    Returns:
        BeautifulSoup object
    """
    soup = BeautifulSoup(html_content, "html.parser")
    return soup


def extract_info(soup):
    """
    Extract useful information from the parsed HTML

    Args:
        soup: BeautifulSoup object

    Returns:
        dict: Extracted information
    """
    info = {}

    # Extract title
    title_tag = soup.find("title")
    info["title"] = title_tag.text if title_tag else "No title found"

    # Extract meta description
    meta_desc = soup.find("meta", attrs={"name": "description"})
    info["description"] = meta_desc["content"] if meta_desc else "No description found"

    # Extract all news article links
    news_links = []
    for link in soup.find_all("a", href=True):
        href = link["href"]
        if "haiwainet.cn" in href and ("/n/" in href or "news" in href):
            news_links.append({"text": link.get_text(strip=True), "url": href})

    info["news_count"] = len(news_links)
    info["news_links"] = news_links[:10]  # First 10 news links

    return info


if __name__ == "__main__":
    url = "https://www.haiwainet.cn/?v=1"

    print(f"Fetching content from: {url}")
    status_code, html_content = fetch_html(url)

    if status_code and html_content:
        print(f"Status Code: {status_code}")
        print(f"Content Length: {len(html_content)} characters")

        # Save to file
        save_to_file(html_content, "haiwainet.html")

        # Parse HTML with BeautifulSoup
        print("\n--- Parsing HTML with BeautifulSoup ---")
        soup = parse_html(html_content)

        # Extract information
        print("\n--- Extracting Information ---")
        info = extract_info(soup)

        print(f"\nTitle: {info['title']}")
        print(f"\nDescription: {info['description']}")
        print(f"\nTotal news links found: {info['news_count']}")
        print("\nFirst 10 news articles:")
        for i, news in enumerate(info["news_links"], 1):
            print(f"{i}. {news['text'][:50]}...")
            print(f"   URL: {news['url']}")
    else:
        print("Failed to fetch content")
