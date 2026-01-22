import os
from jinja2 import Environment, FileSystemLoader

class ScaffoldGenerator:
    def __init__(self, blueprint, stack='vanilla'):
        self.blueprint = blueprint
        self.stack = stack
        self.out_dir = f'scaffold/{stack}'
        os.makedirs(self.out_dir, exist_ok=True)
        self.env = Environment(loader=FileSystemLoader('templates'))

    def generate(self):
crawler.py
initiate.py
nextpage.tsx
renderer.py
scaffold.py
templates.index.html
import React from 'react';

export default function Page() {
  return (
    <div>
      <h1>Placeholder for {{ url }}</h1>
      <p>Depth: {{ depth }}</p>
    </div>
  );
}
        if self.stack == 'vanilla':
            self._generate_vanilla()
        elif self.stack == 'react-next':
            self._generate_react_next()

    def _generate_vanilla(self):
        template = self.env.get_template('vanilla_index.html')
        pages = self.blueprint['site_map']['nodes']
        for node in pages:
            filename = os.path.join(self.out_dir, self._safe_filename(node['url']) + '.html')
            with open(filename, 'w') as f:
                f.write(template.render(url=node['url'], depth=node['depth']))

    def _generate_react_next(self):
        # Simplified: create pages/app structure
        pages_dir = os.path.join(self.out_dir, 'app')
        os.makedirs(pages_dir, exist_ok=True)
        template = self.env.get_template('next_page.tsx')
        for node in self.blueprint['site_map']['nodes']:
            page_file = os.path.join(pages_dir, self._safe_filename(node['url']) + '.tsx')
            with open(page_file, 'w') as f:
                f.write(template.render(url=node['url']))

    def _safe_filename(self, url):
        return url.replace('https://', '').replace('http://', '').replace('/', '_')
