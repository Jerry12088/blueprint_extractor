import click
from extractor.crawler import SiteCrawler
from extractor.scaffold import ScaffoldGenerator

@click.command()
@click.option('--target_url', required=True, help='Root URL to start crawling')
@click.option('--scope', default='same-origin', help='same-origin | same-domain | allowlist | single-page')
@click.option('--max_depth', default=2, help='Crawl depth limit')
@click.option('--dynamic_render', default=True, type=bool, help='Use headless rendering')
@click.option('--generate_scaffold', default=False, type=bool, help='Generate scaffold')
@click.option('--scaffold_stack', default='vanilla', help='vanilla | react-next | vue-nuxt | sveltekit | astro | django')
def main(target_url, scope, max_depth, dynamic_render, generate_scaffold, scaffold_stack):
    print(f"Starting crawl: {target_url}")
    
    crawler = SiteCrawler(
        target_url=target_url,
        scope=scope,
        max_depth=max_depth,
        dynamic_render=dynamic_render
    )
    blueprint = crawler.run()
    
    print(f"Blueprint extraction complete. Pages found: {len(blueprint['site_map']['nodes'])}")
    
    if generate_scaffold:
        scaffold_gen = ScaffoldGenerator(
            blueprint=blueprint,
            stack=scaffold_stack
        )
        scaffold_gen.generate()
        print(f"Scaffold generated in /scaffold/{scaffold_stack}")

if __name__ == '__main__':
    main()
