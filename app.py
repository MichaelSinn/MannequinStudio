from dataclasses import dataclass
from typing import Optional

from flask import Flask, render_template, abort, redirect

app = Flask(__name__)

@dataclass
class Artist:
    name: str
    title: str
    description: Optional[str]
    year: int
    statement: str

    @property
    def slug(self):
        return self.name.replace(' ', '-').lower()


ARTISTS = [
    Artist(
        name='Abbey Richens',
        title='Cyber Mermaid',
        description='Performance and video',
        year=2026,
        statement=''
    ),
    Artist(
        name='Mitsuko Noguchi',
        title='Ukii',
        description='Performance and video with cinematography by Jennifer Lawint',
        year=2026,
        statement=''
    ),
    Artist(
        name='Elabi Corvus',
        title='Unbodied',
        description= 'Oil, ink, image transfer on canvas',
        year=2026,
        statement=''
    ),
    Artist(
        name='Juliana Montes De Oca',
        title='',
        description='',
        year=2026,
        statement=''
    ),
    Artist(
        name='Jing Han Yan',
        title='Untitled (Masking and Presenting)',
        description='',
        year=2023,
        statement=''
    ),
    Artist(
        name='Huan Chen',
        title='',
        description='',
        year=2026,
        statement=''
    ),
]

@app.route('/')
def hello_world():  # put application's code here
    return 'Mannequin Studio'

@app.route('/<artist_slug>')
def artist_statement(artist_slug: str):

    for artist in ARTISTS:
        if artist.slug == artist_slug:
            return render_template(
                'artist_statement.html',
                **artist.__dict__
            )

    return redirect('/')

if __name__ == '__main__':
    app.run()
