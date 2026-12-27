"""Dessins au trait d'ÆTERNAM : une plume, des hachures, un seul or.

Ce sont des illustrations, hors échelle : aucune n'est une mesure ni un enregistrement, et
aucune n'est présentée comme telle (les figures de données sont dans site/visuels.py). Les
formes sont calculées (lemniscate, positions d'électrodes, grille cubique), pas tracées à la
main. Bibliothèque standard uniquement.
"""
from __future__ import annotations

import html
import math
import random

# Ce que chaque dessin montre, dit dans la langue de la page : rempli par site/generer.py
# avec UI['dessins'] avant de construire une édition.
LIBELLES: dict = {}


def n(x: float) -> str:
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def chemin(points, ferme: bool = False) -> str:
    return 'M' + ' L'.join(f'{n(x)} {n(y)}' for x, y in points) + (' Z' if ferme else '')


# Le trait « à la main » : un déplacement par bruit, dont la graine change quelques fois
# par seconde (site/base.js). Inclus une fois par page.
FILTRES = ('<svg class="filtres" width="0" height="0" aria-hidden="true" focusable="false"><defs>'
           '<filter id="trait" x="-8%" y="-8%" width="116%" height="116%">'
           '<feTurbulence type="fractalNoise" baseFrequency=".032" numOctaves="2" seed="4" result="b"/>'
           '<feDisplacementMap in="SourceGraphic" in2="b" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>'
           '<filter id="trait2" x="-8%" y="-8%" width="116%" height="116%">'
           '<feTurbulence type="fractalNoise" baseFrequency=".021" numOctaves="2" seed="19" result="b"/>'
           '<feDisplacementMap in="SourceGraphic" in2="b" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>'
           '</defs></svg>')


