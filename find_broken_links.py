#!/usr/bin/env python3
"""
Broken Link Checker for Cannabis Sites
Finds broken links on target cannabis sites that could be replaced with Weedstock content
"""

import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
from collections import deque
import json
from datetime import datetime
from pathlib import Path

# Configuration
WEEDSTOCK_URL = "https://weedstock.com"
WEEDSTOCK_CONTENT = {
    "cannabis stocks": "/tracker",
    "CURLF": "/tracker/CURLF",
    "GTBIF": "/tracker/GTBIF",
    "OGI": "/tracker/OGI",
    "CGC": "/tracker/CGC",
    "cannabis investing": "/",
    "marijuana stocks": "/",
    "cannabis market": "/",
    "rescheduling": "/",  # link to relevant article
    "280E tax": "/",  # link to relevant article
}
USER_AGENT = "Mozilla/5.0 (compatible; WeedstockBot/1.0; +http://weedstock.com/bot)"

class BrokenLinkFinder:
    def __init__(self, site_url):
        self.site_url = site_url
        self.checked_urls = set()
        self.broken_links = []
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
    
    def is_valid_url(self, url):
        """Check if URL should be checked"""
        if not url:
            return False
        parsed = urlparse(url)
        # Skip external URLs, anchors, mailto, tel
        if not parsed.netloc or parsed.netloc == urlparse(self.site_url).netloc:
            return True
        return False
    
    def check_url(self, url):
        """Check if a URL returns 404 or error"""
        try:
            response = self.session.get(url, timeout=10, allow_redirects=True)
            if response.status_code == 404:
                return False, response.status_code
            elif response.status_code >= 400:
                return False, response.status_code
            return True, response.status_code
        except requests.exceptions.RequestException:
            return False, "error"
    
    def find_links_on_page(self, url):
        """Extract all links from a page"""
        try:
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            links = []
            for a in soup.find_all('a', href=True):
                href = a['href']
                # Skip anchors, javascript, mailto
                if href.startswith(('#', 'javascript:', 'mailto:', 'tel:')):
                    continue
                full_url = urljoin(url, href)
                links.append(full_url)
            return list(set(links))
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return []
    
    def scan_site(self, max_pages=50):
        """Scan a site for broken links"""
        to_check = deque([self.site_url])
        checked = 0
        
        print(f"Scanning {self.site_url} for broken links...")
        
        while to_check and checked < max_pages:
            url = to_check.popleft()
            if url in self.checked_urls:
                continue
            
            self.checked_urls.add(url)
            checked += 1
            print(f"[{checked}/{max_pages}] Checking: {url[:60]}...")
            
            # Check if this URL itself is broken
            is_valid, status = self.check_url(url)
            if not is_valid:
                self.broken_links.append({
                    "url": url,
                    "status": status,
                    "found_on": None  # Would track which page linked to it
                })
                print(f"  ❌ Broken: {url} ({status})")
            
            # Find all links on page
            links = self.find_links_on_page(url)
            for link in links:
                if link not in self.checked_urls:
                    parsed = urlparse(link)
                    # Only follow internal links
                    if parsed.netloc == urlparse(self.site_url).netloc:
                        to_check.append(link)
        
        return self.broken_links
    
    def suggest_replacements(self):
        """Suggest Weedstock content to replace broken links"""
        suggestions = []
        for broken in self.broken_links:
            url_lower = broken["url"].lower()
            for keyword, replacement in WEEDSTOCK_CONTENT.items():
                if keyword in url_lower:
                    suggestions.append({
                        "broken_url": broken["url"],
                        "broken_status": broken["status"],
                        "suggested_replacement": f"{WEEDSTOCK_URL}{replacement}",
                        "reason": f"broken {keyword} link"
                    })
                    break
        return suggestions

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Find broken links on cannabis sites")
    parser.add_argument("site", help="Site URL to scan")
    parser.add_argument("--max", type=int, default=50, help="Max pages to scan")
    parser.add_argument("--output", help="Output file for results")
    
    args = parser.parse_args()
    
    finder = BrokenLinkFinder(args.site)
    broken = finder.scan_site(max_pages=args.max)
    
    print(f"\n=== Results ===")
    print(f"Pages checked: {len(finder.checked_urls)}")
    print(f"Broken links found: {len(broken)}")
    
    suggestions = finder.suggest_replacements()
    if suggestions:
        print(f"Replacement suggestions: {len(suggestions)}")
        for s in suggestions:
            print(f"  Replace: {s['broken_url']}")
            print(f"  With: {s['suggested_replacement']}\n")
    
    if args.output:
        results = {
            "scanned": args.site,
            "checked_count": len(finder.checked_urls),
            "broken_links": broken,
            "replacement_suggestions": suggestions,
            "timestamp": datetime.now().isoformat()
        }
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\nResults saved to {args.output}")

if __name__ == "__main__":
    main()
