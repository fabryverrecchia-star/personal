# Jacqueline, site officiel (v2)

Studio_18h22 · Fabrizio Verrecchia · décembre 2026. Notes internes : ce fichier ne se dépose pas sur l’hébergement.

Site statique : envoyer **tout le contenu de ce dossier** à la racine de l'hébergement (y compris le fichier caché `.htaccess`).

## Contenu

- `index.html` : le site (une page).
- `mentions-legales.html`, `confidentialite.html` : pages légales, liées depuis le pied de page.
- `404.html` : page « introuvable ».
- `presse.html` : la page presse, tous les articles (auteur, date, titre, citations, lien). L’accueil présente les six articles, puis le bouton « Voir toute la presse ».
- `assets/` : images, polices, vidéo, carte PDF.
- `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest` : icônes (onglet, écran d'accueil iPhone et Android).
- `robots.txt`, `sitemap.xml` (avec les photos, pour Google Images) : pour Google.
- `humans.txt` : crédits, invisibles pour les visiteurs.
- Mentions légales : direction artistique intérieure et architecture d’intérieur, Pierre Gonalons (lien vers pierregonalons.com).
- `.htaccess` : redirection HTTPS, page 404, sécurité, cache (adapté à l'hébergement OVH).

## Informations légales

Plus aucun champ à compléter. La médiation est mentionnée sous « Réclamations » (coordonnées du médiateur communiquées sur demande) : dès que la SARL adhère à un médiateur de la consommation, ajouter son nom et son site dans `mentions-legales.html` pour être pleinement en règle.

Renseignés : SARL Jacqueline, capital 5 000 €, RCS Paris 106 419 005, TVA FR54106419005, siège 14 rue Charles V, 75004 Paris, gérant Gustave Migdal, téléphone 01 88 61 14 25 ; directeurs de la publication Gustave Migdal et Fabrizio Verrecchia ; hébergeur OVH ; design, illustrations et photographies Fabrizio Verrecchia — Studio_18h22.

Le nom de domaine retenu est `jacqueline-restaurant.com` (celui de l'adresse e-mail). S'il change, le remplacer dans `index.html` (balises `canonical`, `og:` et données structurées), `robots.txt`, `sitemap.xml` et les deux pages légales.

## Ce qui est déjà en règle

- Google Ads (Google Tag Manager GTM-K45G4QHL, conversion « clic sur Réserver » AW-18565438155) : Consent Mode v2 refusé par défaut, `gtm.js` chargé seulement après « Accepter » dans le bandeau cookies. Choix gardé 6 mois, modifiable via « Gestion des cookies » en pied de page. Chaque lien Zenchef appelle `gtag_report_conversion()`.
- Polices, images et vidéo hébergées sur le site.
- Mention loi Évin dans le pied de page, sous la carte des vins et sur le menu.
- Allergènes et prix nets (TTC, service compris) indiqués sur la carte et dans les mentions légales.
- Crédits : design, illustrations et photographies, Fabrizio Verrecchia — Studio_18h22.

## Le site

- Préchargement : le picto se trace, se remplit, puis le rideau bourgogne se lève sur la photo de la salle.
- Accueil plein écran, barre d'accès rapide (Réserver, La carte, Les vins, Accès).
- Séquences : bande horizontale (glisser au doigt, trackpad, flèches ou souris). Le défilement vertical de la page n'est jamais bloqué.
- Le menu et la carte des vins s'ouvrent dans une feuille (liens directs `#carte` et `#vins`).
- Le chef, un carrousel de photos (façade côté rue, plats, carte, salle) et une courte boucle vidéo de la viande, la maison, réservation, pied de page.
- Bon cadeau : bandeau défilant en haut de l'accueil, entrée du menu, lien sous la réservation, pied de page et une fenêtre centrée, sur voile bourgogne, au premier défilement ou après 6 secondes (bureau et mobile ; elle attend le choix sur les cookies). Fermée, elle ne revient pas avant 14 jours (60 jours après un clic sur « Offrir »).
- La presse : Le Figaro, La Tribune Dimanche, Yonder, Le Bonbon, Fine Dining Lovers, Les Hardis : auteur, date, titre, citations en texte (`blockquote`) et lien « Lire l’article ». Au survol (bureau), un aperçu de l'article suit le pointeur ; sur mobile, l'aperçu reste affiché sous chaque titre. Le clic ouvre l'article. Les photos des aperçus sont tirées au hasard parmi celles du site à chaque visite. Pour ajouter un article : copier un `<li class="pr-item">` dans la section `#presse` de `index.html` et dans `presse.html`.
- Carte de décembre 2026 : menu et allergènes, carte des vins, menu PDF (`assets/menu-jacqueline.pdf`).
- Données structurées (JSON-LD Restaurant) : description gastronomique complète ; 01 88 61 14 25 principal, 01 88 61 14 26 en contact complémentaire (aussi en pied de page).
- Textes à valider : citation et bio du chef, horaires (« Déjeuner & dîner, sur réservation »).
