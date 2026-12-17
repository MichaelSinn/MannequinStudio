"""Export the site as static HTML into build/. Run with: uv run freeze.py"""
import os

from flask_frozen import Freezer

from app import ARTISTS, app

# Set by the GitHub Actions workflow so url_for() links include the repo name
app.config['FREEZER_BASE_URL'] = os.environ.get('SITE_URL') or 'http://localhost/'

freezer = Freezer(app)


@freezer.register_generator
def artist_statement():
    for artist in ARTISTS:
        yield {'artist_slug': artist.slug}


if __name__ == '__main__':
    freezer.freeze()
