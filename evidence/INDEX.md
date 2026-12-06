# INDEX DES PREUVES — Needle in a haystack
Collecte : 2026-12-01/02. Toutes les sources sont publiques, sauf le cas limite marqué ⚠ (#secret).
Le journal chronologique de l'enquête est dans journal_preuves.md.

## 00_mandat/
- mail_client.png : mail de la cliente (capture du sujet, page 2) → point de départ @annabelle_67, symptômes du véhicule

## 01_mastodon/ : API publique mastodon.social
- <compte>.json : profil, tous les posts, abonnés et abonnements, historique des posts édités (9 comptes)
- mastodon_export_lisible.md : la même chose en texte lisible
- media/<compte>/ : toutes les images des posts. EDIT_<id>_vN_* = images de chaque version d'un post édité
  - media/camille_martin_90/EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png → C3 Picasso bleue (version 1, retirée ensuite)
  - media/annabelle_67/2026-08-07_117055384055595622_* → Zolpidem Biogaran 10 mg + Sertraline 50 mg
  - media/chloepicard/EDIT_* → images d'origine remplacées par Chloé
- camille_eclipse_v1_C3.png / camille_eclipse_v1_zoom_C3.png : la voiture (zoom)

## 02_wayback/ : Internet Archive
- alain_post_supprime_117009002092709312.json + _context.json + selfie : post d'Alain supprimé (30/07) et échange avec s_keller
- cdx_*.txt : listes des captures CDX par compte

## 03_osm/ : OpenStreetMap
- changesets_apicard1.xml, cs_*.osc.xml, node_*_history.xml : les 13 éditions d'Alain (lieux, dates, anciens noms)

## 04_cv_linkedin_doyoubuzz/
- camille_CV_ATS_LinkedIn.pdf (+ page1/page2.png) : CV de Camille, document joint à son post LinkedIn → « Permis B », Mundolsheim, 36 ans, camille.martin.90@gmail.com, astronomie/astrophotographie
- camille_linkedin_post_capture_*.jpg : captures du post
- charles_CV_doyoubuzz_capture_20261202.pdf/.jpg + _page.html + _texte.txt : CV de Charles (le PDF d'origine est derrière un captcha DoYouBuzz, non contourné)
- BROKEN_*.html : anciens « PDF » cassés = en réalité la page captcha de DoYouBuzz (gardés pour traçabilité)

## 05_ufotopia/
- ufotopia_*.body/.headers : page, script.js (commentaire « /join #private Th3yAr3Watch1ngUs »), css
- crtsh_ufotopia.json/.html, liste_hotes_crtsh.txt, test_sous_domaines.txt : transparence des certificats + 1 GET par hôte listé
- leurre_underground.html, sous_domaines_reponses/ : pages leurres
- irc_index.html, irc_config.json : client IRC gamja → wss://irc.ufotopia.fr/webirc
- rdap_ufotopia.json : enregistrement du 21/08/2026, titulaire anonymisé

## 06_github/
- Cam-Code-90/ : profil, dépôts, abonnés (driftptr, 3ll1maCipher), irc-ufotopia.bundle (clone complet), gitlog, commit_d62f0e2_env_fuite.txt (#secret / T3llN0on3)
- driftptr/ : profil, dev-tools.bundle, dev-tools_sync_paths.py (« /Users/charles.picard/… ») → driftptr = Charles
- 3ll1maCipher/profil.json : bio « … ufotopia.fr », créé le 12/08/2026
- forks_Malware-Research-Hub.json : fork de Cam-Code-90 le 09/09 (lien IRC ↔ GitHub)

## 07_irc/
- irc_private_2026-09-09.txt : #private (clé publique dans script.js) — Cam_Code_90 / driftptr, « la voiture on en parle ? »
- ⚠ irc_secret_2026-09-09.txt : #secret (clé fuitée dans un .env supprimé, accès lecture seule autorisé par l'enquêteur) — AVEUX de Camille (éclipse du 12/08 + haunted hotel), lien OneDrive, .onion

## 08_permis/
- retrait_permis.jpeg / retrait_permis_camille.pdf : lettre 48SI, M. MARTIN Camille né le 09/03/1990, permis sans aucun point depuis le 09/12/2019 (OneDrive partagé par driftptr dans #secret)

## 09_sandrine/ : Bluesky san-keller + Pixelfed sandrine-k (JSON + médias)

## 10_divers/ : Meetup (alibi d'Alain le 03/09), page Gendarmerie (article détourné par rpicard5), bibliothèque, sorties Sherlock, script de collecte

## 11_video_onion/
- video_onion.mp4 (fournie par l'enquêteur, depuis le .onion) vs original_youtube_quyXS4a0JGQ.mp4 (« 11B-X-1371 »)
- spectro_full.png / spectro_original_youtube.png : spectrogrammes → « You are already dead » (~0–35 s) et « We are the antivirus » (~63–85 s)
- scenes_sheet.jpg : changements de scène
- Résultat : audio IDENTIQUE au bit près, aucune image différente (comparaison image par image, seuil bas), aucune donnée cachée dans le MP4 → le « message caché » est celui de l'original (spectrogramme).

## 12_haunted_hotel/ : photos Google Maps de l’hôtel abandonné de Saint-Hippolyte (invader : gmaps_photo_3)
## 13_blog_jean_benoit/ : blog Wix « Crayon Éclairé » de Jean Benoit (3 articles, HTML, RSS, sitemap, images)

## 14_chloe/
- NOTES_chloe.md : synthèse de l'approfondissement sur Chloé (posts, lieux, FAV, Sherlock, lecture de « ta soeur »)
- lens_donon_capture.jpg : Google Lens → post du 28/07 = Temple du Donon
- lens_defile_ORT_capture.jpg : Google Lens → post du 10/08 = défilé DNMADE ORT Strasbourg
- (source en ligne, non téléchargeable : https://www.jds.fr/manifestations-et-animations/festival/foire-aux-vins-fav-colmar-123521_A → FAV 2026 du 31/07 au 09/08, 11h–1h ; Gims le 04/08)

## 15_alain/
- NOTES_alain.md : chronologie des sorties d'Alain (OSM + posts), analyse de l'hypothèse « usage le soir »
- jds_cine_plein_air_mamma_mia_WebFetch_20261206.txt : séance du 26/08 à La Wantzenau partagée par Alain
- (10_divers/pastebin_u_apicard1_20261206.html : compte pastebin apicard1 créé le 03/08/2026)

## 16_jean_benoit/
- NOTES_jean_benoit.md : synthèse (surveillance de la rue, blog, passage sur l'IRC, absence de #private/#secret, remarque sur le masque d'hôte partagé)

## 17_rpicard5/
- NOTES_rpicard5.md : analyse du profil (photos reprises du web, date fausse, incohérence de nom)
- lens_exact_mandragore.jpg : Lens, correspondances exactes de la photo « Au bar avec ma cousine » (photo promo du bar, en ligne depuis 2016)
- lens_exact_cosmos.jpg : Lens, correspondance exacte de la photo du Cosmos (article Pokaa 17/04/2023)
- lens_avatar_rpicard5.jpg : Lens sur l'avatar, aucune correspondance
- source date d'inauguration du Cosmos : https://www.strasbourg.eu/-/webmag-ing-cosmos-20230603 (inauguré le vendredi 2 juin 2023)