def hachures(p: str) -> str:
    """Deux hachures par dessin : dans la couleur du trait (.h) et dans celle du fond (.hi)."""
    return (f'<pattern id="{p}-h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            f'<line class="h" x1="0" y1="0" x2="0" y2="6"/></pattern>'
            f'<pattern id="{p}-hf" width="4.2" height="4.2" patternUnits="userSpaceOnUse" patternTransform="rotate(-50)">'
            f'<line class="h" x1="0" y1="0" x2="0" y2="4.2"/></pattern>'
            f'<pattern id="{p}-hi" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            f'<line class="hi" x1="0" y1="0" x2="0" y2="5"/></pattern>')


def svg(classe: str, boite: str, label: str, contenu: str) -> str:
    return (f'<svg class="dessin d-{classe}" viewBox="{boite}" role="img" '
            f'aria-label="{html.escape(label, quote=True)}">{contenu}</svg>')


def t(d: str, classe: str = '', delai: float = 0.0) -> str:
    """Un trait qui se dessine à l'arrivée (pathLength = 1)."""
    style = f' style="--d:{n(delai)}s"' if delai else ''
    return f'<path class="t{" " + classe if classe else ""}" pathLength="1" d="{d}"{style}/>'


# ------------------------------------------------------------------ le protocole, à l'accueil
# Un passage, une illustration. Les traits ivoire précèdent les détails en or (accueil.js).
# Les cinq motifs de la vue d'ensemble se retrouvent dans le même ordre dans le récit.


def _points(points, rayon: float, classe: str = 'plein') -> str:
    return ''.join(f'<circle class="{classe}" cx="{n(x)}" cy="{n(y)}" r="{n(rayon)}"/>' for x, y in points)


def _coeur() -> str:
    """Le cœur vu de face. Les coronaires suivent les sillons des ventricules."""
    return '''
<g transform="translate(2 -1) rotate(-6 320 240)">
    <g class="gras">
        <path d="M253 171 C235 128 242 87 275 74 L269 40 Q279 33 292 37 L303 66
            L320 65 L324 32 Q337 29 346 36 L344 67 L362 74 L381 46 Q394 48 399 60
            L382 87 Q402 104 403 132 M300 162 Q294 123 320 119 Q345 116 351 149"/>
        <path d="M208 165 Q210 127 200 88 Q216 76 241 83 L248 112
            M214 165 C158 171 151 230 180 272 M211 166 C244 155 258 174 266 187
            C274 202 303 188 295 213 Q284 245 245 237 Q225 237 202 253"/>
        <path d="M296 202 C307 144 353 128 416 128 L450 131 Q454 149 445 167
            C387 161 355 183 341 218 M366 186 C389 160 425 178 426 199
            Q417 210 408 221 Q377 201 356 229 L342 225"/>
        <path d="M213 248 C173 260 155 292 184 337 C210 379 287 401 361 426
            C395 438 425 451 445 419 C474 373 476 265 413 215"/>
        <path d="M305 224 C357 229 372 277 369 321 Q365 382 401 425"/>
    </g>
    <path d="M200 88 Q226 92 241 83 M269 40 Q280 43 292 37 M324 32 Q335 40 346 36
        M381 46 Q387 58 399 60 M450 131 Q437 146 445 167
        M401 126 L419 92 Q434 94 440 105 L430 129 M425 201 L460 198 Q468 212 462 224 L431 231
        M235 375 L229 396 Q211 401 194 392 L201 357"/>
    <g class="pale fin">
        <path d="M258 152 Q241 83 317 74 M339 77 Q380 80 392 119 M272 144 Q268 112 291 102
            M215 106 Q221 138 218 151 M221 169 Q173 185 178 224 M224 219 Q260 232 276 214
            M307 203 C323 158 358 139 416 139 M322 203 Q332 174 353 162
            M399 183 Q413 186 416 197 M368 210 Q380 197 401 204"/>
        <path d="M196 268 C154 306 212 362 271 381 M188 294 Q182 325 229 352
            M219 331 Q250 366 314 387 M280 377 Q314 388 342 405
            M435 266 Q466 328 443 392 M447 335 Q452 366 441 382 M395 415 Q415 445 438 409
            M397 318 Q390 359 407 388 M319 251 Q350 264 352 319 M256 253 Q291 249 308 233"/>
    </g>
    <g class="or">
        <path class="gras" d="M315 207 C328 221 361 231 371 260 C388 310 362 358 417 422
            M337 224 Q368 241 395 234 T444 255 M288 223 C260 270 219 231 185 284
            C172 304 196 326 207 332"/>
        <path d="M374 269 C386 256 402 268 416 284 L449 314 M395 268 Q417 262 429 268
            M377 310 C384 302 403 316 406 331 Q411 353 427 360 M403 323 Q426 333 432 349
            M384 365 Q396 368 408 388 L415 407 M368 255 Q356 265 330 260 T287 271
            M341 262 Q320 281 303 281 M377 299 Q361 298 350 321 T306 343
            M350 321 Q343 342 329 348 M380 337 Q365 359 350 362 L339 376
            M389 381 Q380 397 365 399 M236 249 Q217 270 230 291 T249 333
            M224 269 Q233 287 259 290 Q276 291 290 304 M198 267 Q193 291 203 300"/>
        <path class="fin" d="M410 277 L413 302 L426 318 M358 311 Q341 299 315 314
            M341 369 L324 369 M268 292 L277 313 L290 321 M234 298 L229 314
            M360 360 L358 382 M417 355 L424 377 M380 235 Q408 239 420 252"/>
    </g>
</g>'''


def _cellule(x: float, y: float, r: float, angle: int) -> str:
    """Une cellule saine, son noyau et quelques fragments de son contour intérieur."""
    return f'''<g transform="translate({x} {y}) rotate({angle}) scale({n(r / 60)})">
<path d="M-53 -22 C-45 -53 -13 -64 18 -53 C50 -43 65 -9 55 21
         C45 52 15 62 -16 54 C-47 46 -66 12 -53 -22 Z"/>
<path class="fin pale" d="M-46 -17 Q-39 -45 -11 -47 M15 47 Q38 43 47 20"/>
<circle cx="-3" cy="3" r="20" class="detail"/>
<circle cx="3" cy="-2" r="6" class="plein detail"/>
<g class="detail">{_points([(22, -27), (32, -20), (-31, 19), (25, 16)], 1.8)}</g></g>'''


def _tissu(tri: bool) -> str:
    """Même tissu sur les deux planches. La cellule centrale se fragmente à la seconde."""
    voisines = ''.join(_cellule(*c) for c in [
        (183, 122, 59, 13), (329, 81, 46, 112), (472, 120, 63, 180),
        (522, 255, 54, 41), (450, 366, 66, -34), (289, 402, 47, 22),
        (157, 346, 58, 140), (110, 228, 51, 267)])
    contour = ('M-100 -15 C-118 -76 -60 -67 -35 -90 C-6 -117 35 -77 60 -74 '
               'C103 -68 87 -37 102 -13 C129 35 89 34 78 65 C64 101 28 75 4 94 '
               'C-26 115 -46 79 -82 74 C-122 68 -89 24 -100 -15 Z')
    if tri:
        hasard = random.Random(37)
        poussiere = []
        for i in range(90):
            a, r = hasard.uniform(0, math.tau), 103 * math.sqrt(hasard.random())
            x, y = r * math.cos(a), r * math.sin(a)
            if x * x + y * y > 38 ** 2:
                poussiere.append(_points([(x, y)], hasard.uniform(.9, 3.4), 'or-plein'))
        coeur = f'''<g class="dispersion"><path d="{contour}"/></g>
<g class="detail">{''.join(poussiere)}</g>'''
    else:
        rais = ''.join(f'<path transform="rotate({a})" d="M0 -108 l-4 -5 7 -5 -3 -6"/>'
                       for a in range(20, 380, 45))
        coeur = f'''<path class="gras" d="{contour}"/>
<path d="M-42 -7 C-44 -52 -11 -28 6 -39 C31 -50 53 -21 38 1 C25 19 43 35 15 42
         C-9 49 -46 26 -42 -7 Z M-29 3 Q-25 23 -6 28"/>
<g class="detail">{_points([(-10, -12), (16, 5), (9, -15)], 5, 'or-plein')}
{_points([(32, -58), (-58, 25), (-61, 40), (0, 61), (-49, -42), (73, 8), (57, -22)], 3, 'or-plein')}</g>
<g class="fin">{rais}</g>'''
    return f'{voisines}<g class="or" transform="translate(320 239)">{coeur}</g>'


def _ensemble() -> str:
    """Les cinq actions autour du signe Æ, reliées par un seul fil."""
    signes = (
        '<circle cx="-15" cy="-6" r="16"/><circle cx="17" cy="-15" r="11"/><circle cx="12" cy="14" r="14"/>'
        + _points([(-16, -5), (17, -15), (10, 13)], 3, 'or-plein'),
        '<path d="M-32 8 C-5 38 3 -39 31 -9 M-10 30 C-39 6 36 -1 9 -30"/>'
        '<path class="or" d="M-20 9 L-10 19 M-13 6 L-7 12 M6 -13 L12 -7 M9 -20 L19 -10"/>',
        '<path d="M-26 -21 Q-7 -16 -3 2 L-2 28 M-19 -30 Q-2 -25 4 -11 Q12 -23 23 -26 '
        'M30 -17 Q10 -10 10 5 L11 28"/><path class="or" d="M4 23 Q2 -10 23 -19"/>',
        '<path d="M0 -28 Q12 -19 25 -17 C26 4 21 18 0 30 C-21 18 -25 4 -25 -17 Q-12 -19 0 -28 Z"/>'
        '<path class="or" d="M-10 0 H10 M0 -10 V10"/>',
        '<path d="M-15 29 Q-12 18 -22 5 C-39 -20 -10 -40 10 -27 Q21 -21 19 -10 L28 3 L21 6 '
        'Q22 21 14 20 L8 19 L6 30"/><path class="or" d="M-16 -5 L-5 -16 L7 -8 L-4 3 Z"/>'
        + _points([(-16, -5), (-5, -16), (7, -8), (-4, 3)], 3, 'or-plein'),
    )
    centres = ((320, 61), (524, 179), (452, 365), (188, 365), (116, 179))
    fil = '''<path class="pale" d="M380 65 Q456 82 500 136 M531 247 Q526 307 490 334
         M388 396 Q320 419 252 396 M150 334 Q114 307 109 247 M140 136 Q184 82 260 65"/>'''
    groupes = []
    for (x, y), signe, titre in zip(centres, signes, LIBELLES['piliers']):
        groupes.append(f'''<g transform="translate({x} {y})"><g class="gras" filter="url(#trait)">{signe}</g>
<text class="nom detail" y="58" text-anchor="middle">{html.escape(titre)}</text></g>''')
    return (f'<g filter="url(#trait)">{fil}</g>{"".join(groupes)}'
            '<text class="monogramme detail" x="320" y="274" text-anchor="middle">Æ</text>')


def _adn() -> str:
    """Deux brins enroulés. Les barreaux au milieu du dessin sont repris en or."""
    longueur, periode, amplitude = 500, 220, 65
    def y(x):
        return amplitude * math.cos(math.tau * x / periode)
    brins = ''.join(f'<path class="gras" d="{chemin((x, s * y(x)) for x in range(-longueur // 2, longueur // 2 + 1, 3))}"/>'
                    for s in (-1, 1))
    barreaux = []
    for x in range(-238, 239, 14):
        h = abs(y(x))
        if h < 13:
            continue
        style = 'or gras' if abs(x) < 50 else 'pale'
        barreaux.append(f'<path class="{style}" d="M{x} {n(6 - h)} V{n(h - 6)}"/>')
    return f'''<g transform="translate(320 240) rotate(-32)">{brins}{''.join(barreaux)}
<path class="or" d="M-11 -89 L-17 -111 M10 -87 L18 -104 M-11 89 L-18 105 M9 88 L17 111"/></g>'''


def _arteres() -> str:
    """Des fibres souples. Quelques attaches cèdent entre les deux faisceaux."""
    fibres = []
    for signe in (-1, 1):
        for i in range(7):
            def fibre(x):
                vague = 25 * math.sin(x / 65 + i * .23)
                ecart = 19 + 40 * math.exp(-((x - 55) / 113) ** 2)
                return vague + signe * (ecart + i * 11)
            d = chemin((x, fibre(x)) for x in range(-246, 247, 6))
            style = 'gras' if i in (0, 6) else 'fin pale'
            fibres.append(f'<path class="{style}" d="{d}"/>')
    return f'''<g transform="translate(320 236) rotate(-19)">
{''.join(fibres)}
<g class="or gras"><path d="M-195 -25 L-179 10 M-158 -34 L-149 -3 M-115 -45 L-103 -10"/>
<path d="M-66 -49 L-58 -27 M-45 2 L-47 7 M-12 -46 L-7 -25 M9 29 L11 43
         M53 -37 L57 -17 M68 57 L74 79 M126 -24 L137 -12 M149 52 L156 64"/>
<path class="fin" d="M-12 4 l-14 -7 M-4 -1 L-8 -10 M7 12 L22 9 M68 19 l14 -5 M55 20 l-6 -12 M57 30 l-12 5"/></g>
</g>'''


def _defenses() -> str:
    """Le thymus, entre les clavicules. Les deux lobes sont dessinés en miroir."""
    cote = '''
<path class="gras" d="M-64 -195 C-61 -163 -52 -131 -83 -117 C-111 -104 -161 -100 -191 -69
    C-217 -42 -214 6 -224 52 Q-232 94 -241 137"/>
<path d="M-16 -84 C-23 -78 -43 -85 -63 -87 Q-120 -92 -149 -77
    M-168 -12 C-177 35 -157 52 -156 76 Q-155 126 -138 174"/>
<path class="fin pale" d="M-50 -153 Q-22 -105 -22 -93 M-135 -37 Q-159 6 -156 36
    M-181 36 Q-172 53 -176 76"/>
<path class="pale fin" d="M-36 -50 C-74 -68 -123 16 -123 67 Q-126 112 -88 97
    Q-64 88 -38 89 C-5 83 -46 53 -35 15"/>
<path class="or gras" d="M-2 -40 C-25 -65 -49 -6 -37 20 Q-27 53 -8 42 Q-2 38 -3 24 Z"/>
<path class="or fin" d="M-28 25 Q-41 -2 -22 -27 M-26 -7 l-11 12 M-25 3 l-10 12 M-22 13 l-8 9"/>
'''
    cellules = ''.join(f'<g class="detail"><circle class="or" cx="{x}" cy="{y}" r="{r}"/>'
                       f'<circle class="or-plein" cx="{x - 1}" cy="{y + 1}" r="{r * .33}"/></g>'
                       for x, y, r in [(0, 62, 6), (-14, 81, 10), (16, 97, 8), (-44, 113, 7),
                                       (57, 123, 6), (-11, 146, 10), (31, 166, 7)])
    return f'<g transform="translate(320 249)">{cote}<g transform="scale(-1 1)">{cote}</g>{cellules}</g>'


def _memoire() -> str:
    """Le profil, une voix et les liens entre les neurones."""
    points = [(199, 205), (233, 142), (289, 179), (324, 121), (379, 174), (319, 228), (252, 245)]
    liens = ((0, 1), (0, 6), (0, 2), (1, 2), (1, 3), (2, 6), (2, 3), (2, 4), (2, 5), (3, 4), (4, 5), (5, 6))
    reseau = ''.join(f'<path class="or" d="M{points[a][0]} {points[a][1]} '
                     f'Q{(points[a][0] + points[b][0]) / 2 + 5} {(points[a][1] + points[b][1]) / 2 - 8} '
                     f'{points[b][0]} {points[b][1]}"/>' for a, b in liens)
    voix = ''.join(f'<path d="M{466 + i * 10} {230 - r} v{2 * r}"/>'
                   for i, r in enumerate([4, 12, 8, 24, 45, 28, 12, 22, 8, 4]))
    return f'''
<path class="gras" d="M160 429 C187 401 199 375 198 331 C197 302 143 270 140 198
    C135 101 207 47 292 51 C367 53 416 103 419 157 Q417 171 411 187
    C411 203 431 222 437 236 Q439 244 429 247 L414 251
    Q411 257 417 266 Q421 272 405 280 Q419 287 410 294 Q406 299 407 308
    C414 355 362 328 348 341 Q332 366 347 402"/>
<path d="M367 210 Q382 218 400 207 M361 193 Q379 180 400 185 M405 280 Q393 279 385 281
    M207 299 Q214 311 225 316 M347 341 Q321 336 300 319"/>
<path class="fin pale" d="M171 139 Q188 91 252 78 M203 112 Q221 96 244 91
    M327 355 Q319 372 328 395 M380 214 L389 219 M390 212 L399 215"/>
<g class="pale">{voix}</g>{reseau}<g class="detail">{_points(points, 6, 'or-plein')}</g>'''


def _reserve() -> str:
    """Une cellule souche, les globules rouges issus de sa lignée et la réserve renouvelée."""
    sang, reserve = (html.escape(t) for t in LIBELLES['reserve'])
    globules = ''.join(f'''
    <g transform="translate({x} {y}) rotate({a})">
        <path class="gras" d="M-39 0 C-38 -31 36 -32 39 -2 C43 28 -39 31 -39 0 Z"/>
        <path class="fin pale" d="M-38 4 C-38 32 35 33 39 5"/>
        <path class="or" d="M-21 -2 C-19 -15 20 -16 21 -3 C23 9 -21 12 -21 -2 Z"/>
    </g>''' for x, y, a in [(101, 284, -31), (208, 274, 19), (163, 340, -16), (247, 342, -38)])
    cellules = ''.join(_cellule(x, y, 42, a) for x, y, a in
                       [(431, 300, 21), (519, 291, -81)])
    return f'''
<g filter="url(#trait)">
    {_cellule(320, 86, 59, -35)}
    <path class="or gras" d="M320 163 C320 198 160 178 160 225 M147 213 L160 226 L173 213
        M320 163 C320 198 474 178 474 225 M461 213 L474 226 L487 213"/>
    {globules}
    {cellules}
</g>
<g class="detail" text-anchor="middle">
    <text class="nom" x="160" y="413">{sang}</text>
    <text class="nom" x="474" y="413">{reserve}</text>
</g>'''


def _duree() -> str:
    """Le battement de la première planche se prolonge dans un signe d'infini."""
    return '''
<path class="gras" d="M24 238 H69 C80 238 78 222 91 222 C101 222 101 238 112 238
    L132 238 L146 254 L167 109 L187 329 L204 238 L232 238
    C248 238 246 192 272 192 C296 192 296 238 315 238 H341"/>
<path class="or gras" d="M341 238 C341 165 412 148 477 238
    C542 328 613 311 613 238 C613 165 542 148 477 238 C412 328 341 311 341 238"/>
<path class="fin or pale" d="M352 222 C364 181 409 182 447 221
    M507 255 C548 297 592 290 602 253 M359 279 Q393 304 435 268 M511 207 Q539 180 564 185"/>'''


_PLANCHES = {
    'coeur': _coeur, 'reserve': _reserve, 'senescence': lambda: _tissu(False), 'ensemble': _ensemble,
    'cellules': lambda: _tissu(True), 'adn': _adn, 'arteres': _arteres,
    'defenses': _defenses, 'memoire': _memoire, 'duree': _duree,
}


def scene(cle: str) -> str:
    """Les dessins sont décoratifs. Les libellés restent nets, hors du filtre de plume."""
    planche = _PLANCHES[cle]()
    if cle not in ('ensemble', 'reserve'):
        planche = f'<g filter="url(#trait)">{planche}</g>'
    return ('<svg class="dessin d-scene" viewBox="0 0 640 480" aria-hidden="true" focusable="false">'
            f'{planche}</svg>')


# ------------------------------------------------------------------ vieillir
def vieillir() -> str:
    """Le risque de mourir selon l'âge : la courbe qui monte de plus en plus vite, et la droite
    de qui ne vieillit pas. Un schéma, sans échelle : les mesures sont dans les articles."""
    x0, x1, bas, haut, k = 96, 412, 384, 96, 4.2
    courbe = [(x0 + (x1 - x0) * i / 60, bas - 12 - (bas - haut - 12) * (math.exp(k * i / 60) - 1) / (math.exp(k) - 1))
              for i in range(61)]
    graduations = ''.join(f'<path class="fin" d="M{n(x0 + i * (x1 - x0) / 6)} {bas + 4} L{n(x0 + i * (x1 - x0) / 6)} {bas + 10}"/>'
                          for i in range(7))
    return svg('vieillir', '0 0 480 480', LIBELLES['vieillir'], f'''
<g filter="url(#trait)">{t(f'M{x0 - 4} {haut - 12} L{x0 - 4} {bas + 4} L{x1 + 12} {bas + 4}', 'fin')}{graduations}
{t(chemin(courbe), 'gras', .3)}
{t(f'M{x0} {bas - 12} L{x1} {bas - 12}', 'or gras', .9)}</g>
<text class="nom" x="{x1 - 22}" y="{haut + 4}" text-anchor="end">{LIBELLES['vieillir_risque']}</text>
<text class="nom" x="{x1}" y="{bas - 24}" text-anchor="end">{LIBELLES['vieillir_sans']}</text>''')


# ------------------------------------------------------------------ relativité et trous noirs
def relativite() -> str:
    cx, cy, pente = 248, 262, math.radians(-12)

    def arc(rx: float, ry: float, a0: float, a1: float, pas: int = 48) -> str:
        pts = []
        for i in range(pas + 1):
            ang = math.radians(a0 + (a1 - a0) * i / pas)
            x, y = rx * math.cos(ang), ry * math.sin(ang)
            pts.append((cx + x * math.cos(pente) - y * math.sin(pente), cy + x * math.sin(pente) + y * math.cos(pente)))
        return chemin(pts)

    def cercle(r: float, a0: float, a1: float, pas: int = 40) -> list:
        return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / pas)),
                 cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / pas))) for i in range(pas + 1)]

    disque = ((198, 52), (168, 42), (140, 33))
    arriere = ''.join(t(arc(rx, ry, 180, 360), 'fin pale', .15 * i) for i, (rx, ry) in enumerate(disque))
    avant = ''.join(f'<path class="masque f" d="{arc(rx, ry, 0, 180)}"/>' + t(arc(rx, ry, 0, 180), '', .5 + .15 * i)
                    for i, (rx, ry) in enumerate(disque))
    halo = chemin(cercle(92, 196, 344) + cercle(79, 344, 196), True)

    def horloge(x: float, y: float, r: float, duree: float, classe: str) -> str:
        graduations = ''.join(
            f'<path class="fin" d="M{n(x + (r - (5 if i % 3 == 0 else 2.5)) * math.cos(i * math.pi / 6))} '
            f'{n(y + (r - (5 if i % 3 == 0 else 2.5)) * math.sin(i * math.pi / 6))} '
            f'L{n(x + (r - .5) * math.cos(i * math.pi / 6))} {n(y + (r - .5) * math.sin(i * math.pi / 6))}"/>'
            for i in range(12))
        return (f'<g class="horloge {classe}"><circle class="papier" cx="{x}" cy="{y}" r="{r}"/>{graduations}'
                f'<path class="aiguille or gras" d="M{x} {y} L{x} {n(y - r + 7)}" '
                f'style="transform-origin:{x}px {y}px;animation-duration:{duree}s"/>'
                f'<circle class="plein" cx="{x}" cy="{y}" r="2"/></g>')

    return svg('relativite', '0 0 480 480', LIBELLES['relativite'], f'''
<defs>{hachures('rel')}</defs>
<g filter="url(#trait)">
{arriere}
<path class="f" d="{halo}" fill="url(#rel-hf)" stroke="none"/>
{t(chemin(cercle(92, 196, 344)), 'fin', .3)}
<circle class="trou f" cx="{cx}" cy="{cy}" r="63"/>
{t(chemin(cercle(76, 0, 360)), 'fin', .2)}
{avant}
{t('M14 92 C150 92 262 104 466 162', 'or fin', .9)}{t('M14 436 C150 436 262 428 466 372', 'or fin', 1.05)}
<path class="or f" d="M456 152 L466 162 L452 166 M456 382 L466 372 L452 368" style="--d:1.6s"/>
</g>
{horloge(410, 74, 31, 5, 'lointaine')}{horloge(150, 372, 23, 17, 'proche')}''')


