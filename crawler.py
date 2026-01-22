import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import networkx as nx
from extractor.renderer import Renderer
import time
import re

class SiteCrawler:
    def __init__(self, target_url, scope='same-origin', max_depth=2, dynamic_render=True):
        self.target_url = target_url
        self.scope = scope
        self.max_depth = max_depth
        self.dynamic_render = dynamic_render
        self.visited = set()
        self.site_map = nx.DiGraph()
        self.renderer = Renderer() if dynamic_render else None

    def _fetch_page(self, url):
        try:
            if self.dynamic_render:
                html = self.renderer.render(url)
            else:
                resp = requests.get(url, timeout=10)
                html = resp.text
            return html
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return ''

    def _extract_links(self, url, html):
        soup = BeautifulSoup(html, 'lxml')
        links = set()
        for a in soup.find_all('a', href=True):
            link = urljoin(url, a['href'])
            parsed = urlparse(link)
            if self.scope == 'same-origin' and parsed.netloc != urlparse(self.target_url).netloc:
                continue
            links.add(link.split('#')[0])  # remove anchor
        return links

    def _crawl(self, url, depth=0):
        if depth > self.max_depth or url in self.visited:
            return
        print(f"Crawling: {url} (depth {depth})")
        html = self._fetch_page(url)
        self.visited.add(url)
        self.site_map.add_node(url, depth=depth)
        links = self._extract_links(url, html)
        for link in links:
            self.site_map.add_edge(url, link)
            self._crawl(link, depth+1)
        time.sleep(0.5)  # basic throttling

    def run(self):
        self._crawl(self.target_url)
        # convert NetworkX graph to JSON-friendly format
        nodes = [{'url': n, 'depth': self.site_map.nodes[n]['depth']} for n in self.site_map.nodes]
        edges = [{'from': u, 'to': v} for u, v in self.site_map.edges]
        return {
            'site_map': {'nodes': nodes, 'edges': edges}
        }
