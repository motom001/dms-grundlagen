// Klickentwurf der Ablago-App fürs Handy (dms-clients#72, Phase 3).
// Ein Entwurf, keine App: reines HTML, CSS und JavaScript ohne Abhängigkeiten, läuft auch als Datei ohne Server.
// Alles bleibt im Speicher des Browsers; nichts wird gespeichert oder gesendet.
//
// Aufbau: Zustand (Z) → zeichnen() baut den Bildschirm als HTML. Klicks laufen über data-act (siehe AKTIONEN).
(function () {
  'use strict';

  const TEXTE = window.TEXTE;
  const QUELLE = window.DATEN;

  // ---------- Zustand ----------
  let Z;
  function neuerZustand(sprache) {
    const d = JSON.parse(JSON.stringify(QUELLE));
    return {
      sprache: sprache || 'de',
      d,
      stapel: [{ s: 'start' }],
      tab: 'start',
      blatt: null, // Blatt über dem Bildschirm: zuordnen, weitergeben, spaeter, notiz
      toast: null,
      offline: false, // ohne Verbindung (Z.netz sagt, warum)
      netz: 'ok', // ok, kein (kein Netz), ablago (Netz da, Ablago antwortet nicht)
      vorschlaege: false, // Vorschläge zur Führung zeigen, noch nicht beschlossen
      favsOffline: false,
      faceOk: false,
      mitTiteln: false,
      uhr: '08:12',
      q: '',
      kam: null,
      zoom: 1,
      erledigt: [], // für „Rückgängig“
      notizen: {},
    };
  }

  // ---------- Hilfen ----------
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  function t(k, vars) {
    let s = TEXTE[Z.sprache][k];
    if (s === undefined) s = TEXTE.de[k] !== undefined ? TEXTE.de[k] : k;
    if (vars) for (const [n, w] of Object.entries(vars)) s = s.split('{' + n + '}').join(w);
    return s;
  }
  // Wert in der aktuellen Sprache: {de, en} oder Zeichenkette
  const L = (x) => (x && typeof x === 'object' && !Array.isArray(x) && ('de' in x || 'en' in x) ? x[Z.sprache] || x.de : x);
  const seitenText = (n) => (n === 1 ? t('seite1') : t('seiten', { n }));
  const oben = () => Z.stapel[Z.stapel.length - 1];
  const mappe = (id) => Z.d.mappen[id];
  const offlineDa = (id) => Z.favsOffline && mappe(id) && mappe(id).stern;
  const norm = (s) => String(s).toLowerCase().replace(/[\s\-–./]/g, '');

  // ---------- Symbole (24er Raster, Strich) ----------
  const P = {
    start: '<path d="M4 11 12 4l8 7v8a1 1 0 0 1-1 1h-5v-6h-4v6H5a1 1 0 0 1-1-1z"/>',
    suche: '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    todo: '<path d="M4 6.5 5.5 8 8 5M4 12.5 5.5 14 8 11M4 18.5 5.5 20 8 17M11 6.5h9M11 12.5h9M11 18.5h9"/>',
    stern: '<path d="m12 3.5 2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
    kamera: '<path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    rechts: '<path d="m9 5 7 7-7 7"/>',
    links: '<path d="m15 5-7 7 7 7"/>',
    mikro: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4"/>',
    code: '<path d="M4 8V5h3M17 5h3v3M20 16v3h-3M7 19H4v-3M8 9v6M11 9v6M14 9v6M16.5 9v6"/>',
    post: '<path d="M4 13h4l1.5 2.5h5L16 13h4M4 13l2.5-7h11l2.5 7v6H4z"/>',
    teilen: '<path d="M12 3v12M7.5 7.5 12 3l4.5 4.5M6 11H5v9h14v-9h-1"/>',
    vorzeigen: '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
    info: '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5M12 8v.5"/>',
    haken: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    schloss: '<rect x="5.5" y="10.5" width="13" height="9" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
    blitz: '<path d="M13 3 6 13h5l-1 8 7-10h-5z"/>',
    x: '<path d="m6 6 12 12M18 6 6 18"/>',
    person: '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/>',
    offline: '<path d="M3 3l18 18M8.5 16.5a5 5 0 0 1 7 0M5 12.5a10 10 0 0 1 4-2.3M19 12.5a10 10 0 0 0-3.6-2.2M2 9a14 14 0 0 1 4.2-2.6M22 9a14 14 0 0 0-9.4-3.9M12 20h.01"/>',
    dokument: '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M9.5 12h6M9.5 15h6M9.5 18h4"/>',
    mappe: '<path d="M3.5 7V18a1 1 0 0 0 1 1h15a1 1 0 0 0 1-1V9a1 1 0 0 0-1-1h-8l-2-2.5h-5a1 1 0 0 0-1 1z"/>',
    org: '<path d="M4 20V8l8-4 8 4v12M8 20v-6h8v6M3 20h18"/>',
    gesicht: '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M9 9v1.5M15 9v1.5M12 9v4.5h-1M9 16a4.5 4.5 0 0 0 6 0"/>',
    plus: '<path d="M12 5v14M5 12h14"/>',
    minus: '<path d="M5 12h14"/>',
    uhr: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    weiter: '<path d="M4 12h12M12 7l5 5-5 5M20 5v14"/>',
    lupe: '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5M8.5 11h5M11 8.5v5"/>',
  };
  const sym = (n, k = '') => `<svg class="sym ${k}" viewBox="0 0 24 24" aria-hidden="true">${P[n] || ''}</svg>`;
  const logo = '<svg class="logo" viewBox="0 0 96 96" aria-hidden="true"><path d="M12 60H28c4 8 11 12 20 12s16-4 20-12H84v16a6 6 0 0 1-6 6H18a6 6 0 0 1-6-6Z" fill="#1F4E79"/><g transform="rotate(-12 48 32)"><rect x="33" y="12" width="30" height="40" rx="4" fill="#E8A33D"/></g></svg>';
  const appSymbol = '<svg viewBox="0 0 96 96" aria-hidden="true"><rect width="96" height="96" rx="21" fill="#1F4E79"/><path d="M12 60H28c4 8 11 12 20 12s16-4 20-12H84v16a6 6 0 0 1-6 6H18a6 6 0 0 1-6-6Z" fill="#fff"/><g transform="rotate(-12 48 32)"><rect x="33" y="12" width="30" height="40" rx="4" fill="#E8A33D"/></g></svg>';

  // ---------- Bausteine ----------
  const kopfZurueck = (titel, rechts = '') => `
    <div class="nav"><button class="nav-zurueck" data-act="zurueck">${sym('links')}<span>${esc(titel)}</span></button><span class="nav-rechts">${rechts}</span></div>`;
  const plakette = () => (Z.offline ? `<div class="plakette">${sym('offline')}${esc(t(Z.netz === 'ablago' ? 'offline.ablago' : 'offline.plakette'))}</div>` : '');
  // Kennzeichen für Vorschläge zur Führung, die noch nicht beschlossen sind
  const tag = () => `<span class="vorschlag-tag">${esc(t('vorschlag.tag'))}</span>`;
  const vorschlag = () => Z.vorschlaege;
  function suchfeld(aktiv) {
    if (!aktiv) {
      return `<button class="suchfeld" data-act="tab" data-arg="suche">${sym('suche')}<span>${esc(t('suchfeld'))}</span><span class="suchfeld-rechts">${sym('code')}${sym('mikro')}</span></button>`;
    }
    return `<label class="suchfeld suchfeld-aktiv">${sym('suche')}<input id="suche" type="search" autocomplete="off" enterkeyhint="search" placeholder="${esc(t('suchfeld'))}" value="${esc(Z.q)}">
      <span class="suchfeld-rechts">${Z.q ? `<button data-act="sucheLeeren" aria-label="${esc(t('suche.leeren'))}">${sym('x')}</button>` : ''}<button data-act="code" aria-label="${esc(t('suche.code'))}">${sym('code')}</button><button data-act="diktieren" aria-label="${esc(t('suche.diktieren'))}">${sym('mikro')}</button></span></label>`;
  }
  function zeile({ act, arg, symbol, titel, unter, rechts = sym('rechts', 'chev'), punkt, klasse = '' }) {
    return `<button class="zeile ${klasse}" data-act="${act}" data-arg="${esc(arg || '')}">
      ${punkt ? `<span class="punkt punkt-${punkt}"></span>` : symbol ? `<span class="zeile-sym">${symbol}</span>` : ''}
      <span class="zeile-text"><span class="zeile-titel">${titel}</span>${unter ? `<span class="zeile-unter">${unter}</span>` : ''}</span>
      ${rechts}</button>`;
  }
  const wann = (w) => (w === 'gestern' || w === 'heute' || w === 'vorgestern' ? t(w) : w);
  const fristText = (a) => `${esc(t('bis', { d: a.bis }))} · ${esc(t('nochTage', { n: a.tage }))}`;

  // Eine Seite eines Dokuments, gezeichnet aus den Angaben (kein echtes PDF)
  function seite(dok, nr = 1) {
    const z = dok.zeilen || [];
    if (dok.form === 'beleg') {
      return `<div class="blatt-papier beleg"><div class="beleg-kopf">${esc(dok.absender)}</div><div class="beleg-klein">Lindenweg 4 · 34569 Ahornfeld</div><hr>
        ${z.map(([a, b], i) => `<div class="beleg-zeile ${i === 4 ? 'beleg-summe' : ''}"><span>${esc(a)}</span><span>${esc(b)}</span></div>${i === 0 || i === 3 ? '<hr>' : ''}`).join('')}
        <hr><div class="beleg-klein mitte">Garantie 2 Jahre ab Kaufdatum</div></div>`;
    }
    if (dok.form === 'karte') {
      return `<div class="blatt-papier karte-hg"><div class="karte"><div class="karte-kopf">${esc(dok.absender)}</div><div class="karte-chip"></div>
        <div class="karte-name">${esc(z[0][0])}</div><div class="karte-zeile">${esc(z[1][0])}<b>${esc(z[1][1])}</b></div><div class="karte-zeile">${esc(z[2][0])}<b>${esc(z[2][1])}</b></div></div></div>`;
    }
    if (nr > 1) {
      return `<div class="blatt-papier brief"><div class="linien">${'<i></i>'.repeat(14)}</div><div class="brief-seite">${esc(t('seite'))} ${nr}</div></div>`;
    }
    return `<div class="blatt-papier brief"><div class="brief-kopf"><b>${esc(dok.absender)}</b><span>${esc(dok.datum || '17.12.2026')}</span></div>
      <div class="brief-an">Lena Becker<br>Lindenstraße 23<br>34569 Ahornfeld</div>
      <div class="brief-betreff">${esc(L(dok.betreff) || L(dok.titel))}</div>
      ${z.map(([a, b]) => `<div class="brief-zeile"><span>${esc(a)}</span><b>${esc(b)}</b></div>`).join('')}
      <div class="linien">${'<i></i>'.repeat(6)}</div></div>`;
  }
  const miniSeite = () => '<span class="mini-seite"><i></i><i></i><i></i></span>';

  // ---------- Bildschirme ----------
  const B = {};

  B.start = () => {
    const post = Z.d.post;
    const faellig = Z.d.aufgaben.filter((a) => a.bei === 'ich').sort((a, b) => a.tage - b.tage);
    return `<div class="seite-inhalt">${plakette()}
      <div class="grosskopf"><h1>${logo}${esc(t('start.titel'))}</h1><span class="avatar">L</span></div>
      ${suchfeld(false)}
      <p class="tipp">${esc(t('start.tipp'))}</p>
      <button class="knopf haupt gross" data-act="kamera">${sym('kamera')}${esc(t('start.fotografieren'))}</button>
      ${vorschlag() && post.length && !Z.offline ? `<button class="jetzt-dran" data-act="reihe">${tag()}<span class="jetzt-text"><b>${esc(t('jetzt.titel'))}</b><span>${esc(t(post.length === 1 ? 'jetzt.text1' : 'jetzt.text', { n: post.length }))}</span></span><span class="jetzt-los">${esc(t('jetzt.los'))}${sym('rechts')}</span></button>` : ''}
      ${Z.d.wartet.length ? `<div class="abschnitt"><h2>${esc(t('start.wartet'))}</h2><span class="zahl">${Z.d.wartet.length}</span></div>
      <div class="gruppe">${Z.d.wartet.map((p) => zeile({ act: 'toast', arg: 'erfasst.wartetText', symbol: sym('uhr'), titel: esc(L(p.titel)), unter: esc(t('start.wartetText')), rechts: '' })).join('')}</div>` : ''}
      <div class="abschnitt"><h2>${esc(t('start.neuePost'))}</h2><span class="zahl">${post.length || ''}</span></div>
      <div class="gruppe">${post.length ? post.map((p) => zeile({ act: 'post', arg: p.id, symbol: sym('post'), titel: esc(L(p.titel)), unter: `${esc(wann(p.wann))} · ${esc(seitenText(p.seiten))}${p.wartet && Z.offline ? ' · ' + esc(t('post.wartet')) : ''}` })).join('') : `<p class="leer">${esc(t('start.allesZugeordnet'))}</p>`}</div>
      <div class="abschnitt"><h2>${esc(t('start.baldFaellig'))}</h2></div>
      <div class="gruppe">${faellig.length ? faellig.map((a) => zeile({ act: 'mappe', arg: a.mappe, punkt: a.tage <= 21 ? 'warn' : 'ruhig', titel: esc(L(a.titel)), unter: fristText(a), rechts: '' })).join('') : `<p class="leer">${esc(t('start.nichtsFaellig'))}</p>`}</div>
    </div>`;
  };

  // Suche: gleiche Suche für Name, Nummer und Wörter aus dem Brief
  function suchen(q) {
    const n = norm(q);
    const mappen = [];
    const doks = [];
    if (!n) return { mappen, doks };
    for (const [id, m] of Object.entries(Z.d.mappen)) {
      if (Z.offline && !offlineDa(id)) continue;
      const titel = L(m.titel);
      let treffer = norm(titel).includes(n) || norm(m.titel.de || m.titel).includes(n) || norm(m.titel.en || m.titel).includes(n);
      let unter = m.org ? L(m.art) : L(m.typ);
      for (const [f, w] of m.felder || []) {
        const wert = w && w.ref ? mappe(w.ref).titel : L(w);
        if (norm(wert).includes(n)) {
          treffer = true;
          unter = `${L(f)}: ${wert}`;
          break;
        }
      }
      if (treffer) mappen.push({ id, titel, unter, org: m.org });
    }
    for (const [mid, m] of Object.entries(Z.d.mappen)) {
      if (Z.offline && !offlineDa(mid)) continue;
      for (const did of m.doks || []) {
        const dk = Z.d.doks[did];
        const text = [dk.titel.de, dk.titel.en, dk.absender, L(dk.betreff) || '', ...(dk.zeilen || []).flat()].join(' ');
        if (norm(text).includes(n) && !mappen.some((x) => x.id === mid && norm(L(dk.titel)) === norm(x.titel))) {
          doks.push({ id: did, mappe: mid, titel: L(dk.titel), unter: L(m.titel) });
        }
      }
    }
    return { mappen, doks };
  }
  function suchErgebnisse() {
    if (!Z.q) {
      const bsp = Z.d.beispiele[Z.sprache];
      return `<div class="chips"><span class="chips-titel">${esc(t('suche.vorschlaege'))}</span>${bsp.map((b) => `<button class="chip" data-act="suchwort" data-arg="${esc(b)}">${esc(b)}</button>`).join('')}</div>
        <div class="abschnitt klein"><h3>${esc(t('suche.zuletzt'))}</h3></div>
        <div class="gruppe">${Z.d.zuletzt.map((id) => zeile({ act: 'mappe', arg: id, symbol: sym('mappe'), titel: esc(L(mappe(id).titel)), unter: esc(L(mappe(id).typ)) })).join('')}</div>`;
    }
    const { mappen, doks } = suchen(Z.q);
    if (!mappen.length && !doks.length) {
      return `<div class="leer-gross"><b>${esc(t('suche.nichts', { q: Z.q }))}</b><span>${esc(Z.offline ? t(Z.netz === 'ablago' ? 'offline.sucheHinweisAblago' : 'offline.sucheHinweis') : t('suche.nichtsTipp'))}</span></div>`;
    }
    return `${mappen.length ? `<div class="abschnitt klein"><h3>${esc(t('suche.mappen'))}</h3></div><div class="gruppe">${mappen.map((m) => zeile({ act: 'mappe', arg: m.id, symbol: sym(m.org ? 'org' : 'mappe'), titel: esc(m.titel), unter: esc(m.unter) })).join('')}</div>` : ''}
      ${doks.length ? `<div class="abschnitt klein"><h3>${esc(t('suche.dokumente'))}</h3></div><div class="gruppe">${doks.map((d) => zeile({ act: 'dok', arg: d.id, symbol: miniSeite(), titel: esc(d.titel), unter: esc(d.unter) })).join('')}</div>` : ''}`;
  }
  B.suche = () => `<div class="seite-inhalt">${plakette()}<div class="grosskopf"><h1>${esc(t('suche.titel'))}</h1></div>
    ${suchfeld(true)}${Z.offline ? `<p class="tipp">${esc(t(Z.netz === 'ablago' ? 'offline.sucheHinweisAblago' : 'offline.sucheHinweis'))}</p>` : ''}<div id="ergebnisse">${suchErgebnisse()}</div></div>`;

  B.favs = () => {
    const favs = Object.entries(Z.d.mappen).filter(([, m]) => m.stern);
    return `<div class="seite-inhalt">${plakette()}<div class="grosskopf"><h1>${esc(t('favs.titel'))}</h1></div>
      <div class="gruppe"><div class="zeile schalter-zeile"><span class="zeile-text"><span class="zeile-titel">${esc(t('favs.offlineSchalter'))}</span><span class="zeile-unter">${esc(Z.favsOffline ? t('favs.offlineAn') : t('favs.offlineAus'))}</span></span>
        <button class="schalter ${Z.favsOffline ? 'an' : ''}" role="switch" aria-checked="${Z.favsOffline}" data-act="favsOffline" aria-label="${esc(t('favs.offlineSchalter'))}"><i></i></button></div></div>
      <div class="gruppe">${favs.length ? favs.map(([id, m]) => {
        const nicht = Z.offline && !offlineDa(id);
        return zeile({ act: 'mappe', arg: id, symbol: sym('stern', 'gefuellt'), titel: esc(L(m.titel)), unter: esc(nicht ? t('offline.nichtDabei') : `${L(m.typ)} · ${m.doks.length} ${L({ de: 'Dokumente', en: 'documents' })}`), klasse: nicht ? 'blass' : '' });
      }).join('') : `<p class="leer">${esc(t('favs.leer'))}</p>`}</div></div>`;
  };

  B.todo = () => {
    const meine = Z.d.aufgaben.filter((a) => a.bei === 'ich').sort((a, b) => a.tage - b.tage);
    const tom = Z.d.aufgaben.filter((a) => a.bei === 'tom');
    const wisch = (a) => `<div class="wisch" data-wisch="${a.id}">
        <div class="wisch-knoepfe"><button class="wisch-weiter" data-act="weitergeben" data-arg="${a.id}">${esc(t('mappe.weitergeben'))}</button><button class="wisch-erledigt" data-act="erledigt" data-arg="${a.id}">${esc(t('mappe.erledigt'))}</button></div>
        <div class="wisch-vorne">${zeile({ act: 'aufgabeOeffnen', arg: a.id, punkt: a.tage <= 21 ? 'warn' : 'ruhig', titel: esc(L(a.titel)), unter: `${esc(L(mappe(a.mappe).titel))} · ${fristText(a)}`, rechts: '' })}</div></div>`;
    return `<div class="seite-inhalt">${plakette()}<div class="grosskopf"><h1>${esc(t('todo.titel'))}</h1></div>
      <div class="segment"><button class="an">${esc(t('todo.liste'))}</button><button data-act="toast" data-arg="todo.monatHinweis">${esc(t('todo.monat'))}</button><button data-act="toast" data-arg="todo.monatHinweis">${esc(t('todo.jahr'))}</button></div>
      <div class="abschnitt klein"><h3>${esc(t('todo.fristen'))}</h3></div>
      <div class="gruppe">${meine.length ? meine.map(wisch).join('') : `<p class="leer">${esc(t('todo.leer'))}</p>`}</div>
      ${Z.d.post.length ? `<div class="abschnitt klein"><h3>${esc(t('todo.post'))}</h3></div><div class="gruppe">${Z.d.post.map((p) => zeile({ act: 'post', arg: p.id, symbol: sym('post'), titel: esc(L(p.titel)), unter: `${esc(wann(p.wann))} · ${esc(seitenText(p.seiten))}` })).join('')}</div>` : ''}
      ${tom.length ? `<div class="abschnitt klein"><h3>${esc(t('todo.beiTom'))}</h3></div><div class="gruppe">${tom.map((a) => zeile({ act: 'aufgabeOeffnen', arg: a.id, symbol: sym('person'), titel: esc(L(a.titel)), unter: `${esc(L(mappe(a.mappe).titel))} · ${fristText(a)}` })).join('')}</div>` : ''}
      ${meine.length ? `<p class="fuss">${esc(t('todo.wischen'))}</p>` : ''}</div>`;
  };

  B.mappe = ({ id }) => {
    const m = mappe(id);
    const zurueckTitel = Z.stapel.length > 1 ? zurueckName(Z.stapel[Z.stapel.length - 2]) : t('tab.' + Z.tab);
    if (Z.offline && !offlineDa(id)) {
      return `${kopfZurueck(zurueckTitel)}<div class="seite-inhalt">${plakette()}<div class="leer-gross">${sym('offline', 'gross')}<b>${esc(t('offline.nichtDabei'))}</b><span>${esc(m.stern ? t('favs.offlineAus') : t('offline.nurMitNetz'))}</span></div></div>`;
    }
    if (m.org) {
      const dazu = Object.entries(Z.d.mappen).filter(([, x]) => (x.felder || []).some(([, w]) => w && w.ref === id));
      return `${kopfZurueck(zurueckTitel)}<div class="seite-inhalt">${plakette()}<div class="mappe-kopf"><span class="mappe-typ">${esc(L(m.art))}</span><h1>${esc(m.titel)}</h1></div>
        <div class="gruppe">${dazu.map(([mid, x]) => zeile({ act: 'mappe', arg: mid, symbol: sym('mappe'), titel: esc(L(x.titel)), unter: esc(L(x.typ)) })).join('')}</div></div>`;
    }
    const aufgabe = Z.d.aufgaben.find((a) => a.mappe === id);
    const notiz = aufgabe && Z.notizen[aufgabe.id];
    let kasten = '';
    if (aufgabe && aufgabe.bei === 'ich') {
      kasten = `<div class="aufgabe-kasten"><span class="aufgabe-label">${esc(t('mappe.aufgabe'))}</span><b>${esc(L(aufgabe.titel))} ${esc(t('bis', { d: aufgabe.bis }))}</b>
        <span>${esc(t('nochTage', { n: aufgabe.tage }))}${aufgabe.unter ? ' · ' + esc(L(aufgabe.unter)) : ''}</span>
        ${notiz ? `<span class="notiz">„${esc(notiz)}“</span>` : ''}
        <div class="aufgabe-knoepfe"><button class="knopf haupt" data-act="erledigt" data-arg="${aufgabe.id}" ${Z.offline ? 'disabled' : ''}>${esc(t('mappe.erledigt'))}</button><button class="knopf neben" data-act="weitergeben" data-arg="${aufgabe.id}" ${Z.offline ? 'disabled' : ''}>${esc(t('mappe.weitergeben'))}</button><button class="knopf neben" data-act="spaeter" data-arg="${aufgabe.id}" ${Z.offline ? 'disabled' : ''}>${esc(t('mappe.spaeter'))}</button></div>
        ${Z.offline ? `<span class="hinweis-klein">${esc(t('offline.nurMitNetz'))}</span>` : `<button class="link" data-act="notiz" data-arg="${aufgabe.id}">${esc(t('mappe.notiz'))}</button>`}</div>`;
    } else if (aufgabe && aufgabe.bei === 'tom') {
      kasten = `<div class="aufgabe-kasten ruhig"><span class="aufgabe-label">${esc(t('mappe.beiTom'))}</span><b>${esc(L(aufgabe.titel))} ${esc(t('bis', { d: aufgabe.bis }))}</b><span>${esc(t('mappe.beiTomText'))}</span>${notiz ? `<span class="notiz">„${esc(notiz)}“</span>` : ''}</div>`;
    }
    const felder = m.felder.map(([f, w]) => {
      if (w && w.ref) return `<button class="feld" data-act="mappe" data-arg="${w.ref}"><span>${esc(L(f))}</span><b class="verweis">${sym('org')}${esc(mappe(w.ref).titel)}${sym('rechts', 'chev')}</b></button>`;
      return `<div class="feld"><span>${esc(L(f))}</span><b>${esc(L(w))}</b></div>`;
    }).join('');
    const doks = m.doks.map((did) => {
      const dk = Z.d.doks[did];
      return `<div class="zeile dok-zeile"><button class="dok-teil" data-act="dok" data-arg="${did}">${miniSeite()}<span class="zeile-text"><span class="zeile-titel">${esc(L(dk.titel))}</span><span class="zeile-unter">${esc(seitenText(dk.seiten))}</span></span></button>
        <button class="knopf klein-knopf" data-act="vorzeigen" data-arg="${did}">${esc(t('mappe.vorzeigen'))}</button></div>`;
    }).join('');
    return `${kopfZurueck(zurueckTitel, `<button class="stern-knopf ${m.stern ? 'an' : ''}" data-act="stern" data-arg="${id}" aria-pressed="${!!m.stern}" aria-label="${esc(m.stern ? t('mappe.favorit') : t('mappe.keinFavorit'))}">${sym('stern', m.stern ? 'gefuellt' : '')}</button>`)}
      <div class="seite-inhalt">${plakette()}<div class="mappe-kopf"><span class="mappe-typ">${esc(L(m.typ))}</span><h1>${esc(L(m.titel))}</h1></div>
      ${kasten}<div class="gruppe felder">${felder}</div>
      <div class="abschnitt"><h2>${esc(t('mappe.dokumente'))}</h2><span class="zahl">${m.doks.length}</span></div>
      <div class="gruppe">${doks}</div>
      ${offlineDa(id) ? `<p class="fuss">${sym('schloss')} ${esc(t('mappe.offlineDabei'))}</p>` : ''}</div>`;
  };
  function zurueckName(e) {
    if (!e) return '';
    if (e.s === 'mappe') return L(mappe(e.id).titel);
    if (e.s === 'post') return t('post.titel');
    if (['start', 'suche', 'todo', 'favs'].includes(e.s)) return t('tab.' + e.s);
    if (e.s === 'erfasst') return t('erfasst.titel');
    return t('zurueck');
  }

  B.dok = ({ id }) => {
    const dk = Z.d.doks[id];
    const seiten = Array.from({ length: dk.seiten }, (_, i) => seite(dk, i + 1)).join('');
    return `<div class="dok-kopf"><button class="nav-zurueck" data-act="zurueck">${sym('links')}<span>${esc(zurueckName(Z.stapel[Z.stapel.length - 2]))}</span></button>
        <span class="dok-titel"><b>${esc(L(dk.titel))}</b><span>PDF · ${esc(seitenText(dk.seiten))}</span></span></div>
      <div class="dok-flaeche">${seiten}</div>
      <div class="dok-leiste"><button data-act="teilenDok">${sym('teilen')}<span>${esc(t('dok.teilen'))}</span></button><button data-act="vorzeigen" data-arg="${id}">${sym('vorzeigen')}<span>${esc(t('dok.vorzeigen'))}</span></button><button data-act="zurueck">${sym('info')}<span>${esc(t('dok.angaben'))}</span></button></div>`;
  };

  B.vorzeigen = ({ id }) => {
    const dk = Z.d.doks[id];
    return `<div class="vz"><div class="vz-kopf"><button data-act="zurueck">${esc(t('fertig'))}</button><b>${esc(L(dk.titel))}</b><span>1 / ${dk.seiten}</span></div>
      <div class="vz-flaeche" id="vz-flaeche"><div class="vz-gross" id="vz-gross"><div class="vz-seite" id="vz-seite">${seite(dk, 1)}</div></div></div>
      <div class="vz-fuss"><span class="vz-hinweis">${sym('blitz')} ${esc(t('dok.vorzeigenHinweis'))}</span><span class="vz-zoom"><button data-act="zoom" data-arg="-1" aria-label="−">${sym('minus')}</button><button data-act="zoom" data-arg="1" aria-label="+">${sym('plus')}</button></span><small>${esc(t('dok.zoomHinweis'))}</small></div></div>`;
  };

  B.post = ({ id }) => {
    const p = Z.d.post.find((x) => x.id === id);
    if (!p) return B.start();
    return `${kopfZurueck(zurueckName(Z.stapel[Z.stapel.length - 2]))}<div class="seite-inhalt">${plakette()}
      <div class="mappe-kopf"><span class="mappe-typ">${esc(t('post.titel'))} · ${esc(wann(p.wann))}</span><h1>${esc(L(p.titel))}</h1></div>
      <button class="vorschau" data-act="postSeite" data-arg="${p.id}">${seite({ ...p, titel: p.titel, datum: '' })}</button>
      ${erkannt(p)}
      <button class="knopf haupt gross" data-act="zuordnen" data-arg="${p.id}" ${Z.offline ? 'disabled' : ''}>${esc(t('post.zuordnen'))}</button>
      ${Z.offline ? `<p class="fuss">${esc(t('offline.nurMitNetz'))}</p>` : ''}</div>`;
  };
  const erkannt = (p) => `<div class="abschnitt klein"><h3>${esc(t('erfasst.erkannt'))}</h3></div>
      <div class="gruppe felder"><div class="feld"><span>${esc(t('erfasst.absender'))}</span><b>${esc(p.absender)}</b></div><div class="feld"><span>${esc(t('erfasst.betreff'))}</span><b>${esc(L(p.betreff))}</b></div>${p.frist ? `<div class="feld"><span>${esc(t('erfasst.frist'))}</span><b>${esc(L(p.frist))}</b></div>` : ''}</div>
      <p class="fuss">${esc(t('erfasst.hinweis'))}</p>`;

  // Kamera wie in der iPhone-App ab der eigenen Kamera (dms-clients#89): findet die Seite, sagt, was fehlt (näher,
  // mehr Licht, ruhig halten), löst selbst aus, nimmt von mehreren Bildern das schärfste und prüft jede Seite sofort.
  B.kamera = () => {
    const k = Z.kam;
    const zustand = {
      suchen: t('kamera.suchen'), naeher: t('kamera.naeher'), halten: t('kamera.halten'), weiter: t('kamera.serie'), leer: t('kamera.weiter'), manuell: t('kamera.ausloesen'),
    }[k.phase];
    const nr = Math.min(k.seiten + 1, 2);
    const papier = ['weiter', 'leer'].includes(k.phase) ? '' : `<div class="kam-papier ${k.phase === 'halten' ? 'erkannt' : ''} ${k.phase === 'naeher' ? 'fern' : ''} ${k.dunkel ? 'dunkel' : ''} seite${nr}">${seite({ ...Z.d.scan, datum: '15.12.2026' }, nr)}</div>`;
    let tafel = '';
    if (k.phase === 'licht') {
      tafel = `<div class="kam-tafel"><b>${esc(t('kamera.licht'))}</b><div><button class="knopf hell" data-act="lichtAn">${sym('blitz')} ${esc(t('kamera.lichtAn'))}</button><button class="knopf hell-neben" data-act="selbst">${esc(t('kamera.selbst'))}</button></div></div>`;
    } else if (k.phase === 'pruefung') {
      tafel = `<div class="kam-tafel"><b>${esc(t('kamera.unscharf', { n: k.seiten + 1 }))}</b><span>${esc(t('kamera.unscharfText'))}</span><div><button class="knopf hell" data-act="nochMal">${esc(t('kamera.nochMal'))}</button><button class="knopf hell-neben" data-act="trotzdem">${esc(t('kamera.trotzdem'))}</button></div></div>`;
    } else if (k.phase === 'falz') {
      tafel = `<div class="kam-tafel">${tag()}<b>${esc(t('falz.titel'))}</b><span>${esc(t('falz.text'))}</span></div>`;
    }
    const bereitet = k.info.some((x) => !x.fertig);
    return `<div class="kam ${k.blitz ? 'blitz' : ''}">
      <div class="kam-kopf"><button data-act="kameraAbbrechen">${esc(t('abbrechen'))}</button><span class="kam-modus-chip">${esc(t('kamera.automatisch'))}</span><button data-act="lichtSchalten" class="${k.licht ? 'an' : ''}" aria-label="${esc(t('kamera.lichtAn'))}">${sym('blitz')}</button></div>
      <div class="kam-bild">${papier}${tafel}
        ${zustand && !tafel ? `<span class="kam-zustand">${esc(zustand)}</span>` : ''}
        ${Z.offline ? `<span class="kam-offline">${sym('offline')} ${esc(t('kamera.ohneNetz'))}</span>` : ''}</div>
      <div class="kam-modi"><span class="an">${esc(t('kamera.dokument'))}</span><span>${esc(t('kamera.foto'))}</span><span>${esc(t('kamera.code'))}</span></div>
      <div class="kam-unten"><span class="kam-stapel">${k.seiten ? `<span class="kam-thumb">${bereitet ? '<i class="dreht"></i>' : ''}</span><small>${esc(k.seiten === 1 ? t('seite') + ' 1' : t('seiten', { n: k.seiten }))}${bereitet ? ' · ' + esc(t('kamera.bereitet')) : ''}</small>` : ''}</span>
        <button class="ausloeser ${k.phase === 'manuell' ? 'bereit' : ''}" data-act="ausloesen" aria-label="${esc(t('kamera.ausloesen'))}"></button>
        <span class="kam-fertig">${k.seiten && !['pruefung'].includes(k.phase) ? `<button class="knopf haupt" data-act="kameraFertig">${esc(t('fertig'))}</button>` : ''}</span></div></div>`;
  };

  // Seiten ansehen vor dem Senden: drehen, löschen, ohne Zuschnitt, ursprüngliches Licht
  B.seiten = () => {
    const k = Z.kam;
    return `<div class="blatt-kopf seiten-kopf"><button class="link" data-act="zurKamera">${sym('links')}${esc(t('seiten.weiter'))}</button><b>${esc(seitenText(k.seiten))}</b><span></span></div>
      <div class="seite-inhalt"><p class="tipp">${esc(t('seiten.tipp'))}</p><div class="seiten-raster">
      ${k.info.map((x, i) => `<button class="seiten-kachel" data-act="seiteWahl" data-arg="${i}"><span class="seiten-bild" style="transform:rotate(${x.drehung}deg)">${seite(Z.d.scan, i + 1)}</span>
        <span class="seiten-nr">${i + 1}${x.unscharf ? ` · <em>${esc(t('seiten.unscharf'))}</em>` : ''}${x.ohneZuschnitt ? ` · ${esc(t('seiten.ohneZuschnitt'))}` : ''}${x.original ? ` · ${esc(t('seiten.original'))}` : ''}</span></button>`).join('')}</div></div>
      <div class="blatt-fuss"><button class="knopf haupt gross" data-act="seitenSenden">${esc(t('seiten.senden'))}</button></div>`;
  };
  B.verarbeiten = () => `<div class="verarbeiten"><div class="verarbeiten-seiten">${Array.from({ length: Z.kam.seiten }, (_, i) => `<div class="v-seite" style="--i:${i}">${seite(Z.d.scan, i + 1)}</div>`).join('')}</div>
      <b>${esc(t('kamera.verarbeiten'))}</b><span>${esc(Z.kam.seiten === 1 ? t('kamera.einPdf1') : t('kamera.einPdf', { n: Z.kam.seiten }))}</span></div>`;

  B.erfasst = () => {
    const p = Z.offline ? Z.d.wartet.find((x) => x.id === 'scan') : Z.d.post.find((x) => x.id === 'scan');
    if (!p) return B.start();
    const kopf = Z.offline
      ? `<div class="haken-gross ruhig-sym">${sym('uhr')}</div><h1 class="mitte">${esc(t('erfasst.wartet'))}</h1><p class="mitte grau">${esc(seitenText(p.seiten))}</p><p class="fuss mitte-block">${esc(t('erfasst.wartetText'))}</p>`
      : `<div class="haken-gross">${sym('haken')}</div><h1 class="mitte">${esc(t('erfasst.titel'))}</h1><p class="mitte grau">${esc(t('erfasst.unter', { seiten: seitenText(p.seiten) }))}</p>`;
    // Vorschlag: gleich sagen, was es ist (Mappentyp), und erst bei einer Frist nach Mitteilungen fragen
    const typen = [['leistung', { de: 'Bescheid vom Amt', en: 'Notice from an authority' }], ['rechnung', { de: 'Rechnung', en: 'Invoice' }], ['vertrag', { de: 'Vertrag', en: 'Contract' }]];
    const wasIst = vorschlag() && !Z.offline ? `<div class="vorschlag-kasten">${tag()}<b>${esc(t('typ.frage'))}</b>
      <div class="typ-chips">${typen.map(([k, n]) => `<button class="chip ${Z.typ === k ? 'an' : ''}" data-act="typWahl" data-arg="${k}">${esc(L(n))}</button>`).join('')}<button class="chip ${Z.typ === 'anders' ? 'an' : ''}" data-act="typWahl" data-arg="anders">${esc(t('typ.anders'))}</button></div>
      <span>${esc(Z.typ ? (Z.typ === 'anders' ? t('typ.andersText') : t('typ.gewaehlt')) : t('typ.text'))}</span></div>` : '';
    const erinnern = vorschlag() && !Z.offline && p.frist && !Z.erinnernGefragt ? `<div class="vorschlag-kasten">${tag()}<b>${esc(t('erinnern.titel', { frist: L(p.frist) }))}</b><span>${esc(t('erinnern.text'))}</span>
      <div class="zwei"><button class="knopf neben" data-act="erinnernNein">${esc(t('erinnern.nein'))}</button><button class="knopf haupt" data-act="erinnernJa">${esc(t('erinnern.ja'))}</button></div></div>` : '';
    return `<div class="seite-inhalt erfasst">${kopf}
      <div class="erfasst-seiten">${Array.from({ length: p.seiten }, () => `<span class="mini-gross"><i></i><i></i><i></i><i></i></span>`).join('')}</div>
      ${wasIst}${erinnern}${Z.offline ? '' : erkannt(p)}
      <div class="unten-knoepfe"><button class="knopf haupt gross" data-act="tab" data-arg="start">${esc(t('fertig'))}</button>
      ${Z.offline ? '' : `<button class="knopf neben gross" data-act="zuordnen" data-arg="scan">${esc(t('erfasst.zuordnen'))}</button>`}
      <button class="link mitte" data-act="kamera">${esc(t('erfasst.nochEine'))}</button></div></div>`;
  };

  // Der Reihe nach zuordnen (Vorschlag): ein Brief nach dem anderen, Ablagos Vorschlag mit einem Tipp
  B.reihe = ({ i }) => {
    const ids = Z.reihe || [];
    const p = Z.d.post.find((x) => x.id === ids[i]);
    if (!p) {
      return `<div class="seite-inhalt erfasst"><div class="haken-gross">${sym('haken')}</div><h1 class="mitte">${esc(t('reihe.fertig'))}</h1><p class="mitte grau">${esc(t('reihe.fertigText'))}</p>
        <div class="unten-knoepfe"><button class="knopf haupt gross" data-act="tab" data-arg="start">${esc(t('fertig'))}</button></div></div>`;
    }
    return `${kopfZurueck(t('tab.start'), `<span class="reihe-zahl">${esc(t('reihe.von', { i: i + 1, n: ids.length }))}</span>`)}
      <div class="seite-inhalt">${tag()}<div class="mappe-kopf"><span class="mappe-typ">${esc(p.absender)}</span><h1>${esc(L(p.titel))}</h1></div>
      <div class="reihe-vorschau">${seite({ ...p, datum: '' })}</div>
      <div class="abschnitt klein"><h3>${esc(t('zuordnen.vorschlag'))}</h3></div>
      <button class="knopf haupt gross" data-act="reiheOk" data-arg="${p.id}">${esc(t('zuordnen.knopf', { mappe: L(mappe(p.vorschlag).titel) }))}</button>
      <p class="fuss">${esc(t('zuordnen.passt', { grund: p.grund }))}</p>
      <div class="zwei"><button class="knopf neben" data-act="zuordnen" data-arg="${p.id}">${esc(t('reihe.andere'))}</button><button class="knopf neben" data-act="reiheWeiter">${esc(t('reihe.spaeter'))}</button></div></div>`;
  };

  // Erster Start: mit dem eigenen Ablago verbinden (wie die iPhone-App 0.1.0)
  B.willkommen = () => `<div class="seite-inhalt willkommen"><div class="willkommen-logo">${appSymbol}</div><h1 class="mitte">${esc(t('willkommen.titel'))}</h1><p class="mitte grau">${esc(t('willkommen.text'))}</p>
    <div class="gruppe"><label class="eingabe"><span>${esc(t('willkommen.adresse'))}</span><input id="adresse" type="url" inputmode="url" autocomplete="off" placeholder="ablago.example"></label></div>
    <p class="fuss">${esc(t('willkommen.hinweis'))}</p>
    <button class="knopf haupt gross" data-act="verbinden">${esc(t('willkommen.verbinden'))}</button>
    <button class="knopf neben gross mit-abstand" data-act="qrScannen">${sym('code')} ${esc(t('willkommen.qr'))}</button>
    <button class="link mitte" data-act="demoStarten">${esc(t('willkommen.demo'))}</button></div>`;
  B.koppeln = () => `${kopfZurueck(t('zurueck'))}<div class="seite-inhalt willkommen"><h1 class="mitte">${esc(t('koppeln.titel'))}</h1>
    <div class="code-gross">482 917</div>
    <ol class="schritte"><li>${esc(t('koppeln.s1'))}</li><li>${esc(t('koppeln.s2'))}</li><li>${esc(t('koppeln.s3'))}</li></ol>
    <p class="warten"><i class="dreht"></i>${esc(t('koppeln.warten'))}</p>
    <button class="knopf neben gross" data-act="erlaubt">${esc(t('koppeln.entwurf'))}</button></div>`;

  // Andere App (Mail, Bank, Krankenkasse) mit PDF-Anhang und Teilen-Blatt des Systems
  B.fremd = ({ q, phase }) => {
    const qu = Z.d.quellen[q];
    const app = t(qu.app);
    let ueber = '';
    if (phase === 'teilen') {
      ueber = `<div class="dimmer"></div><div class="system-blatt"><span class="griff"></span>
        <div class="teilen-datei">${miniSeite()}<span><b>${esc(qu.datei)}</b><small>PDF · ${esc(qu.groesse)}</small></span></div>
        <div class="teilen-apps"><button data-act="anAblago" data-arg="${q}" class="teilen-app">${appSymbol}<span>Ablago</span></button>
          <span class="teilen-app grau"><i></i><span>${esc(t('teilen.nachrichten'))}</span></span><span class="teilen-app grau"><i></i><span>${esc(t('teilen.mail'))}</span></span><span class="teilen-app grau"><i></i><span>${esc(t('teilen.dateienApp'))}</span></span></div>
        <div class="gruppe"><span class="zeile">${esc(t('teilen.kopieren'))}</span><span class="zeile">${esc(t('teilen.dateien'))}</span><span class="zeile">${esc(t('teilen.drucken'))}</span></div>
        <button class="link mitte" data-act="fremdPhase" data-arg="">${esc(t('abbrechen'))}</button></div>`;
    } else if (phase === 'anablago') {
      const p = qu.post;
      ueber = `<div class="dimmer"></div><div class="system-blatt hoch"><div class="blatt-kopf"><button class="link" data-act="fremdPhase" data-arg="">${esc(t('abbrechen'))}</button><b>${esc(t('anablago.titel'))}</b><span></span></div>
        <div class="gruppe"><div class="zeile">${miniSeite()}<span class="zeile-text"><span class="zeile-titel">${esc(qu.datei)}</span><span class="zeile-unter">${esc(t('anablago.dokument', { quelle: app }))}</span></span></div></div>
        <p class="fuss">${esc(t('anablago.unveraendert'))}</p>
        ${Z.offline ? `<p class="fuss">${sym('uhr')} ${esc(t('anablago.ohneNetz'))}</p>` : ''}
        ${vorschlag() ? `<div class="vorschlag-kasten">${tag()}<b>${esc(t('anablago.typ'))}</b><span>${esc(t('anablago.typText', { mappe: L(mappe(p.vorschlag).titel) }))}</span></div>` : ''}
        <button class="knopf haupt gross" data-act="ablegen" data-arg="${q}">${esc(t('anablago.ablegen'))}</button></div>`;
    } else if (phase === 'abgelegt') {
      ueber = `<div class="dimmer"></div><div class="karte-mitte"><div class="haken-gross klein ${Z.offline ? 'ruhig-sym' : ''}">${sym(Z.offline ? 'uhr' : 'haken')}</div><b>${esc(Z.offline ? t('erfasst.wartet') : t('erfasst.titel'))}</b><span>${esc(Z.offline ? t('start.wartetText') : L(qu.post.betreff))}</span>
        <div class="zwei"><button class="knopf neben" data-act="abgelegtOeffnen" data-arg="${q}">${esc(t('abgelegt.oeffnen'))}</button><button class="knopf haupt" data-act="fremdPhase" data-arg="">${esc(t('fertig'))}</button></div></div>`;
    }
    return `<div class="fremd fremd-${q}"><div class="nav"><span class="nav-zurueck">${sym('links')}<span>${esc(t(qu.zurueck))}</span></span><span class="fremd-app">${esc(app)}</span></div>
      <div class="seite-inhalt"><h2 class="fremd-betreff">${esc(L(qu.betreff))}</h2><p class="grau">${esc(qu.absender)} · ${esc(t('heute'))} 07:41</p>
      <p>${esc(L(qu.text))}</p>
      <button class="anhang" data-act="fremdPhase" data-arg="teilen">${miniSeite()}<span><b>${esc(qu.datei)}</b><small>${esc(qu.groesse)}</small></span>${sym('teilen')}</button>
      ${phase ? '' : `<p class="tipp-pfeil">${esc(t('fremd.teilenTipp'))} ↑</p>`}</div>${ueber}</div>`;
  };

  // Sperrbildschirm mit Mitteilung (Ablauf 3)
  B.sperr = () => `<div class="sperr"><span class="sperr-schloss">${sym('schloss')}</span><span class="sperr-datum">${esc(t('sperr.datum'))}</span><span class="sperr-uhr">${esc(Z.uhr)}</span>
    <button class="mitteilung" data-act="mitteilung"><span class="mitteilung-sym">${appSymbol}</span><span class="mitteilung-text"><span class="mitteilung-kopf"><b>Ablago</b><small>${esc(t('sperr.jetzt'))}</small></span>
      ${Z.mitTiteln ? `<span>${esc(t('sperr.mitTitel'))}</span>` : `<span>${esc(t('sperr.nurHinweis'))}</span><small>${esc(t('sperr.entsperren'))}</small>`}</span></button>
    <p class="sperr-tipp">${esc(t('sperr.tippen'))}</p>
    <p class="sperr-einstellung">${esc(t('sperr.einstellung', { wahl: Z.mitTiteln ? t('sperr.mitTiteln') : t('sperr.nurHinweise') }))}</p>
    ${Z.entsperren ? `<div class="faceid-ueber">${sym('gesicht', 'faceid')}</div>` : ''}</div>`;

  // Blätter über dem Bildschirm
  const BL = {};
  BL.zuordnen = ({ post, wahl, neu }) => {
    const p = Z.d.post.find((x) => x.id === post);
    const absenderId = Object.keys(Z.d.mappen).find((k) => Z.d.mappen[k].org && Z.d.mappen[k].titel === p.absender);
    const weitere = Object.keys(Z.d.mappen).filter((k) => !Z.d.mappen[k].org && k !== p.vorschlag).slice(0, 4);
    const w = wahl || p.vorschlag;
    const opt = (id, unter, symbol) => `<button class="zeile wahl" data-act="zuordnenWahl" data-arg="${id}"><span class="zeile-sym">${symbol}</span><span class="zeile-text"><span class="zeile-titel">${esc(id === '_neu' ? neu : L(mappe(id).titel))}</span>${unter ? `<span class="zeile-unter">${esc(unter)}</span>` : ''}</span>${w === id ? sym('haken', 'haken') : ''}</button>`;
    const zielName = w === '_neu' ? neu : L(mappe(w).titel);
    return `<div class="blatt-kopf"><button class="link" data-act="blattZu">${esc(t('abbrechen'))}</button><b>${esc(t('zuordnen.titel'))}</b><span></span></div>
      <div class="blatt-inhalt"><div class="gruppe"><div class="zeile">${miniSeite()}<span class="zeile-text"><span class="zeile-titel">${esc(L(p.titel))}</span><span class="zeile-unter">${esc(seitenText(p.seiten))}${p.frist ? ' · ' + esc(L(p.frist)) : ''}</span></span></div></div>
      <h2 class="frage">${esc(t('zuordnen.frage'))}</h2>
      <div class="abschnitt klein"><h3>${esc(t('zuordnen.vorschlag'))}</h3></div>
      <div class="gruppe">${opt(p.vorschlag, t('zuordnen.passt', { grund: p.grund }), sym('mappe'))}${absenderId ? opt(absenderId, t('zuordnen.absender'), sym('org')) : ''}${neu ? opt('_neu', '', sym('plus')) : ''}</div>
      <div class="abschnitt klein"><h3>${esc(t('zuordnen.alle'))}</h3></div>
      <div class="gruppe">${weitere.map((id) => opt(id, L(mappe(id).typ), sym('mappe'))).join('')}</div>
      <button class="link" data-act="neueMappe">${esc(t('zuordnen.neu'))}</button>
      <button class="link grau-link" data-act="nurErledigt" data-arg="${p.id}">${esc(t('zuordnen.nurErledigt'))}</button></div>
      <div class="blatt-fuss"><button class="knopf haupt gross" data-act="zuordnenOk" data-arg="${p.id}">${esc(t('zuordnen.knopf', { mappe: zielName }))}</button></div>`;
  };
  BL.weitergeben = ({ aufgabe, an }) => {
    const a = Z.d.aufgaben.find((x) => x.id === aufgabe);
    return `<div class="blatt-kopf"><button class="link" data-act="blattZu">${esc(t('abbrechen'))}</button><b>${esc(t('weiter.titel'))}</b><span></span></div>
      <div class="blatt-inhalt"><div class="aufgabe-kasten klein"><b>${esc(L(a.titel))}</b><span>${fristText(a)} · ${esc(L(mappe(a.mappe).titel))}</span></div>
      <div class="abschnitt klein"><h3>${esc(t('weiter.anWen'))}</h3></div>
      <div class="gruppe"><button class="zeile wahl" data-act="weiterAn" data-arg="tom"><span class="zeile-sym rund">T</span><span class="zeile-text"><span class="zeile-titel">${esc(t('weiter.tom'))}</span><span class="zeile-unter">${esc(t('weiter.tomRolle'))}</span></span>${an === 'tom' ? sym('haken', 'haken') : ''}</button>
        <div class="zeile blass"><span class="zeile-sym rund">J</span><span class="zeile-text"><span class="zeile-titel">${esc(t('weiter.jonas'))}</span><span class="zeile-unter">${esc(t('weiter.jonasNicht'))}</span></span></div></div>
      <div class="gruppe"><label class="eingabe"><span>${esc(t('weiter.satz'))}</span><textarea id="weiter-satz" rows="2">${esc(t('weiter.satzVorschlag'))}</textarea></label></div>
      <p class="fuss">${esc(t('weiter.hinweis'))}</p></div>
      <div class="blatt-fuss"><button class="knopf haupt gross" data-act="weiterOk" data-arg="${a.id}">${esc(t('weiter.knopf'))}</button></div>`;
  };
  BL.spaeter = ({ aufgabe }) => `<div class="blatt-kopf"><button class="link" data-act="blattZu">${esc(t('abbrechen'))}</button><b>${esc(t('mappe.spaeter'))}</b><span></span></div>
    <div class="blatt-inhalt"><h2 class="frage">${esc(t('spaeter.titel'))}</h2><div class="gruppe">
    ${['morgen', 'wochenende', 'woche'].map((w) => zeile({ act: 'spaeterOk', arg: `${aufgabe}:${w}`, symbol: sym('uhr'), titel: esc(t('spaeter.' + w)), rechts: '' })).join('')}</div></div>`;
  BL.notiz = ({ aufgabe }) => `<div class="blatt-kopf"><button class="link" data-act="blattZu">${esc(t('abbrechen'))}</button><b>${esc(t('mappe.notiz').replace('+ ', ''))}</b><button class="link fett" data-act="notizOk" data-arg="${aufgabe}">${esc(t('fertig'))}</button></div>
    <div class="blatt-inhalt"><div class="gruppe"><label class="eingabe"><textarea id="notiz" rows="3" placeholder="${esc(t('mappe.notizPlatzhalter'))}">${esc(Z.notizen[aufgabe] || '')}</textarea></label></div></div>`;
  BL.seite = ({ i }) => {
    const x = Z.kam.info[i];
    const knopf = (was, text, an) => zeile({ act: 'seiteAktion', arg: `${i}:${was}`, titel: esc(text), rechts: an ? sym('haken', 'haken') : '' });
    return `<div class="blatt-kopf"><span></span><b>${esc(t('seite'))} ${i + 1}</b><button class="link fett" data-act="blattZu">${esc(t('fertig'))}</button></div>
      <div class="blatt-inhalt"><div class="seite-gross" style="transform:rotate(${x.drehung}deg)">${seite(Z.d.scan, i + 1)}</div>
      <div class="gruppe">${knopf('drehen', t('seiten.drehen'))}${knopf('ohneZuschnitt', t('seiten.ohneZuschnittLang'), x.ohneZuschnitt)}${knopf('original', t('seiten.originalLang'), x.original)}${knopf('loeschen', t('seiten.loeschen'))}</div>
      <p class="fuss">${esc(t('seiten.aufbereitet'))}</p></div>`;
  };
  BL.erlauben = () => `<div class="ios-dialog"><b>${esc(t('erlauben.titel'))}</b><span>${esc(t('erlauben.text'))}</span>
    <div class="ios-dialog-knoepfe"><button data-act="erlauben" data-arg="0">${esc(t('erlauben.nein'))}</button><button data-act="erlauben" data-arg="1"><b>${esc(t('erlauben.ja'))}</b></button></div></div>`;
  BL.faceid = () => `<div class="faceid-blatt">${sym('gesicht', 'faceid')}<b>${esc(t('faceid.titel'))}</b><span>${esc(t('faceid.text'))}</span></div>`;

  // ---------- Zeichnen ----------
  const OHNE_LEISTE = ['kamera', 'seiten', 'verarbeiten', 'fremd', 'sperr', 'vorzeigen', 'dok', 'erfasst', 'willkommen', 'koppeln'];
  const DUNKEL = ['kamera', 'verarbeiten', 'sperr'];
  function zeichnen() {
    const e = oben();
    const html = (B[e.s] || B.start)(e);
    const leiste = !OHNE_LEISTE.includes(e.s);
    const anzahl = Z.d.aufgaben.filter((a) => a.bei === 'ich').length + Z.d.post.length;
    const tabs = ['start', 'suche', 'todo', 'favs'];
    const symTab = { start: 'start', suche: 'suche', todo: 'todo', favs: 'stern' };
    const app = document.getElementById('app');
    const scrollAlt = app.querySelector('.inhalt')?.scrollTop || 0;
    const gleicherOrt = Z._letzter === JSON.stringify(e);
    app.className = `app ${DUNKEL.includes(e.s) ? 'dunkel' : ''} ${e.s === 'vorzeigen' ? 'weiss' : ''}`;
    app.innerHTML = `
      <div class="statusleiste"><span>${esc(Z.uhr)}</span><button class="entwurf-chip" data-act="menue">${esc(t('rahmen.menue'))}</button><span class="status-rechts">${Z.offline ? sym('offline') : '<i class="balken"></i>'}<i class="akku"></i></span></div>
      <div class="inhalt ${leiste ? 'mit-leiste' : ''}">${html}</div>
      ${leiste ? `<nav class="leiste">${tabs.map((tb) => `<button class="${Z.tab === tb ? 'an' : ''}" data-act="tab" data-arg="${tb}">${sym(symTab[tb])}${tb === 'todo' && anzahl ? `<span class="badge">${anzahl}</span>` : ''}<span>${esc(t('tab.' + tb))}</span></button>`).join('')}</nav>` : ''}
      ${Z.blatt ? `<div class="dimmer" data-act="${['faceid', 'erlauben'].includes(Z.blatt.s) ? '' : 'blattZu'}"></div><div class="blatt blatt-${Z.blatt.s}">${BL[Z.blatt.s](Z.blatt)}</div>` : ''}
      ${Z.toast ? `<div class="toast"><span>${esc(Z.toast.text)}</span>${Z.toast.undo ? `<button data-act="undo">${esc(t('rueckgaengig'))}</button>` : ''}</div>` : ''}`;
    if (gleicherOrt) app.querySelector('.inhalt').scrollTop = scrollAlt;
    Z._letzter = JSON.stringify(e);
    if (e.s === 'suche') {
      const f = document.getElementById('suche');
      if (Z.fokusSuche) {
        f.focus();
        f.setSelectionRange(f.value.length, f.value.length);
        Z.fokusSuche = false;
      }
    }
    if (e.s === 'vorzeigen') zoomSetzen();
    wischenAnbinden();
    rahmenZeichnen();
  }

  // ---------- Navigation ----------
  function geh(e) {
    Z.stapel.push(e);
    zeichnen();
    document.querySelector('#app .inhalt').scrollTop = 0;
  }
  function zurueck() {
    if (Z.stapel.length > 1) Z.stapel.pop();
    else Z.stapel = [{ s: Z.tab }];
    zeichnen();
  }
  function tab(n) {
    Z.tab = n;
    Z.stapel = [{ s: n }];
    Z.blatt = null;
    if (n === 'suche') Z.fokusSuche = false;
    zeichnen();
    document.querySelector('#app .inhalt').scrollTop = 0;
  }
  let toastUhr;
  function toast(text, undo) {
    Z.toast = { text, undo };
    clearTimeout(toastUhr);
    toastUhr = setTimeout(() => {
      Z.toast = null;
      zeichnen();
    }, undo ? 5000 : 3000);
    zeichnen();
  }

  // Mappe öffnen, offline mit Face ID (einmal je Sitzung)
  function oeffneMappe(id) {
    if (Z.offline && offlineDa(id) && !Z.faceOk) {
      Z.blatt = { s: 'faceid' };
      zeichnen();
      setTimeout(() => {
        Z.faceOk = true;
        Z.blatt = null;
        geh({ s: 'mappe', id });
      }, 1100);
      return;
    }
    geh({ s: 'mappe', id });
  }

  // ---------- Kamera ----------
  // Seite 1: „Näher ran“, dann ruhig halten, löst selbst aus. Seite 2 liegt im Schatten: „Mehr Licht“; das erste
  // Bild ist unscharf, die App fragt sofort „Noch mal“. Danach liegt nichts mehr da: Lena tippt „Fertig“.
  let kamUhr = [];
  const kamStopp = () => {
    kamUhr.forEach(clearTimeout);
    kamUhr = [];
  };
  const spaeter = (ms, f) => kamUhr.push(setTimeout(f, ms));
  const nachher = (ms, f) => setTimeout(f, ms); // läuft auch nach dem Verlassen der Kamera weiter (Aufbereiten)
  function kamStart() {
    kamStopp();
    Z.kam = { seiten: 0, info: [], phase: 'suchen', licht: false, dunkel: false, nochmal: false, falzGezeigt: false };
    Z.typ = null;
    Z.stapel.push({ s: 'kamera' });
    kamNaechste();
  }
  function kamNaechste() {
    const k = Z.kam;
    if (k.seiten >= 2) {
      k.phase = 'leer';
      zeichnen();
      return;
    }
    k.phase = 'suchen';
    k.dunkel = k.seiten === 1 && !k.licht;
    zeichnen();
    if (k.dunkel) {
      spaeter(900, () => {
        k.phase = 'licht';
        zeichnen();
      });
      return;
    }
    const halten = () => {
      k.phase = 'halten';
      zeichnen();
      spaeter(1100, () => kamAufnehmen());
    };
    if (k.seiten === 0) {
      spaeter(600, () => {
        k.phase = 'naeher';
        zeichnen();
        spaeter(1100, () => {
          if (vorschlag() && !k.falzGezeigt) {
            k.falzGezeigt = true;
            k.phase = 'falz';
            zeichnen();
            spaeter(2400, halten);
          } else halten();
        });
      });
    } else spaeter(700, halten);
  }
  function kamAufnehmen() {
    kamStopp();
    const k = Z.kam;
    const unscharf = k.seiten === 1 && !k.nochmal; // Seite 2: das erste Bild verwackelt
    k.blitz = true;
    zeichnen();
    spaeter(180, () => {
      k.blitz = false;
      if (unscharf) {
        k.phase = 'pruefung';
        zeichnen();
        return;
      }
      kamSeiteNehmen(false);
    });
  }
  function kamSeiteNehmen(unscharf) {
    const k = Z.kam;
    const x = { drehung: 0, unscharf, ohneZuschnitt: false, original: false, fertig: false };
    k.info.push(x);
    k.seiten = k.info.length;
    k.licht = false;
    k.phase = 'weiter';
    zeichnen();
    nachher(1800, () => {
      x.fertig = true; // Licht ausgeglichen, im Hintergrund
      if (['kamera', 'seiten'].includes(oben().s)) zeichnen();
    });
    spaeter(1600, kamNaechste);
  }
  function kamFertig() {
    kamStopp();
    Z.stapel[Z.stapel.length - 1] = { s: 'seiten' };
    zeichnen();
  }
  function kamSenden() {
    Z.stapel[Z.stapel.length - 1] = { s: 'verarbeiten' };
    zeichnen();
    spaeter(1200, () => {
      const scan = JSON.parse(JSON.stringify(Z.d.scan));
      scan.seiten = Z.kam.seiten;
      scan.wann = 'heute';
      Z.d.post = Z.d.post.filter((p) => p.id !== 'scan');
      Z.d.wartet = Z.d.wartet.filter((p) => p.id !== 'scan');
      (Z.offline ? Z.d.wartet : Z.d.post).unshift(scan);
      Z.stapel[Z.stapel.length - 1] = { s: 'erfasst' };
      zeichnen();
    });
  }
  // Wartende Post geht raus, sobald Ablago wieder erreichbar ist
  function wartendeSenden() {
    if (!Z.d.wartet.length) return;
    const n = Z.d.wartet.length;
    setTimeout(() => {
      if (Z.offline) return;
      Z.d.post = [...Z.d.wartet, ...Z.d.post.filter((p) => !Z.d.wartet.some((w) => w.id === p.id))];
      Z.d.wartet = [];
      toast(t(n === 1 ? 'start.gesendet1' : 'start.gesendet', { n }));
    }, 1200);
  }

  // Post einer Mappe zuordnen: Dokument wandert in die Mappe, eine erkannte Frist wird zur Aufgabe.
  function zuordnen(postId, ziel, neuName) {
    const p = Z.d.post.find((x) => x.id === postId);
    let mid = ziel;
    if (ziel === '_neu') {
      mid = 'neu' + Date.now();
      Z.d.mappen[mid] = { typ: { de: 'Mappe', en: 'Folder' }, titel: neuName, stern: false, felder: [[{ de: 'Absender', en: 'Sender' }, p.absender]], doks: [] };
    }
    const did = 'd-' + postId;
    Z.d.doks[did] = { titel: p.betreff, seiten: p.seiten, form: 'brief', absender: p.absender, datum: '17.12.2026', betreff: p.betreff, zeilen: p.zeilen };
    mappe(mid).doks.unshift(did);
    Z.d.post = Z.d.post.filter((x) => x.id !== postId);
    if (p.fristAufgabe && !Z.d.aufgaben.some((a) => a.id === 'f-' + postId)) {
      Z.d.aufgaben.push({ id: 'f-' + postId, art: 'frist', mappe: mid, bei: 'ich', ...p.fristAufgabe });
    }
    return mid;
  }

  // ---------- Aktionen ----------
  const AKTIONEN = {
    tab: (a) => tab(a),
    zurueck,
    menue: () => document.body.classList.toggle('menue-offen'),
    toast: (k) => toast(t(k)),
    mappe: (id) => oeffneMappe(id),
    aufgabeOeffnen: (id) => oeffneMappe(Z.d.aufgaben.find((a) => a.id === id).mappe),
    dok: (id) => geh({ s: 'dok', id }),
    vorzeigen: (id) => {
      Z.zoom = 1;
      geh({ s: 'vorzeigen', id });
    },
    teilenDok: () => toast(Z.offline ? t('dok.teilenOffline') : L({ de: 'Hier öffnet sich das Teilen-Blatt des iPhones.', en: 'The iPhone’s share sheet opens here.' })),
    post: (id) => {
      if (Z.offline) return toast(t('offline.nurMitNetz'));
      geh({ s: 'post', id });
    },
    postSeite: (id) => {
      const p = Z.d.post.find((x) => x.id === id);
      Z.d.doks['vorschau-' + id] = { titel: p.titel, seiten: p.seiten, form: 'brief', absender: p.absender, datum: '', betreff: p.betreff, zeilen: p.zeilen };
      geh({ s: 'dok', id: 'vorschau-' + id });
    },
    stern: (id) => {
      const m = mappe(id);
      m.stern = !m.stern;
      toast(m.stern ? t('mappe.sternGesetzt') : t('mappe.sternWeg'));
    },
    favsOffline: () => {
      Z.favsOffline = !Z.favsOffline;
      zeichnen();
    },
    suchwort: (w) => {
      Z.q = w;
      zeichnen();
    },
    sucheLeeren: () => {
      Z.q = '';
      Z.fokusSuche = true;
      zeichnen();
    },
    diktieren: () => {
      toast(L({ de: 'Ablago hört zu …', en: 'Ablago is listening …' }));
      setTimeout(() => {
        Z.q = L({ de: 'Waschmaschine', en: 'washing machine' });
        zeichnen();
      }, 1200);
    },
    code: () => toast(L({ de: 'Code scannen: Ablago öffnet die Kamera im Modus „Code“.', en: 'Scan code: Ablago opens the camera in “Code” mode.' })),

    // Kamera
    kamera: () => kamStart(),
    kameraAbbrechen: () => {
      kamStopp();
      Z.stapel = [{ s: Z.tab }];
      zeichnen();
    },
    ausloesen: () => {
      if (['pruefung', 'falz', 'leer', 'weiter'].includes(Z.kam.phase)) return;
      kamAufnehmen();
    },
    nochMal: () => {
      Z.kam.nochmal = true;
      Z.kam.phase = 'halten';
      zeichnen();
      spaeter(1100, () => kamAufnehmen());
    },
    trotzdem: () => kamSeiteNehmen(true),
    zurKamera: () => {
      Z.stapel[Z.stapel.length - 1] = { s: 'kamera' };
      Z.kam.phase = 'leer';
      zeichnen();
    },
    seiteWahl: (i) => {
      Z.blatt = { s: 'seite', i: Number(i) };
      zeichnen();
    },
    seiteAktion: (arg) => {
      const [i, was] = arg.split(':');
      const k = Z.kam;
      const x = k.info[Number(i)];
      if (was === 'drehen') x.drehung = (x.drehung + 90) % 360;
      if (was === 'ohneZuschnitt') x.ohneZuschnitt = !x.ohneZuschnitt;
      if (was === 'original') x.original = !x.original;
      if (was === 'loeschen') {
        k.info.splice(Number(i), 1);
        k.seiten = k.info.length;
        Z.blatt = null;
        if (!k.seiten) return AKTIONEN.zurKamera();
      }
      zeichnen();
    },
    seitenSenden: () => kamSenden(),
    typWahl: (k) => {
      Z.typ = k;
      zeichnen();
    },
    erinnernJa: () => {
      Z.blatt = { s: 'erlauben' };
      zeichnen();
    },
    erinnernNein: () => {
      Z.erinnernGefragt = true;
      zeichnen();
    },
    erlauben: (ja) => {
      Z.erinnernGefragt = true;
      Z.blatt = null;
      toast(ja === '1' ? t('erinnern.ok') : t('erinnern.ohne'));
    },
    reihe: () => {
      Z.reihe = Z.d.post.map((p) => p.id);
      geh({ s: 'reihe', i: 0 });
    },
    reiheOk: (id) => {
      const p = Z.d.post.find((x) => x.id === id);
      const name = L(mappe(p.vorschlag).titel);
      zuordnen(id, p.vorschlag);
      AKTIONEN.reiheWeiter();
      toast(t('zuordnen.toast', { mappe: name }));
    },
    reiheWeiter: () => {
      const e = oben();
      Z.stapel[Z.stapel.length - 1] = { s: 'reihe', i: e.i + 1 };
      zeichnen();
    },
    verbinden: () => {
      const a = document.getElementById('adresse');
      if (a && !a.value.trim()) a.value = 'ablago.example';
      geh({ s: 'koppeln' });
    },
    qrScannen: () => {
      toast(t('willkommen.qrToast'));
      setTimeout(() => geh({ s: 'koppeln' }), 1400);
    },
    demoStarten: () => {
      Z.tab = 'start';
      Z.stapel = [{ s: 'start' }];
      toast(t('willkommen.demoToast'));
    },
    erlaubt: () => {
      Z.tab = 'start';
      Z.stapel = [{ s: 'start' }];
      toast(t('koppeln.ok'));
    },
    lichtSchalten: () => {
      Z.kam.licht = !Z.kam.licht;
      if (Z.kam.licht && Z.kam.phase === 'licht') return AKTIONEN.lichtAn();
      zeichnen();
    },
    lichtAn: () => {
      Z.kam.licht = true;
      Z.kam.dunkel = false;
      Z.kam.phase = 'halten';
      zeichnen();
      spaeter(1100, () => kamAufnehmen());
    },
    selbst: () => {
      Z.kam.phase = 'manuell';
      zeichnen();
    },
    kameraFertig: () => kamFertig(),

    // Zuordnen
    zuordnen: (id) => {
      Z.blatt = { s: 'zuordnen', post: id, wahl: null };
      zeichnen();
    },
    zuordnenWahl: (id) => {
      Z.blatt.wahl = id;
      zeichnen();
    },
    neueMappe: () => {
      const p = Z.d.post.find((x) => x.id === Z.blatt.post);
      Z.blatt.neu = L(p.betreff);
      Z.blatt.wahl = '_neu';
      zeichnen();
    },
    zuordnenOk: (id) => {
      const p = Z.d.post.find((x) => x.id === id);
      const w = Z.blatt.wahl || p.vorschlag;
      const name = w === '_neu' ? Z.blatt.neu : L(mappe(w).titel);
      const mid = zuordnen(id, w, Z.blatt.neu);
      Z.blatt = null;
      const e = oben();
      if (e.s === 'post' || e.s === 'erfasst') Z.stapel[Z.stapel.length - 1] = { s: 'mappe', id: mid };
      if (e.s === 'reihe') Z.stapel[Z.stapel.length - 1] = { s: 'reihe', i: e.i + 1 };
      toast(t(w === '_neu' ? 'zuordnen.neuToast' : 'zuordnen.toast', { mappe: name }));
    },
    nurErledigt: (id) => {
      Z.d.post = Z.d.post.filter((x) => x.id !== id);
      Z.blatt = null;
      if (['post', 'erfasst'].includes(oben().s)) Z.stapel = [{ s: Z.tab }];
      toast(t('zuordnen.nurErledigtToast'));
    },
    blattZu: () => {
      Z.blatt = null;
      zeichnen();
    },

    // Aufgaben
    erledigt: (id) => {
      const i = Z.d.aufgaben.findIndex((a) => a.id === id);
      const [a] = Z.d.aufgaben.splice(i, 1);
      Z.erledigt.push({ a, i });
      toast(t('todo.erledigtToast', { t: L(a.titel) }), true);
    },
    undo: () => {
      const x = Z.erledigt.pop();
      if (x) Z.d.aufgaben.splice(x.i, 0, x.a);
      Z.toast = null;
      zeichnen();
    },
    weitergeben: (id) => {
      Z.blatt = { s: 'weitergeben', aufgabe: id, an: 'tom' };
      zeichnen();
    },
    weiterAn: () => zeichnen(),
    weiterOk: (id) => {
      const a = Z.d.aufgaben.find((x) => x.id === id);
      a.bei = 'tom';
      const satz = document.getElementById('weiter-satz')?.value.trim();
      if (satz) Z.notizen[id] = satz;
      Z.blatt = null;
      toast(t('weiter.toast'));
    },
    spaeter: (id) => {
      Z.blatt = { s: 'spaeter', aufgabe: id };
      zeichnen();
    },
    spaeterOk: (arg) => {
      const [, w] = arg.split(':');
      Z.blatt = null;
      toast(t('spaeter.toast', { wann: t('spaeter.' + w + 'Kurz') }));
    },
    notiz: (id) => {
      Z.blatt = { s: 'notiz', aufgabe: id };
      zeichnen();
      document.getElementById('notiz')?.focus();
    },
    notizOk: (id) => {
      const v = document.getElementById('notiz').value.trim();
      if (v) Z.notizen[id] = v;
      else delete Z.notizen[id];
      Z.blatt = null;
      toast(t('mappe.notizGespeichert'));
    },

    // Andere Apps
    fremdPhase: (phase) => {
      const e = oben();
      Z.stapel[Z.stapel.length - 1] = { ...e, phase };
      zeichnen();
    },
    anAblago: () => AKTIONEN.fremdPhase('anablago'),
    ablegen: (q) => {
      const p = JSON.parse(JSON.stringify(Z.d.quellen[q].post));
      p.wann = 'heute';
      Z.d.post = Z.d.post.filter((x) => x.id !== p.id);
      Z.d.wartet = Z.d.wartet.filter((x) => x.id !== p.id);
      (Z.offline ? Z.d.wartet : Z.d.post).unshift(p);
      AKTIONEN.fremdPhase('abgelegt');
    },
    abgelegtOeffnen: (q) => {
      const p = Z.d.quellen[q].post;
      Z.tab = 'start';
      Z.stapel = [{ s: 'start' }];
      if (!Z.offline) Z.stapel.push({ s: 'post', id: p.id });
      zeichnen();
    },

    // Sperrbildschirm
    mitteilung: () => {
      Z.entsperren = true;
      zeichnen();
      setTimeout(() => {
        Z.entsperren = false;
        Z.tab = 'todo';
        Z.stapel = [{ s: 'todo' }, { s: 'mappe', id: 'hausrat' }];
        zeichnen();
      }, 900);
    },

    // Vorzeigen
    zoom: (r) => {
      Z.zoom = Math.min(4, Math.max(1, Z.zoom * (Number(r) > 0 ? 1.5 : 1 / 1.5)));
      zoomSetzen();
    },
  };

  // ---------- Zoom beim Vorzeigen (zwei Finger, doppelt tippen, Knöpfe) ----------
  function zoomSetzen() {
    const s = document.getElementById('vz-seite');
    const g = document.getElementById('vz-gross');
    if (!s || !g) return;
    s.style.transform = `scale(${Z.zoom})`;
    g.style.width = `${s.offsetWidth * Z.zoom}px`;
    g.style.height = `${s.offsetHeight * Z.zoom}px`;
  }
  let pinch = null;
  document.addEventListener('touchstart', (ev) => {
    if (ev.touches.length === 2 && ev.target.closest('#vz-flaeche')) {
      const [a, b] = ev.touches;
      pinch = { d: Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), z: Z.zoom };
    }
  }, { passive: true });
  document.addEventListener('touchmove', (ev) => {
    if (pinch && ev.touches.length === 2) {
      const [a, b] = ev.touches;
      Z.zoom = Math.min(4, Math.max(1, (pinch.z * Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY)) / pinch.d));
      zoomSetzen();
      ev.preventDefault();
    }
  }, { passive: false });
  document.addEventListener('touchend', () => {
    pinch = null;
  });
  document.addEventListener('dblclick', (ev) => {
    if (ev.target.closest('#vz-flaeche')) {
      Z.zoom = Z.zoom > 1 ? 1 : 2.5;
      zoomSetzen();
    }
  });
  document.addEventListener('wheel', (ev) => {
    if (ev.ctrlKey && ev.target.closest('#vz-flaeche')) {
      Z.zoom = Math.min(4, Math.max(1, Z.zoom * (ev.deltaY < 0 ? 1.1 : 1 / 1.1)));
      zoomSetzen();
      ev.preventDefault();
    }
  }, { passive: false });

  // ---------- Wischen in „Zu erledigen“ ----------
  let gewischt = false;
  function wischenAnbinden() {
    document.querySelectorAll('.wisch').forEach((w) => {
      const vorne = w.querySelector('.wisch-vorne');
      let x0 = null;
      let dx = 0;
      let offen = false;
      w.addEventListener('pointerdown', (ev) => {
        if (ev.target.closest('.wisch-knoepfe')) return;
        x0 = ev.clientX;
        dx = 0;
        offen = w.classList.contains('offen');
        gewischt = false;
      });
      w.addEventListener('pointermove', (ev) => {
        if (x0 === null) return;
        dx = ev.clientX - x0;
        if (Math.abs(dx) > 6) {
          gewischt = true;
          vorne.style.transition = 'none';
          vorne.style.transform = `translateX(${Math.min(0, Math.max(-180, dx + (offen ? -170 : 0)))}px)`;
        }
      });
      const ende = () => {
        if (x0 === null) return;
        vorne.style.transition = '';
        vorne.style.transform = '';
        if (gewischt) {
          const auf = dx + (offen ? -170 : 0) < -60;
          document.querySelectorAll('.wisch.offen').forEach((o) => o.classList.remove('offen'));
          w.classList.toggle('offen', auf);
        }
        x0 = null;
      };
      w.addEventListener('pointerup', ende);
      w.addEventListener('pointerleave', ende);
      w.addEventListener('pointercancel', ende);
    });
  }

  // ---------- Ereignisse ----------
  document.addEventListener('click', (ev) => {
    const el = ev.target.closest('[data-act]');
    if (!el || el.disabled || !el.dataset.act) return;
    if (gewischt && el.closest('.wisch-vorne')) {
      gewischt = false;
      return;
    }
    const f = AKTIONEN[el.dataset.act] || RAHMEN[el.dataset.act];
    if (f) {
      ev.preventDefault();
      f(el.dataset.arg);
    }
  });
  document.addEventListener('input', (ev) => {
    if (ev.target.id === 'suche') {
      Z.q = ev.target.value;
      document.getElementById('ergebnisse').innerHTML = suchErgebnisse();
    }
  });

  // ---------- Rahmen: Sprache, Abläufe, Lage ----------
  function rahmenZeichnen() {
    const r = document.getElementById('rahmen');
    const knopf = (act, arg, text, an) => `<button class="${an ? 'an' : ''}" data-act="${act}" data-arg="${arg}">${esc(text)}</button>`;
    const schalter = (act, text, an) => `<label class="r-schalter"><button class="schalter ${an ? 'an' : ''}" role="switch" aria-checked="${an}" data-act="${act}"><i></i></button>${esc(text)}</label>`;
    r.innerHTML = `<div class="r-kopf">${appSymbol}<div><b>${esc(t('rahmen.titel'))}</b><p>${esc(t('rahmen.untertitel'))}</p></div><button class="r-zu" data-act="menue" aria-label="${esc(t('rahmen.schliessen'))}">${sym('x')}</button></div>
      <h3>${esc(t('rahmen.sprache'))}</h3><div class="r-reihe">${knopf('sprache', 'de', 'Deutsch', Z.sprache === 'de')}${knopf('sprache', 'en', 'English', Z.sprache === 'en')}</div>
      <h3>${esc(t('rahmen.ablaeufe'))}</h3><div class="r-spalte">
        ${knopf('ablauf', '0', t('rahmen.ablauf0'))}
        ${knopf('ablauf', '1', t('rahmen.ablauf1'))}
        <div class="r-unter">${t('rahmen.ablauf1b')}: ${['mail', 'bank', 'versicherung'].map((q) => knopf('ablauf', '1-' + q, t('rahmen.quelle.' + q))).join('')}</div>
        ${knopf('ablauf', '2', t('rahmen.ablauf2'))}${knopf('ablauf', '3', t('rahmen.ablauf3'))}</div>
      <h3>${esc(t('rahmen.zustand'))}</h3><div class="r-reihe r-lage">${['ok', 'kein', 'ablago'].map((n) => knopf('netz', n, t('rahmen.netz.' + n), Z.netz === n)).join('')}</div><div class="r-spalte r-abstand">${schalter('mitTiteln', t('rahmen.titelInMitteilung'), Z.mitTiteln)}${schalter('tippstellen', t('rahmen.tippstellen'), document.body.classList.contains('tippstellen'))}</div>
      <h3>${esc(t('vorschlag.rahmen'))}</h3><div class="r-spalte r-vorschlaege">${schalter('vorschlaege', t('vorschlag.zeigen'), Z.vorschlaege)}<p>${esc(t('vorschlag.erklaerung'))}</p>
        ${Z.vorschlaege ? `<ol>${[1, 2, 3, 4, 5].map((i) => `<li><button data-act="vorschlagZeigen" data-arg="${i}">${esc(t('vorschlag.v' + i))}</button></li>`).join('')}</ol>` : ''}</div>
      <div class="r-reihe">${knopf('neu', '', t('rahmen.neu'))}${knopf('testZeigen', '', t('rahmen.test'))}</div>
      <div class="r-test ${Z.testOffen ? 'offen' : ''}"><h3>${esc(t('test.titel'))}</h3><p>${esc(t('test.einleitung'))}</p><ol>${[0, 1, 2, 3, 4, 5].map((i) => `<li>${esc(t('test.a' + i))}</li>`).join('')}</ol><p>${esc(t('test.ende'))}</p></div>`;
    document.documentElement.lang = Z.sprache;
    document.title = t('rahmen.titel');
  }
  const RAHMEN = {
    sprache: (s) => {
      Z.sprache = s;
      hashSetzen();
      zeichnen();
    },
    ablauf: (a) => {
      kamStopp();
      Z.blatt = null;
      Z.toast = null;
      document.body.classList.remove('menue-offen');
      if (a === '0') {
        Z.uhr = '18:05';
        Z.tab = 'start';
        Z.stapel = [{ s: 'willkommen' }];
        zeichnen();
      } else if (a === '1') {
        Z.uhr = '08:12';
        Z.tab = 'start';
        Z.stapel = [{ s: 'start' }];
        zeichnen();
      } else if (a.startsWith('1-')) {
        Z.uhr = '07:45';
        Z.tab = 'start';
        Z.stapel = [{ s: 'start' }, { s: 'fremd', q: a.slice(2), phase: '' }];
        zeichnen();
      } else if (a === '2') {
        Z.uhr = '10:30';
        Z.q = '';
        Z.tab = 'suche';
        Z.stapel = [{ s: 'suche' }];
        zeichnen();
      } else if (a === '3') {
        Z.uhr = '19:42';
        Z.tab = 'todo';
        Z.stapel = [{ s: 'sperr' }];
        zeichnen();
      }
      Z.ablauf = a;
      hashSetzen();
    },
    netz: (n) => {
      Z.netz = n;
      Z.offline = n !== 'ok';
      Z.faceOk = false;
      zeichnen();
      if (!Z.offline) wartendeSenden();
    },
    offline: () => RAHMEN.netz(Z.offline ? 'ok' : 'kein'),
    vorschlaege: () => {
      Z.vorschlaege = !Z.vorschlaege;
      zeichnen();
    },
    // Springt zu der Stelle, an der ein Vorschlag zu sehen ist
    vorschlagZeigen: (i) => {
      Z.vorschlaege = true;
      if (Z.offline) RAHMEN.netz('ok');
      if (['1', '2', '3'].includes(i)) {
        RAHMEN.ablauf('1');
        kamStart();
      } else if (i === '4') {
        RAHMEN.ablauf('1');
      } else if (i === '5') {
        RAHMEN.ablauf('1-mail');
      }
      document.body.classList.remove('menue-offen');
    },
    mitTiteln: () => {
      Z.mitTiteln = !Z.mitTiteln;
      zeichnen();
    },
    tippstellen: () => {
      document.body.classList.toggle('tippstellen');
      zeichnen();
    },
    neu: () => {
      kamStopp();
      Z = neuerZustand(Z.sprache);
      Z.ablauf = '';
      hashSetzen();
      zeichnen();
    },
    testZeigen: () => {
      Z.testOffen = !Z.testOffen;
      rahmenZeichnen();
    },
  };
  function hashSetzen() {
    const teile = [`sprache=${Z.sprache}`];
    if (Z.ablauf) teile.push(`ablauf=${Z.ablauf}`);
    history.replaceState(null, '', '#' + teile.join('&'));
  }

  // ---------- Start ----------
  const h = new URLSearchParams(location.hash.slice(1));
  const sprache = h.get('sprache') || ((navigator.language || 'de').startsWith('de') ? 'de' : 'en');
  Z = neuerZustand(sprache === 'en' ? 'en' : 'de');
  zeichnen();
  if (h.get('ablauf')) RAHMEN.ablauf(h.get('ablauf'));
  if (h.get('offline') === '1') RAHMEN.netz('kein');
  if (h.get('vorschlaege') === '1') {
    Z.vorschlaege = true;
    zeichnen();
  }
})();