# ------------------------------------------------------------------ vision et perception
def vision() -> str:
    haut = ((52, 244), (140, 120), (340, 120), (428, 244))
    bas = ((52, 244), (140, 352), (340, 352), (428, 244))

    def bezier(p, u: float) -> tuple[float, float]:
        v = 1 - u
        return (v ** 3 * p[0][0] + 3 * v * v * u * p[1][0] + 3 * v * u * u * p[2][0] + u ** 3 * p[3][0],
                v ** 3 * p[0][1] + 3 * v * v * u * p[1][1] + 3 * v * u * u * p[2][1] + u ** 3 * p[3][1])

    amande = (f'M{haut[0][0]} {haut[0][1]} C{haut[1][0]} {haut[1][1]} {haut[2][0]} {haut[2][1]} {haut[3][0]} {haut[3][1]} '
              f'C{bas[2][0]} {bas[2][1]} {bas[1][0]} {bas[1][1]} {bas[0][0]} {bas[0][1]} Z')
    cils = []
    for i in range(13):
        u = .12 + .76 * i / 12
        x, y = bezier(haut, u)
        x2, y2 = bezier(haut, u + .01)
        nx, ny = (y2 - y), -(x2 - x)
        norme = math.hypot(nx, ny)
        longueur = 13 + 9 * math.sin(math.pi * (u - .12) / .76)
        penche = (u - .5) * 16
        cils.append(f'<path class="fin" d="M{n(x)} {n(y)} L{n(x + nx / norme * longueur + penche)} {n(y + ny / norme * longueur)}"/>')
    stries = ''.join(
        f'<path class="fin pale" d="M{n(240 + 65 * math.cos(i * math.pi / 22))} {n(240 + 65 * math.sin(i * math.pi / 22))} '
        f'L{n(240 + (74 + 4 * (i % 3)) * math.cos(i * math.pi / 22))} {n(240 + (74 + 4 * (i % 3)) * math.sin(i * math.pi / 22))}"/>'
        for i in range(44))
    points, ordre = [], 0
    for ligne in range(9):
        for col in range(9):
            x, y = 240 + (col - 4) * 12.5, 240 + (ligne - 4) * 12.5
            if math.hypot(x - 240, y - 240) > 58:
                continue
            allume = (col == 2 and 1 <= ligne <= 7) or (ligne in (1, 7) and 2 <= col <= 6) or (ligne == 4 and 2 <= col <= 5)
            if allume:
                points.append(f'<circle class="phosphene or-plein" cx="{n(x)}" cy="{n(y)}" r="4.3" style="--d:{n(.9 + .07 * ordre)}s"/>')
                ordre += 1
            else:
                points.append(f'<circle class="plein" cx="{n(x)}" cy="{n(y)}" r="1.25"/>')
    return svg('vision', '0 0 480 480', LIBELLES['vision'], f'''
<defs>{hachures('vis')}<clipPath id="vis-amande"><path d="{amande}"/></clipPath></defs>
<g filter="url(#trait)">
<g clip-path="url(#vis-amande)">
<path class="f" d="M40 250 C140 108 340 108 440 250 L440 214 C340 150 140 150 40 214 Z" fill="url(#vis-hf)" stroke="none"/>
{t('M320 240 A80 80 0 1 1 319.9 239.6', '', .35)}{stries}
<circle class="fin f" cx="240" cy="240" r="63"/>
</g>
{t(f'M{haut[0][0]} {haut[0][1]} C{haut[1][0]} {haut[1][1]} {haut[2][0]} {haut[2][1]} {haut[3][0]} {haut[3][1]}', 'gras')}
{t(f'M{bas[0][0]} {bas[0][1]} C{bas[1][0]} {bas[1][1]} {bas[2][0]} {bas[2][1]} {bas[3][0]} {bas[3][1]}', '', .15)}
{t('M74 212 C152 92 328 92 406 212', 'fin pale', .3)}
<path class="fin f" d="M52 244 C44 250 40 258 42 266"/>
<g class="f" style="--d:.6s">{''.join(cils)}</g>
</g>
<g class="grille">{''.join(points)}</g>''')


