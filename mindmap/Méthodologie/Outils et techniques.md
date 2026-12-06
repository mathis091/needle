# Outils et techniques

| Outil / technique | Usage | Preuves |
|---|---|---|
| API publique Mastodon (lookup, statuses, followers, following) | Collecte de tous les comptes sans connexion | P-02 à P-09 |
| `/api/v1/statuses/:id/history` | Versions successives des posts édités (image d'origine) | P-10, P-36 |
| Wayback Machine (CDX API, captures `id_`) | Retrouver un post supprimé ; vérifier les autres comptes | P-31, P-23 |
| API OpenStreetMap (changesets, osmChange, historique des nœuds) | Lieux et heures des éditions, anciens noms | P-32 |
| Google Lens (`uploadbyurl`) | Géolocaliser des photos, identifier le modèle de voiture | P-09, P-10, P-33, P-34 |
| crt.sh (transparence des certificats) | Lister les hôtes ufotopia.fr sans les deviner | P-14 |
| RDAP AFNIC | Date d'enregistrement du domaine | P-14 |
| Client IRC web + client websocket Python (IRCv3 CHATHISTORY) | Historique des salons en lecture seule | P-15, P-18, P-29 |
| API GitHub + `git clone --mirror` / `git log -p` | Forks, profils, historique des commits | P-16, P-17, P-19, P-21 |
| Sherlock (venv) | Recherche de pseudos sur ≈ 400 sites, vérifiée à la main | P-35, P-39 |
| yt-dlp, ffprobe, ffmpeg (spectrogrammes), OpenCV, md5 du PCM | Comparaison de la vidéo .onion avec l'original | P-37 |
| img2pdf, captures d'écran | Archivage des pages et documents | P-11, P-20, P-23 |

Tous les fichiers bruts sont dans `evidence/`, décrits par `evidence/INDEX.md` ; la chronologie de l'enquête est dans `evidence/journal_preuves.md`.
