"""L'accueil d'ÆTERNAM. Un dessin par passage du récit, puis une adresse de contact.

Chaque texte et son dessin restent ensemble dans la page, avec ou sans animation.
Les deux éditions utilisent les mêmes clés dans ACCUEIL, dans site/langues/.
"""
from __future__ import annotations

import dessins


def heros(a: dict) -> str:
    """Le nom et la question. Un cran de défilement par passage, contact compris."""
    nombre = len(a['temps']) + 1
    crans = ''.join(f'<span class="cran" style="--k: {k}" aria-hidden="true"></span>' for k in range(nombre))
    return f'''<section class="heros nuit" id="heros" aria-label="ÆTERNAM" style="--temps: {nombre}">
<div class="heros-plan">
<div class="heros-tete">
<h1 class="mot">ÆTERNAM</h1>
<p class="heros-question">{a['question']}</p>
</div>
<button type="button" class="heros-defiler" aria-controls="recit">{a['defiler']} <span></span></button>
</div>
{crans}
</section>'''


def recit(a: dict, contact: dict | None) -> str:
    """Le texte suffit au récit. Les dessins au trait sont décoratifs."""
    temps = ''.join(f'''<li class="temps">
<div class="propos"><h2>{t['phrase']}</h2>
<p>{t['texte']}</p></div>
<div class="scene" aria-hidden="true">{dessins.scene(cle)}</div>
</li>''' for cle, t in a['temps'].items())
    adresse = (f'\n<p class="appel-adresse"><a href="{contact["ecrire"]}">{contact["affiche"]}</a></p>'
               if contact else '')
    appel = f'''<li class="temps final" id="contact">
<h2>{a['cri']}</h2>
<p>{a['appel_texte']}</p>{adresse}
<p class="statut">{a['statut']} <a href="/recherche/#protocole">{a['suite']}</a></p>
</li>'''
    return f'''<section class="recit nuit" id="recit" aria-label="{a['recit_label']}">
<ol class="temps-liste">{temps}{appel}</ol>
</section>'''


def corps(a: dict, contact: dict | None) -> str:
    return f'<main class="accueil">{heros(a)}{recit(a, contact)}</main>'