# ------------------------------------------------------------------ mémoire
def memoire() -> str:
    noeuds = [(96, 122), (192, 82), (302, 108), (398, 152), (138, 218), (250, 196), (354, 252),
              (82, 322), (198, 318), (306, 354), (412, 364), (148, 414), (262, 432)]
    aretes = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 5), (3, 6), (4, 5), (5, 6), (4, 7), (4, 8), (5, 8),
              (6, 9), (6, 10), (7, 8), (8, 9), (9, 10), (7, 11), (8, 11), (8, 12), (9, 12), (11, 12)]
    souvenir = [1, 5, 8, 9, 6, 5]
    hasard = random.Random(11)

    def courbe(i: int, j: int, signe: float = 0) -> str:
        (x1, y1), (x2, y2) = noeuds[i], noeuds[j]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        norme = math.hypot(dx, dy)
        f = signe or hasard.choice((-1, 1)) * hasard.uniform(6, 15)
        return f'Q{n(mx - dy / norme * f)} {n(my + dx / norme * f)} {n(x2)} {n(y2)}'

    fleches = {a: hasard.choice((-1, 1)) * hasard.uniform(6, 15) for a in aretes}
    liens = ''.join(t(f'M{noeuds[i][0]} {noeuds[i][1]} ' + courbe(i, j, fleches[(i, j)]), 'fin pale', .04 * k)
                    for k, (i, j) in enumerate(aretes))
    trajet = f'M{noeuds[souvenir[0]][0]} {noeuds[souvenir[0]][1]} '
    for i, j in zip(souvenir, souvenir[1:]):
        cle = (i, j) if (i, j) in fleches else (j, i)
        trajet += courbe(i, j, fleches[cle] * (1 if (i, j) in fleches else -1)) + ' '
    dendrites = []
    for x, y in noeuds:
        for _ in range(3):
            ang = hasard.uniform(0, 2 * math.pi)
            l1, l2 = hasard.uniform(13, 21), hasard.uniform(7, 11)
            bx, by = x + l1 * math.cos(ang), y + l1 * math.sin(ang)
            dendrites.append(f'<path class="fin" d="M{n(x)} {n(y)} L{n(bx)} {n(by)} L{n(bx + l2 * math.cos(ang + .6))} {n(by + l2 * math.sin(ang + .6))} '
                             f'M{n(bx)} {n(by)} L{n(bx + l2 * math.cos(ang - .7))} {n(by + l2 * math.sin(ang - .7))}"/>')
    corps = ''.join(
        (f'<circle class="or-plein neurone" cx="{x}" cy="{y}" r="11" style="--d:{n(1 + .25 * souvenir.index(i))}s"/>'
         if i in souvenir else f'<circle class="papier" cx="{x}" cy="{y}" r="8"/>')
        for i, (x, y) in enumerate(noeuds))
    return svg('memoire', '0 0 480 480', LIBELLES['memoire'], f'''
<g filter="url(#trait)">{liens}<g class="f" style="--d:.5s">{''.join(dendrites)}</g>
{t(trajet, 'or', .9)}
{corps}</g>
<path class="or gras signal" pathLength="1" d="{trajet}"/>''')


