"""
Script to download Observer Everyman crossword PDFs
"""
import requests
from bs4 import BeautifulSoup
from pathlib import Path
import time
from urllib.parse import urljoin
import re

# Configuration
BASE_URL = "https://observer.co.uk"
CROSSWORDS_PAGE = "https://observer.co.uk/topics/everyman/40"
DOWNLOAD_DIR = Path("observer_crosswords")
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def create_download_directory():
    """Create directory for downloaded crosswords"""
    DOWNLOAD_DIR.mkdir(exist_ok=True)
    print(f"Download directory: {DOWNLOAD_DIR.absolute()}")

def fetch_crossword_links(page_url):
    """
    Fetch all crossword article links from the main page
    Returns: list of URLs
    """
    print(f"\nFetching crossword links from: {page_url}")
    
    try:
        response = requests.get(page_url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all crossword article links
        # Adjust the selector based on the page structure
        crossword_links = []
        
        # Try to find article links - this may need adjustment based on actual HTML
        articles = soup.find_all('a', href=re.compile(r'/crosswords/'))
        
        if not articles:
            # Try alternative selectors
            articles = soup.find_all('a', href=True)
            articles = [a for a in articles if 'everyman' in a['href'].lower() or 'crossword' in a['href'].lower()]
        
        for article in articles:
            href = article.get('href')
            if href:
                full_url = urljoin(BASE_URL, href)
                if full_url not in crossword_links:
                    crossword_links.append(full_url)
        
        print(f"Found {len(crossword_links)} crossword links")
        return crossword_links
    
    except Exception as e:
        print(f"Error fetching crossword links: {e}")
        return []

def fetch_pdf_from_crossword_page(crossword_url):
    """
    Fetch the PDF link from an individual crossword page
    Returns: PDF URL or None
    """
    print(f"\nFetching PDF from: {crossword_url}")
    
    try:
        response = requests.get(crossword_url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Look for PDF links - common patterns
        pdf_link = None
        
        # Method 1: Direct PDF link
        pdf_links = soup.find_all('a', href=re.compile(r'\.pdf$', re.IGNORECASE))
        if pdf_links:
            pdf_link = pdf_links[0].get('href')
        
        # Method 2: Link with "PDF" text
        if not pdf_link:
            for link in soup.find_all('a', href=True):
                if 'pdf' in link.text.lower() or 'download' in link.text.lower():
                    if '.pdf' in link['href'].lower():
                        pdf_link = link['href']
                        break
        
        # Method 3: Button or div with PDF link
        if not pdf_link:
            buttons = soup.find_all(['button', 'div'], text=re.compile(r'pdf', re.IGNORECASE))
            for button in buttons:
                parent_link = button.find_parent('a')
                if parent_link and parent_link.get('href'):
                    pdf_link = parent_link['href']
                    break
        
        if pdf_link:
            pdf_url = urljoin(BASE_URL, pdf_link)
            print(f"Found PDF: {pdf_url}")
            return pdf_url
        else:
            print("No PDF link found on this page")
            return None
    
    except Exception as e:
        print(f"Error fetching PDF link: {e}")
        return None

def download_pdf(pdf_url, crossword_url):
    """
    Download a PDF file
    Returns: True if successful, False otherwise
    """
    try:
        # Extract a meaningful filename from the URL
        filename = pdf_url.split('/')[-1]
        
        # If filename isn't descriptive, try to extract date or ID from crossword URL
        if not filename.endswith('.pdf') or filename == 'crossword.pdf':
            # Try to extract date or identifier from crossword URL
            match = re.search(r'/(\d{4}/\w+/\d{2})', crossword_url)
            if match:
                date_str = match.group(1).replace('/', '-')
                filename = f"everyman_{date_str}.pdf"
            else:
                # Use timestamp as fallback
                filename = f"everyman_{int(time.time())}.pdf"
        
        filepath = DOWNLOAD_DIR / filename
        
        # Check if already downloaded
        if filepath.exists():
            print(f"Already downloaded: {filename}")
            return True
        
        print(f"Downloading: {filename}")
        
        response = requests.get(pdf_url, headers=HEADERS, timeout=30)
        response.raise_for_status()
        
        # Verify it's actually a PDF
        if not response.content.startswith(b'%PDF'):
            print(f"Warning: Downloaded file doesn't appear to be a PDF")
            return False
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Successfully downloaded: {filename} ({len(response.content)} bytes)")
        return True
    
    except Exception as e:
        print(f"Error downloading PDF: {e}")
        return False

def main():
    """Main execution function"""
    print("=" * 60)
    print("Observer Everyman Crossword Downloader")
    print("=" * 60)
    
    create_download_directory()
    
    # Step 1: Get all crossword links
    crossword_links = fetch_crossword_links(CROSSWORDS_PAGE)
    
    if not crossword_links:
        print("\nNo crossword links found. The page structure may have changed.")
        print("Please check the URL manually and update the script selectors.")
        return
    
    # Step 2: Process each crossword
    successful_downloads = 0
    failed_downloads = 0
    
    for i, crossword_url in enumerate(crossword_links, 1):
        print(f"\n[{i}/{len(crossword_links)}] Processing crossword...")
        
        # Get PDF link from crossword page
        pdf_url = fetch_pdf_from_crossword_page(crossword_url)
        
        if pdf_url:
            # Download the PDF
            if download_pdf(pdf_url, crossword_url):
                successful_downloads += 1
            else:
                failed_downloads += 1
        else:
            failed_downloads += 1
        
        # Be polite - add a small delay between requests
        time.sleep(1)
    
    # Summary
    print("\n" + "=" * 60)
    print("DOWNLOAD SUMMARY")
    print("=" * 60)
    print(f"Total crosswords found: {len(crossword_links)}")
    print(f"Successfully downloaded: {successful_downloads}")
    print(f"Failed: {failed_downloads}")
    print(f"Files saved to: {DOWNLOAD_DIR.absolute()}")
    print("=" * 60)

if __name__ == "__main__":
    main()
