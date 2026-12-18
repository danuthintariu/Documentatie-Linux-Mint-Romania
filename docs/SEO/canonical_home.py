"""Sphinx extension: canonical root URL for the documentation homepage."""


def canonical_home(app, pagename, templatename, context, doctree):
    if pagename == 'index' and context.get('pageurl'):
        base = app.config.html_baseurl
        if base:
            context['pageurl'] = base.rstrip('/') + '/'


def setup(app):
    app.connect('html-page-context', canonical_home, priority=900)
    return {'version': '1.0', 'parallel_read_safe': True, 'parallel_write_safe': True}
