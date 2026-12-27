/* Le mouvement suit le défilement dans les deux sens. La liste HTML reste la seule
   source de l'ordre des passages, y compris si l'on lit sans animation. */
(() => {
  'use strict';
  const heros = document.getElementById('heros');
  const recit = document.getElementById('recit');
  const plan = heros.querySelector('.heros-plan');
  const tete = heros.querySelector('.heros-tete');
  const defiler = heros.querySelector('.heros-defiler');
  const crans = [...heros.querySelectorAll('.cran')];
  const temps = [...recit.querySelectorAll('.temps')];
  const calme = matchMedia('(prefers-reduced-motion: reduce)');
  const etroit = matchMedia('not all and (min-width: 900px) and (orientation: landscape)');
  const lisse = (a, b, x) => {
    const u = Math.min(1, Math.max(0, (x - a) / (b - a)));
    return u * u * (3 - 2 * u);
  };
  const regler = (el, cle, valeur) => el.style.setProperty(cle, valeur.toFixed(3));

  // Les fragments de la cellule qui se disperse gardent leur pointillé.
  recit.querySelectorAll('.d-scene path').forEach(p => {
    if (!p.closest('.dispersion')) p.setAttribute('pathLength', '1');
  });

  let hauteur, debut, pas, fin, anime = false;
  function image() {
    if (!anime) return;
    const y = scrollY - heros.offsetTop;
    const p = y / debut;
    const titre = 1 - lisse(.04, .34, p);
    regler(plan, '--titre', titre);
    plan.style.setProperty('--monte', `${(-(1 - titre) * .06 * hauteur).toFixed(1)}px`);
    regler(plan, '--note', 1 - lisse(.02, .10, p));
    defiler.style.visibility = p >= .1 ? 'hidden' : '';
    tete.style.visibility = titre < .004 ? 'hidden' : '';

    // Au cran, le texte est en place et le dernier trait vient de se terminer.
    const q = p < 1 ? 1.25 * p - .45 : (y - debut) / pas + .8;
    temps.forEach((passage, i) => {
      const u = q - i;
      const arrivee = lisse(-.08, .27, u);
      const sortie = i === temps.length - 1 ? 0 : lisse(.84, 1.07, u);
      const visible = arrivee * (1 - sortie);
      if (visible < .001) {
        if (passage.classList.contains('actif')) {
          passage.classList.remove('actif');
          passage.removeAttribute('style');
        }
        return;
      }
      passage.classList.add('actif');
      regler(passage, '--visible', visible);
      regler(passage, '--titre', arrivee);
      regler(passage, '--texte', lisse(.08, .38, u));
      regler(passage, '--sortie', sortie);
      regler(passage, '--trait', lisse(.02, .63, u));
      regler(passage, '--or-visible', lisse(.22, .58, u));
      regler(passage, '--detail', lisse(.32, .72, u));
    });
    // L'appel reste centré dans l'espace disponible au-dessus du pied de page.
    if (y > fin) recit.style.setProperty('--pied-visible', `${y - fin}px`);
    else recit.style.removeProperty('--pied-visible');
  }

  function mesurer() {
    // Au changement de mode, retrouver le passage lu malgré la nouvelle hauteur de la page.
    const avant = anime;
    const lecture = avant ? temps.findIndex(t => t.classList.contains('actif')) :
      temps.findIndex(t => {
        const r = t.getBoundingClientRect();
        return r.top <= innerHeight / 2 && r.bottom >= innerHeight / 2;
      });
    hauteur = plan.offsetHeight;
    // Si la fenêtre est trop basse, ou les caractères très agrandis, laisser défiler
    // tout le contenu normalement plutôt que de tronquer un passage.
    anime = !calme.matches && hauteur >= (etroit.matches ? 510 : 420);
    const racine = document.documentElement;
    racine.classList.toggle('recit-anime', anime);
    if (anime) {
      const tropHaut = temps.some(t => t.scrollHeight > hauteur + 1 ||
        (etroit.matches && t.querySelector('.scene')?.offsetHeight < 120));
      if (tropHaut) {
        anime = false;
        racine.classList.remove('recit-anime');
      }
    }
    // Les légendes gardent la même taille, quelle que soit la largeur du dessin.
    recit.querySelectorAll('.d-scene').forEach(s => {
      if (!s.querySelector('.nom')) return;
      const largeur = Math.min(s.clientWidth, s.clientHeight * 4 / 3);
      if (largeur) s.style.setProperty('--zoom', Math.min(2.2, 640 / largeur).toFixed(3));
    });
    if (!anime) {
      plan.removeAttribute('style');
      tete.style.visibility = '';
      defiler.style.visibility = '';
      recit.style.removeProperty('--pied-visible');
      if (avant && lecture >= 0) temps[lecture].scrollIntoView({ block: 'center', behavior: 'instant' });
      return;
    }
    debut = crans[0].offsetTop;
    pas = (crans[crans.length - 1].offsetTop - debut) / (crans.length - 1);
    fin = heros.offsetHeight - hauteur;
    if (!avant && lecture >= 0) window.scrollTo({ top: heros.offsetTop + crans[lecture].offsetTop, behavior: 'instant' });
    image();
  }

  // Le contact et le récit sont épinglés. Pour un lien direct ou au clavier, viser leur cran.
  function rejoindre(id, behavior = 'instant') {
    if (!anime) return;
    if (id === '#recit' || id === '#contact') {
      const cran = id === '#recit' ? crans[0] : crans[crans.length - 1];
      window.scrollTo({ top: heros.offsetTop + cran.offsetTop, behavior });
    }
  }
  defiler.addEventListener('click', () => rejoindre('#recit', 'smooth'));
  // Avec scroll-snap-stop, WebKit arrête aussi les touches Début et Fin au cran voisin.
  addEventListener('keydown', e => {
    if (!anime || e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if (e.key !== 'Home' && e.key !== 'End') return;
    if (e.target.closest?.('input, textarea, select, [contenteditable]')) return;
    e.preventDefault();
    window.scrollTo({ top: e.key === 'Home' ? 0 : document.documentElement.scrollHeight, behavior: 'instant' });
  });
  recit.addEventListener('focusin', e => {
    if (e.target.closest('#contact')) rejoindre('#contact');
  });
  addEventListener('hashchange', () => rejoindre(location.hash));
  let attente = false;
  addEventListener('scroll', () => {
    if (attente || !anime) return;
    attente = true;
    requestAnimationFrame(() => { attente = false; image(); });
  }, { passive: true });
  addEventListener('resize', mesurer);
  calme.addEventListener('change', mesurer);
  document.fonts?.ready.then(mesurer);
  mesurer();
  rejoindre(location.hash);
})();