# ------------------------------------------------------------------ rêve et temps vécu
def reve() -> str:
    niveaux = {'E': 190, 'P': 224, 'N1': 258, 'N2': 292, 'N3': 326}
    noms = {'E': LIBELLES['eveil'], 'P': LIBELLES['paradoxal'], 'N1': 'N1', 'N2': 'N2', 'N3': 'N3'}
    nuit = [('E', 1), ('N1', 1), ('N2', 2), ('N3', 4), ('N2', 1.5), ('P', 1.2), ('N2', 2), ('N3', 3), ('N2', 1.5),
            ('P', 2.2), ('N2', 2.5), ('N3', 1.2), ('N2', 1.5), ('P', 3.2), ('N2', 2), ('P', 3.8), ('E', 1)]
    x0, x1 = 112, 440
    echelle = (x1 - x0) / sum(d for _, d in nuit)
    x, pts, paradoxal = x0, [], []
    for stade, duree in nuit:
        y, xf = niveaux[stade], x + duree * echelle
        pts += [(x, y), (xf, y)]
        if stade == 'P':
            paradoxal.append(f'M{n(x)} {y} L{n(xf)} {y}')
        x = xf
    etiquettes = ''.join(f'<text class="nom" x="{x0 - 14}" y="{y + 3.5}" text-anchor="end">{noms[s]}</text>' for s, y in niveaux.items())
    graduations = ''.join(f'<path class="fin" d="M{n(x0 + i * (x1 - x0) / 8)} 356 L{n(x0 + i * (x1 - x0) / 8)} 362"/>' for i in range(9))
    # Croissant : intersection de deux cercles.
    (ax, ay, ar), (bx, by, br) = (368, 96, 46), (390, 82, 40)
    d = math.hypot(bx - ax, by - ay)
    k = (ar * ar - br * br + d * d) / (2 * d)
    h = math.sqrt(ar * ar - k * k)
    mx, my = ax + k * (bx - ax) / d, ay + k * (by - ay) / d
    p1 = (mx + h * (by - ay) / d, my - h * (bx - ax) / d)
    p2 = (mx - h * (by - ay) / d, my + h * (bx - ax) / d)
    croissant = (f'M{n(p1[0])} {n(p1[1])} A{ar} {ar} 0 1 0 {n(p2[0])} {n(p2[1])} '
                 f'A{br} {br} 0 0 1 {n(p1[0])} {n(p1[1])} Z')
    etoiles = ''.join(f'<path class="or fin etoile" style="--d:{n(i * .7)}s" d="M{x - r} {y} L{x + r} {y} M{x} {y - r} L{x} {y + r}"/>'
                      for i, (x, y, r) in enumerate(((150, 70, 6), (226, 118, 4), (286, 56, 5), (96, 132, 4), (444, 150, 4))))
    trace = chemin(pts)
    return svg('reve', '0 0 480 480', LIBELLES['reve'], f'''
<defs>{hachures('rev')}</defs>
<g filter="url(#trait)">
<path class="f" d="{croissant}" fill="url(#rev-hf)" stroke="none"/>{t(croissant, '', .2)}
<circle class="fin pale tirets f" cx="{ax}" cy="{ay}" r="{ar}"/>
{t(trace, '', .5)}
{''.join(t(p, 'or gras', 1.3 + .2 * i) for i, p in enumerate(paradoxal))}
<path class="fin f" d="M{x0} 356 L{x1} 356"/><g class="f">{graduations}</g>
</g>
{etoiles}
<g class="f">{etiquettes}<text class="nom" x="{x0}" y="378">0 h</text><text class="nom" x="{x1}" y="378" text-anchor="end">8 h</text></g>
<circle class="or-plein voyageur" r="4.5"><animateMotion dur="14s" repeatCount="indefinite" path="{trace}"/></circle>''')


