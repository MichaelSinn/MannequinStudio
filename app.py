from dataclasses import dataclass
from typing import Optional

from flask import Flask, render_template, abort, redirect

app = Flask(__name__)

@dataclass
class Artist:
    name: str
    description: Optional[str]
    year: int
    statement: str
    title: str = 'Untitled'

    @property
    def slug(self):
        if "jing han" in self.name.lower():
            return "jing-han-yan"
        return self.name.replace(' ', '-').lower()


ARTISTS = [
    Artist(
        name='Abbey Richens',
        title='Cyber Mermaid',
        description='Performance and video with cinematography by Jennifer Lawint',
        year=2026,
        statement='Using dance, visual/digital art, and community building my practice is rooted in my multi faceted nature. My work explores the intersections of the body, technology, and eco-feminism—often drawing on water as both subject and metaphor. I am curious about how the digital shapes our emotional and physical states, myths and folktales, somatic care practices, and movement into the visual and film.'
    ),
    Artist(
        name='Mitsuko Noguchi',
        title='Ukii',
        description='Performance and video',
        year=2026,
        statement="""Ukii
Video installation, 4:40
Content warning: sexual violence, dismemberment, digital nudity.
Support: Multicultural Women Against Rape call 416-597-8808.

Ukii is a cyborg puppet twin looping through birth-and-self-cannibalization cycles within their own uterus. Ukii performs a butoh dance score via kinetic, sonic, and biosensor signals from their human.

[Japanese dance-theatre Butoh 舞踏] + [Rokoko, Unreal, MetaHuman, MaxMSP, KeenFace, bioMECI The Source] + [Self, Other, Pleasure, Survival]

Score:
1. Blow into your skin until the outermost stratum bubbles up off your flesh, into a sac
2. Blow into your limbs until your muscles melt and fill the sac with fluid to swim in
3. Blow into your torso until your heart unknots and your intestines untangle
4. Blow into your head until your brain wrinkles smooth over and your skull cracks into seven
5. Blow until your body sac pops, into beginning again

Ukii is in creation with support from Charles Street Video, Collective Intent, GeniusXR, and York University n-D :: StudioLab.

Mitsuko Noguchi is an intermedia performance artist exploring (dis)embodiment through cyber limbs and somatic impulses.
www.mitsukonoguchi.com
@ukii.cybertwiin"""
    ),
    Artist(
        name='Elabi Corvus',
        title='Unbodied',
        description= 'Oil, ink, image transfer on canvas',
        year=2026,
        statement="""I decided I wanted to attempt painting a self-portrait of my body as reference, not visually, but from the energy I felt under my skin. While painting, instead of looking back and forth to a visual reference, I'd close my eyes and center myself on my chest and feel the flow of blood along with the weight of muscle and fat being contained by my own skin.

The painting, unbodied, is a capture of how I perceive myself through feeling without touch. I wanted to communicate this touchless sense with the texture of the painting, letting the viewers see the hundreds of grooves and swirls of clear gel taking the place of skin. The choice of the colour red is to trigger the unavoidable association with skinless flesh. It's like an x-ray to my inner.

The head of my figure is starkly flat compared to the flesh below it; this contrast was to represent the coolness of the mind, the world's most complicated machine. One is organic, forgivable and forgiving meat. My skull, however, is calculated, jolly, lopsided, and sedimentary.

Making this work let me interact with painting as a medium of connecting with my own body, as I’ve recently been faced with multiple mind-body connection-based health problems. This piece was my couples therapy for the two; I let them talk it out and hear each other's side.

@elabicorvus"""
    ),
    Artist(
        name='Juliana Montes De Oca',
        description='',
        year=2026,
        statement="""Juliana Montes de Oca (2001) is a Costa Rican fine artist and illustrator living in Toronto, Ontario. 

She specializes in oil, graphite, and oil pastel, and is currently very inspired by the natural landscape, organic patterns, and everyday objects. She explores portraiture, still life, landscape, and abstract subjects, painting from life and imagination and merging the two often, as methods for observation, presence, and integration.

Juliana’s current practice is primarily concerned with finding ways of accessing, translating, and communicating subjective lived experiences and internal processes onto the visual medium."""
    ),
    Artist(
        name='Jing Han Yang',
        title='Untitled (Masking and Presenting)',
        description='',
        year=2023,
        statement="""Jing Han Yang is an artist whose work is in conversation with body, space, and memory. They are a multi-media artist, working with both fine arts and craft techniques to create sculpture-based work. The works exist to be monumental and strange, begging its viewers for attention in a visually oversaturated world. Their methodology and work are heavily informed by the materials used and their properties, reclaiming the relationship between human autonomy and industrial labour. Much like a production line, each step of their art making process is streamlined to ultimately relay something extremely personal and individualistic."""
    ),
    Artist(
        name='Huan Chen',
        description='Blue oyster mushroom, cardboard, straws, ceramic readymade teapot',
        year=2026,
        statement="""This sculpture asks what is the body in the ritual of serving and drinking tea. The dialogue between a ceramic teapot and a live blue oyster mushroom asks how their intersection conveys meaning through their form and materiality.

Huan Chen is a Chinese-Canadian visual artist who is interested in bridging art and science. Inspired by fungi, her recent works reflect upon the importance of natural and cultural conservation. She received her BFA in Art and Art History from University of Toronto and Sheridan College, and is currently pursuing her MFA at OCAD University.

huanchenart@gmail.com
@huanchenart on instagram"""
    ),
]

@app.route('/')
def index():
    return render_template('index.html', artists=ARTISTS)

@app.route('/<artist_slug>/')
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
