import os
project = 'Linux Mint România – Documentație'
author = 'Comunitatea Linux Mint România'
copyright = '2026, Comunitatea Linux Mint România și contributorii'
language = 'ro'
root_doc = 'index'
release = '1.0.5'
extensions = []
html_theme = 'furo'
html_title = 'Documentație'
html_baseurl = 'https://docs.linux-mint.ro/'
html_static_path = ['_static']
html_css_files = ['custom.css']
templates_path = ['_templates']
html_sidebars = {
    '**': [
        'sidebar/brand.html',
        'sidebar/community.html',
        'sidebar/search.html',
        'sidebar/scroll-start.html',
        'sidebar/navigation.html',
        'sidebar/ethical-ads.html',
        'sidebar/scroll-end.html',
        'sidebar/variant-selector.html',
    ]
}
html_logo = 'https://linux-mint.ro/wp-content/uploads/2022/01/layer3.png'
html_favicon = '_static/favicon.ico'
html_show_sphinx = False
html_theme_options = {
    'light_css_variables': {'color-brand-primary': '#276b42', 'color-brand-content': '#276b42'},
    'dark_css_variables': {'color-brand-primary': '#91d6a0', 'color-brand-content': '#91d6a0'},
}
exclude_patterns = ['_build']

if os.environ.get('GITHUB_REPOSITORY'):
    html_theme_options.update(source_repository='https://github.com/' + os.environ['GITHUB_REPOSITORY'] + '/', source_branch='main', source_directory='docs/')


# Generate metadata only after a successful HTML build.
def write_site_metadata(app, exception):
    if exception is not None or app.builder.name != 'html':
        return
    from pathlib import Path
    from urllib.parse import quote
    from xml.etree.ElementTree import Element, SubElement, ElementTree

    root = Path(app.outdir)
    base = app.config.html_baseurl.rstrip('/') + '/'
    urls = Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for name in sorted(app.env.found_docs):
        page = root / (name + '.html')
        if page.is_file():
            SubElement(SubElement(urls, 'url'), 'loc').text = base + ('' if name == app.config.root_doc else quote(name + '.html'))
    ElementTree(urls).write(root / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    (root / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + base + 'sitemap.xml\n', encoding='utf-8')


def setup(app):
    app.connect('build-finished', write_site_metadata)


import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
extensions.append('canonical_home')