# ------------------------------------------------------------------ interfaces cerveau-machine
# Positions schématiques (système 10-10, vue de dessus, le nez en haut), en rayons de tête.
MONTAGE = {'FC3': (-.46, -.21), 'FC4': (.46, -.21), 'C3': (-.5, 0), 'Cz': (0, 0), 'C4': (.5, 0),
               'CP3': (-.46, .21), 'CPz': (0, .2), 'CP4': (.46, .21)}
REPERES = ((0, -.4), (0, .4), (-.42, -.44), (.42, -.44), (-.42, .44), (.42, .44), (-.25, -.76), (.25, -.76),
           (-.25, .76), (.25, .76), (-.75, 0), (.75, 0), (0, -.8), (0, .8), (-.25, 0), (.25, 0), (0, -.2))


def onde(largeur: float, amplitude: float, graine: int) -> str:
    """Un tracé périodique sur `largeur`, dessiné deux fois de suite pour défiler sans raccord."""
    hasard = random.Random(graine)
    phases = [hasard.uniform(0, 2 * math.pi) for _ in range(4)]
    pts = []
    for i in range(int(2 * largeur / 2) + 1):
        x = i * 2
        u = 2 * math.pi * x / largeur
        enveloppe = 1 + .55 * math.sin(2 * u + phases[0])
        y = amplitude * (enveloppe * .62 * math.sin(13 * u + phases[1]) + .26 * math.sin(29 * u + phases[2])
                         + .3 * math.sin(5 * u + phases[3]))
        pts.append((x, y))
    return chemin(pts)


