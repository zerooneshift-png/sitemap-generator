"""
Sitemap Generator - Create XML sitemaps for SEO.
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime
import sys

class SitemapGenerator:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.pages = set()

    def crawl(self, max_pages: int = 100):
        to_visit = [self.base_url]
        while to_visit and len(self.pages) < max_pages:
            url = to_visit.pop(0)
            if url in self.pages: continue
            try:
                r = requests.get(url, timeout=10)
                self.pages.add(url)
                soup = BeautifulSoup(r.text, "html.parser")
                for a in soup.find_all("a", href=True):
                    h = a["href"]
                    if h.startswith("#") or h.startswith("mailto:"): continue
                    full = urljoin(url, h)
                    if full.startswith(self.base_url) and full not in self.pages:
                        to_visit.append(full)
            except: continue
        print(f"Crawled {len(self.pages)} pages")

    def generate(self, output: str = "sitemap.xml"):
        urls = [f"  <url>\n    <loc>{p}</loc>\n    <lastmod>{datetime.now().date()}</lastmod>\n  </url>" for p in sorted(self.pages)]
        xml = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{\"\n\".join(urlls)}\n</urlset>'
        with open(output, "w") as f: f.write(xml)
        print(f"Sitemap: {output}")

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    g = SitemapGenerator(url)
    g.crawl(); g.generate()
