import requests
from markdownify import markdownify as md
from bs4 import BeautifulSoup
import os
import re
from urllib.parse import urlparse

# List of URLs to convert
urls = [
    "https://rdi.berkeley.edu/agentx-agentbeats",
    "https://docs.agentbeats.dev/",
    "https://docs.agentbeats.dev/tutorial/",
    "https://www.youtube.com/watch?v=6xgb3ZgtFcQ",
    "https://agentbeats.dev/",
    "https://github.com/RDI-Foundation/agentbeats-tutorial",
    "https://github.com/RDI-Foundation/agent-template",
    "https://github.com/RDI-Foundation/green-agent-template",
    "https://docs.agentbeats.org/Blogs/blog-1/",
    "https://docs.agentbeats.org/Blogs/blog-2/",
    "https://docs.agentbeats.org/Blogs/blog-3/"
]

output_dir = "markdown_output"

def get_filename_from_url(url):
    parsed = urlparse(url)
    path = parsed.path.strip("/")
    if not path:
        return parsed.netloc.replace(".", "_") + ".md"
    
    # Clean up filename
    filename = re.sub(r'[^a-zA-Z0-9_\-]', '_', path)
    # limit length
    if len(filename) > 50:
        filename = filename[:50]
        
    return f"{parsed.netloc.replace('.', '_')}_{filename}.md"

def fetch_and_convert(url):
    try:
        print(f"Processing: {url}")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # Parse content to remove unwanted elements before conversion if accessible
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove scripts and styles
        for script in soup(["script", "style", "nav", "footer"]):
            script.decompose()

        # Convert to markdown
        # heading_style="ATX" uses # for headers instead of underlining
        markdown_content = md(str(soup), heading_style="ATX")
        
        # Post-processing cleanup (excessive newlines)
        markdown_content = re.sub(r'\n{3,}', '\n\n', markdown_content)
        
        return markdown_content
    except Exception as e:
        print(f"Error processing {url}: {e}")
        return None

def main():
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    for url in urls:
        markdown = fetch_and_convert(url)
        if markdown:
            filename = get_filename_from_url(url)
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Source: {url}\n\n")
                f.write(markdown)
            print(f"Saved to {filepath}")
        else:
            print(f"Failed to convert {url}")

if __name__ == "__main__":
    main()