def montage(prefixe: str = 'bci', toutes_etiquettes: bool = False, voies: tuple = ('C3', 'Cz', 'C4')) -> str:
    """Une tête vue de dessus, huit électrodes au-dessus du cortex moteur et des tracés dessinés (pas des enregistrements)."""
    cx, cy, r = 240, 178, 128
    haut_traces = 360
    pas = 30 if len(voies) <= 3 else 17
    boite_h = haut_traces + pas * len(voies) + 14
    reperes = ''.join(f'<circle class="fin pale" cx="{n(cx + x * r)}" cy="{n(cy + y * r)}" r="2.6"/>' for x, y in REPERES)
    electrodes, noms = [], []
    for nom, (x, y) in MONTAGE.items():
        ex, ey = cx + x * r, cy + y * r
        classe = 'or-plein' if nom in ('C3', 'C4') else 'papier'
        electrodes.append(f'<circle class="{classe} electrode" cx="{n(ex)}" cy="{n(ey)}" r="7.5" '
                          f'style="--d:{n(.6 + .08 * len(electrodes))}s"/>')
        if toutes_etiquettes or nom in ('C3', 'Cz', 'C4'):
            dessous = y >= 0
            noms.append(f'<text class="nom" x="{n(ex)}" y="{n(ey + (21 if dessous else -13))}" text-anchor="middle">{nom}</text>')
    largeur = 340
    traces = []
    for i, nom in enumerate(voies):
        y = haut_traces + i * pas
        traces.append(f'<text class="nom" x="80" y="{n(y + 3.5)}" text-anchor="end">{nom}</text>'
                      f'<g transform="translate(92 {n(y)})"><path class="defile {"or" if nom in ("C3", "C4") else ""}" '
                      f'style="animation-duration:{n(11 + 1.7 * (i % 3))}s" d="{onde(largeur, 8.5 if len(voies) <= 3 else 5.5, 31 + i)}"/></g>')
    return svg(f'montage {prefixe}', f'0 0 480 {n(boite_h)}', LIBELLES['bci'], f'''
<defs><clipPath id="{prefixe}-fenetre"><rect x="92" y="{haut_traces - 20}" width="{largeur}" height="{n(pas * len(voies) + 24)}"/></clipPath></defs>
<g filter="url(#trait)">
{t(f'M{cx + r} {cy} A{r} {r} 0 1 1 {cx + r} {n(cy - .4)}', 'gras')}
{t(f'M{cx - 15} {cy - r + 4} L{cx} {cy - r - 17} L{cx + 15} {cy - r + 4}', '', .2)}
{t(f'M{cx - r + 1} {cy - 17} q-13 17 0 34', '', .3)}{t(f'M{cx + r - 1} {cy - 17} q13 17 0 34', '', .3)}
<path class="fin pale tirets f" d="M{cx} {cy - r} L{cx} {cy + r} M{cx - r} {cy} L{cx + r} {cy}"/>
<circle class="fin pale tirets f" cx="{cx}" cy="{cy}" r="{r / 2}"/>
<g class="f">{reperes}</g>
{''.join(electrodes)}
</g>
<g class="f" style="--d:.9s">{''.join(noms)}</g>
<g class="traces f" style="--d:1.1s" clip-path="url(#{prefixe}-fenetre)">{''.join(traces)}</g>''')


