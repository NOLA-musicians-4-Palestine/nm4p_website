---
title: Hanoun Brass Band
description:  Hanoun Brass Band, the New Orleans brass band of NOLA Musicians for Palestine, our rep list, charts, recordings, and how to play with us.
layout: band
---

<div class="olive-pattern-bg">
    <h2>Hanoun Brass Band</h2>
</div>


Hanoun Brass Band is the project that started New Orleans Musicians for Palestine at the start of Carnival in 2024.
It's a community brass band that serves to energize protests, and as our primary vehicle for bringing Palestinian solidarity to the streets during Mardi Gras and festival season.
We play Palestinian folk music, popular Arabic music, and protest music from around the world.

The name, “Hanoun” is the Palestinian word for the indigenous poppy flower (حنون). With its bright red petals, green stem and leaves, and black and white accents that are reminiscent of the colors of the Palestinian flag, this flower has become an enduring symbol for Palestinian national identity, and Palestinians who have been martyred by Israel.

In November of 2025 we released an album:
[Hanoun Brass Band: from New Orleans to Palestine](https://hanounbrassband.bandcamp.com/album/from-new-orleans-to-palestine).
All proceeds from the digital, vinyl and merch sales from the album are supporting the [Gaza Birds Singing](https://www.songsfromtherubble.com)

<div class="olive-pattern-bg">
    <h2>Repertoire</h2>
</div>

<h3>📥 <a href="{{ "/charts.html" | relative_url }}">Build your chart book</a></h3>
<p>Choose your part/transposition and download all your charts as a PDF.</p>

### Current Rep

{% for song in site.songs %}
{% if song.status == "current" %}
- [{{song.title}}]({{song.url | relative_url}})
{% endif %}
{% endfor %}

### Songs we're currently learning
{% for song in site.songs %}
{% if song.status == "learning" %}
- [{{song.title}}]({{song.url | relative_url}})
{% endif %}
{% endfor %}
 

### Songs we want to play
We don't have arrangements for these yet, but they're on our radar.
If you want to make an arrangement that'd be cool.

{% for song in site.songs %}
{% if song.status == "future" %}
- [{{song.title}}]({{song.url | relative_url}})
{% endif %}
{% endfor %}

<div class="olive-pattern-bg">
    <h2>Resources</h2>
</div>

- [Chants with Arabic Rhythms](chants_and_rhythms.html)
- [Maqam World](https://maqamworld.com/)