# ------------------------------------------------------------------ théorie de la simulation
def simulation(bits: str = '') -> str:
    def point(i: float, j: float, k: float) -> tuple[float, float]:
        return 240 + (i - j) * 72, 218 + (i + j - 2) * 36 - (k - 1) * 84

    aretes = []
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                    if i + di < 3 and j + dj < 3 and k + dk < 3:
                        (x1, y1), (x2, y2) = point(i, j, k), point(i + di, j + dj, k + dk)
                        aretes.append(t(f'M{n(x1)} {n(y1)} L{n(x2)} {n(y2)}', 'fin pale', .012 * len(aretes)))
    noeuds = ''.join(f'<circle class="plein" cx="{n(x)}" cy="{n(y)}" r="2.7"/>'
                     for x, y in (point(i, j, k) for i in range(3) for j in range(3) for k in range(3)))
    source, bout_arete, bout_diagonale = point(0, 2, 0), point(2, 2, 0), point(2, 0, 2)
    arete = f'M{n(source[0])} {n(source[1])} L{n(bout_arete[0])} {n(bout_arete[1])}'
    diagonale = f'M{n(source[0])} {n(source[1])} L{n(bout_diagonale[0])} {n(bout_diagonale[1])}'
    ruban = (f'<text class="ruban-bits f" x="240" y="446" text-anchor="middle" textLength="372" lengthAdjust="spacing">'
             f'{html.escape(bits[:46])}</text>') if bits else ''
    return svg('simulation', '0 0 480 480', LIBELLES['simulation'], f'''
<g filter="url(#trait)">{''.join(aretes)}<g class="f" style="--d:.5s">{noeuds}</g>
{t(arete, 'gras', .9)}{t(diagonale, 'or gras', 1.1)}
<circle class="papier" cx="{n(source[0])}" cy="{n(source[1])}" r="6.5"/></g>
<circle class="plein voyageur" r="4"><animateMotion dur="5s" repeatCount="indefinite" path="{arete}"/></circle>
<circle class="or-plein voyageur" r="4"><animateMotion dur="5s" repeatCount="indefinite" path="{diagonale}"/></circle>
{ruban}''')
