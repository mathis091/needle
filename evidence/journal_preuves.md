# Journal de preuves — Needle in a haystack (collecte 2026-12-02)

Méthode : API publique Mastodon (lookup/statuses/followers/following) via navigateur, sans connexion.

## Comptes et liens
| Compte | Identité/rôle | Source |
|---|---|---|
| @annabelle_67 | Cliente, Annabelle PICARD, Mundolsheim | signature mail (PDF), https://mastodon.social/@annabelle_67 |
| @apicard1 | Alain Picard, mari, traducteur technique freelance FR/EN | post 117191363673219156 « mon très cher mari @apicard1 » |
| @charles_pi | Charles Picard, fils, dev & étudiant Epitech | doyoubuzz.com/picard-charles ; « Bravo frangin » de Chloé (116996736332616767) |
| @chloepicard | Chloé Picard, fille, étudiante en mode | Annabelle « tellement fière de toi » (117090102354326963) |
| @camille_martin_90 | Camille Martin, frère d'Annabelle, 36 ans, Mundolsheim, sans emploi, #UFO, astrophotographie | post Annabelle 117093110551078546 « Mon frère » ; LinkedIn/CV |
| @JeanBenoit | Voisin, propose de garder les plantes pendant les vacances, complotiste | 116959375636488211, 116959651017314108, 117184880273718350 |
| @s_keller | Sandrine Keller, chargée de projet localisation, proche d'Alain | 117009130702472253 « mes photos tu as aimé ? 🤭 » |
| @rpicard5 | « cousine » d'Annabelle, compte créé le 2026-11-23 | 117665257039451325 |
| @asta56 | compte vide créé le 2026-11-16, suit la famille : non exploité | API |

## Faits clés horodatés
- 2026-06-25 Annabelle « En rando avec mon mari » (photo couple).
- 2026-07-09 / 08-21 Annabelle « fatiguée ».
- 2026-07-21 Annabelle « Bientôt les vacances avec ma famille » ; Jean Benoit « je viens garder vos plantes ? » → accès à la maison pendant l'absence.
- 2026-07-21 11:15 OSM apicard1 : édition Pharmacie Lossel-Klein (Mundolsheim, 48.6419,7.7141).
- 2026-07-28 Charles : vélo à plat ; 2026-08-03 : « vélo enfin récupéré » (trajets sans vélo entre ces deux dates).
- 2026-08-04 Chloé au stand « L'atelier du burger », Foire aux Vins d'Alsace (Colmar), badge « TECHNIQUE / ROAD 04/08/2026 » (117037138639104752, 117031030534067487).
- 2026-08-04 Annabelle/Alain : retour de vacances.
- 2026-08-06 Annabelle s'endort dans le bus ; 2026-08-07 « Nouveau traitement » : photo boîtes Sertraline Viatris 50 + Zolpidem Biogaran 10 mg (117055384055595622).
- 2026-08-12 soir (éclipse partielle au coucher du soleil) ; 2026-08-13 Camille « Petit spot caché pour l'éclipse, il n'y avait personne » #EclipseEnSolo, photo d'un champ isolé avec une voiture garée au bord gauche (117087499927713454).
- 2026-08-14 Camille cherche un emploi ; Annabelle : « il n'est pas titulaire du permis de conduire ».
  CONTRADICTION : CV LinkedIn de Camille : « Mundolsheim, Bas-Rhin | 36 ans | Permis B | camille.martin.90@gmail.com » ; loisirs : astronomie, astrophotographie.
- 2026-08-31 Annabelle : nouvelle crise de somnambulisme, rapportée par Alain ; Alain : « ça commence à devenir inquiétant ».
- 2026-09-05 Annabelle soupçonne un vol de carburant ; 2026-09-07 Jean Benoit : « je note TOUT depuis des mois ».
- 2026-11-23 rpicard5 relaie un article France 3 sur un réseau de vols (5 mises en examen).

## Alain : localisation par OSM (api/0.6/changesets?display_name=apicard1)
13 changesets, presque tous en soirée à Strasbourg (Krutenau, Petite France), source « local knowledge » :
Les Opportunistes (07-17 21:39), Carrefour City (07-18), Du pain et des gâteaux (07-19), Lalibela (07-20 20:28), Pharmacie Mundolsheim (07-21), Origano (07-24 19:18), Purattu (08-08), Boulangerie Keil (08-15), Librairie Farfafouilles (08-15), Bistrot des Copains (08-19), Aux temps Suspendus (08-20), Au petit tonnelier (08-31 20:24), Drunky Stork Social Club (09-01 20:37).
Posts concordants : resto Krutenau (07-17 22:14), café terrasse (07-18), photos de restaurant le 09-03.

## Écartés / à ne pas utiliser
- pastebin.com/u/apicard1 : pastes de spam crypto (« Changelly exploit »…), sans lien avec le personnage → probable homonyme ou bot.
- Photo CTF de Charles (117196393207230037) : affiche des identifiants d'une vraie plateforme Epitech → hors périmètre (intrusion), non exploité.
- EXIF : Mastodon supprime les métadonnées (vérifié sur 6 JPG) → rien à tirer.
- QR du badge FAV : non décodable (image générée).
- @TraductionsAllemand (suivi par Alain) : compte de 2025, probable vraie personne → non creusé.

## ufotopia.fr
- Page publique : terminal « follow the white rabbit ». script.js (lien direct de la page) : commandes help/whoami/rabbit/exit ; chemins /f/u/z/z/i/n/g/… = « fuzzing are forbidden » → piège anti-fuzzing, non suivi.
- Commentaire en clair à la fin de script.js : `// /join #private Th3yAr3Watch1ngUs`.
- Wayback CDX ufotopia.fr* : aucune capture.

## Mise à jour 2 (2026-12-02, ~11h)
### Historique des modifications Mastodon (/api/v1/statuses/:id/history)
- Post éclipse de Camille 117087499927713454 : 6 versions. La v1 (2026-08-13 09:31) contient l'image
  https://files.mastodon.social/media_attachments/files/117/087/489/669/665/211/original/b0ba8d736f2fe89c.png
  → Citroën C3 Picasso BLEUE presque entière, garée en bord de champ au coucher du soleil (plaque hors champ).
  v3/v4 (2026-08-14 08:14) : 6eff6c80b3c3b427.jpeg, même scène légèrement recadrée.
  v5 (2026-08-14 09:07) : recadrage d8054a496609c7f1.jpeg, la voiture est presque coupée. v6 : ajout de #EclipseEnSolo.
  → Camille a retiré volontairement la voiture de l'image, 1 h avant de publier son offre d'emploi et le jour même où Annabelle écrit qu'il n'a pas le permis.
- Chloé : images remplacées sur 117037138639104752 (orig. 7e02cd5679f0b891.jpg), 117042471524191278 (orig. 4d450ce5b5527a25.png) ; texte ajouté après coup sur 117031030534067487.
- EXIF des originaux : supprimés par Mastodon (le chunk eXIf des PNG ne contient que les dimensions).

### Google Lens (lens.google.com/uploadbyurl)
- Alain 2026-09-03 (181089bcd9425e20.png et 6696efe451e5f1ba.png) → La Fignette, 5 rue de la Vignette, Strasbourg Petite France (auvent « LA… »).
- Alain 2026-07-18 « café en terrasse » (910a09ca09561933.png) → Café Brant, place de l'Université, Strasbourg.
- Sandrine 2026-09-01 18:35 (f155d50ce6003728.png) → terrasse flottante « Le Lavoir », sur l'Ill, Strasbourg. Le même soir à 20:37, Alain modifie la fiche OSM du Drunky Stork (Petite France).
- Sandrine 2026-07-31 « terrasse à midi » (4a78fde752b6b1ad.jpg) → correspondance faible : La Taverne du Quai (Petite France).

### OSM : anciens noms des lieux modifiés par Alain
- node 1211141262 : Phanthong → Purattu (édité par apicard1 le 2026-08-08).
- node 6400364590 : Le Transsibérien → Les Opportunistes (renommé en 2026-01, apicard1 édite le 2026-07-17).

### ufotopia.fr
- Commande `/join #private Th3yAr3Watch1ngUs` tapée dans le terminal → « command not found » (ce n'est pas une commande du terminal).
- Transparence des certificats (crt.sh, passif) : des dizaines de sous-domaines créés en masse le 2026-09-02 (agency, archive, operation, secrets, classified, matrix…), qui ressemblent à des leurres anti-énumération. 3 certificats à part le 2026-09-03 : www., underground., paste. → NON visités en attente de validation (risque d'être assimilé à du fuzzing).

## Mise à jour 3 (2026-12-02, ~11h20)
- underground.ufotopia.fr (trouvé via crt.sh) : page générique « UNREGISTERED NODE DETECTED… La transmission a été enregistrée ». Le nom d'hôte affiché est injecté par JS (window.location.hostname) → même page pour tous les sous-domaines = LEURRE qui enregistre les visiteurs. Exploration des sous-domaines stoppée.
- paste.ufotopia.fr : la page ne charge pas (navigation en échec).
- Recherche Mastodon (hashtags ufotopia/EclipseEnSolo/Mundolsheim, comptes « ufotopia », « Crayon Eclairé ») : rien de lié à l'enquête ; les comptes qui sortent sont de vraies personnes, non exploités.

## Mise à jour 4 (2026-12-02, ~12h)
### Sherlock (venv local, --folderoutput evidence/sherlock)
- apicard1 : beaucoup de « trouvés », mais vérification faite ce sont des homonymes antérieurs à 2026. GitHub : Andrew Picard, San Diego, 2023. Chess.com : US, 2018. Duolingo : « andrew picard ». Docker Hub : 2024. Pastebin : spam. → FAUX POSITIFS. Seul OpenStreetMap est le bon.
- JeanBenoit / camille_martin_90 / chrlspicard / alain-picard : résultats non pertinents (nom commun, faux positifs du proxy : 7Cups, Bandcamp…).
- san-keller (2e pseudo annoncé dans la bio Mastodon de Sandrine) : 
  * Bluesky san-keller.bsky.social « Sandrine K », créé 2026-07-13 (même jour que Mastodon). Posts : localisation/travail ; 2026-08-05 image « Navigation » (canal, style Amsterdam) ; 2026-08-14 « #wheelsupagain » ; lien vers Pixelfed.
  * Pixelfed gram.social/sandrine-k « SandrineKeller », créé 2026-07-13, « Travel - Photo - Freelance », 8 posts (07-13 → 08-29) : kougelhopfs « fin de journée au centre » (07-18), dunes « duinen » + plage (07-28), musée (08-02), restaurant (08-19), galerie Barcelona/Paris (08-29).
  * Jenny17@gram.social (abonnée de s_keller sur Mastodon) : « JENNY Pisenlit », créé 2026-11-25, 0 post → probablement sans intérêt.
### Wayback Machine (CDX)
- POST SUPPRIMÉ d'Alain : https://mastodon.social/@apicard1/117009002092709312 (capturé le 2026-07-30 13:39, API capturée aussi)
  Texte : « Ça fait du bien de déconnecter un peu du boulot. Mais qui est sur Mastodon fin juillet ? #vacances » + selfie miroir (alt « Selfie »), image sauvegardée dans evidence/alain_selfie_supprime_20260730.png
  Contexte : s_keller « ça te va bien, et mes photos tu as aimé ? 🤭 » → Alain « Merci. Oui. Elles sont très bien, ça m'a fait très plaisir ! » (la réponse est toujours en ligne, le post d'origine a été supprimé).
- Image v1 de l'éclipse de Camille (avec la C3) sauvegardée : evidence/camille_eclipse_v1_C3.png
### Meetup
- Lien RSVP d'Alain (post 2026-09-01) : « Weekly Language Exchange », jeudi 3 sept. 2026 19h–21h, Chez les Lùschtig, 86 Grand'Rue, Strasbourg. Le même soir (20h45 locale), Alain poste deux photos de La Fignette (5 rue de la Vignette), à table face à une autre personne.
### ufotopia.fr
- RDAP AFNIC : domaine enregistré le 2026-08-21, titulaire anonymisé (« Ano Nymous »), registrar Scaleway → rien de plus, pas creusé (risque « méta »).

## Mise à jour 5 (2026-12-02, ~12h30)
### Wayback : comparaison des statuts archivés avec les statuts actuels
- annabelle_67, camille_martin_90, charles_pi, chloepicard, JeanBenoit, s_keller, rpicard5 : tous les statuts archivés existent encore → aucune autre suppression détectée. Seule suppression : le post d'Alain 117009002092709312.
- Limite : la plupart des captures datent du 16 au 30/11/2026. Les seules captures « d'époque » (2026-07-30) concernent Alain et s_keller.
- CV doyoubuzz de Charles : la page archivée (2026-11-16) et la page actuelle sont identiques (stage Sogeti janvier 2026). Le PDF est derrière un captcha anti-robot → non contourné.
  À noter : le CV ne mentionne pas le stage d'été annoncé sur Mastodon (17/07 « stage pour cet été », 19/07 « prêt à commencer demain »).
### C3 Picasso
- Google Lens sur l'image v1 de l'éclipse : toutes les correspondances = Citroën C3 Picasso (modèle confirmé).
- Aucune autre photo de voiture chez Annabelle, Alain, Jean Benoit ou rpicard5 → lien C3 / Annabelle pas encore établi par une source.
- Géolocalisation du champ : coucher du soleil le 12/08 vers l'ouest-nord-ouest (azimut ≈ 293°), collines basses avec un mât à droite. Pas de point de repère identifiable → non concluant.
### rpicard5 (compte créé le 2026-11-23, 5 posts le même jour)
- Avatar masculin, mais appelle Annabelle « ma cousine ».
- Lens : « ouverture du cinéma en juin » = Le Cosmos (ex-Odyssée), Strasbourg ; « au bar avec ma cousine » = La Mandragore, 1 rue de la Grange, Strasbourg.
- Le 23/11, répond au fil sur le carburant (Annabelle/Jean Benoit, sept.) avec un article France 3 sur un réseau de vols → oriente vers une piste EXTÉRIEURE. Compte tardif, qui détourne l'attention : suspect (complice ou fausse piste).

## Mise à jour 6 (2026-12-02, ~12h45)
### Où se trouve le mot de passe
- Dernière ligne de https://ufotopia.fr/script.js (fichier chargé par la page d'accueil) : `// /join #private Th3yAr3Watch1ngUs`. Il n'est pas dans le HTML.
- www.ufotopia.fr = contenu identique (même etag, même script.js). Le serveur répond la même page d'accueil pour n'importe quel chemin (/f, /f/u/…) → pas de contenu caché derrière ces chemins.
- Recherches web sur « Th3yAr3Watch1ngUs » et « ufotopia » : rien d'utile. L'endroit où utiliser le /join reste inconnu.
### LinkedIn de Camille (profil public)
- Profil : Mundolsheim. Partage d'il y a environ 2 mois avec ce commentaire : « Ca justifie les tentatives intempestives de connexion sur mes réseaux ! j'ai des demandes de reset de mot de passe toutes les semaines. »
### rpicard5
- Sherlock : TikTok/Trello/YouTube/PyChess = faux positifs (404 ou pages génériques). Pas d'autre présence.
- L'article qu'il partage (FB France 3 : « cinq personnes âgées de 27 à 48 ans mises en examen après une série de v… ») correspond à l'affaire Gendarmerie 2026 « Haute-Savoie : interpellation d'une bande organisée spécialisée dans les vols de MÉTAUX » (tribunal de Bonneville).
  → Ce n'est ni du carburant, ni l'Alsace. « un vrai réseau qui tourne dans la région… le même genre d'affaire » est FAUX → désinformation qui détourne les soupçons vers l'extérieur.

## Mise à jour 7 (2026-12-02, ~13h30) — PERCÉE ufotopia
### crt.sh, liste complète (70 hôtes) → une requête GET par hôte listé (aucun nom deviné)
- Leurres : environ 40 hôtes renvoient la page générique « UNREGISTERED NODE » (md5 918f4d49), environ 20 ne répondent pas.
- Différents : irc. (client IRC web gamja → wss://irc.ufotopia.fr/webirc, cert. du 2026-08-23), e1m1. (Doom, 2026-08-23), admin. (302 → page de connexion, 2026-08-24, NON exploré), blackbox. (PrivateBin), anomaly. (Jeu de la vie), index. (miroir textfiles) → ces trois derniers sont des leurres thématiques.
### IRC irc.ufotopia.fr : `/join #private Th3yAr3Watch1ngUs` (clé trouvée en commentaire dans le script.js public). Lecture seule, aucun message envoyé.
Salons listés : #chat #cyber #gaming #general #help #linux #osint #private #random #ufo #urbex (les publics ne contiennent que de l'activité d'autres étudiants depuis le 26/11).
Historique #private du 2026-09-09 (heure du serveur) :
- 21:28 Ell1maCipher, Cam_Code_90, driftptr rejoignent ; Ell1maCipher repart.
- Cam_Code_90 : « ah oui c'est ptet la derniere maj que j'ai du faire sur le serveur, j'avais des pb de DB » → c'est Camille qui administre le serveur.
- Cam_Code_90 partage https://github.com/darama22/Malware-Research-Hub et dit « je l'ai fork au cas ou ».
- driftptr : « au fait t'as trouvé du taff ? » / Cam : « non c'est la galère pourtant j'ai mis un post sur linked, refait mon CV en mode ATS » → Cam_Code_90 = Camille Martin (cf. LinkedIn « CV Camille MARTIN ATS »).
- driftptr : « fait pas semblant tu vis avec maman tu connais la situation » / « t'es certainement plus proche des problèmes que moi » / « la voiture on en parle ? »
- Cam_Code_90 : « bon écoute je te propose qu'on switch de channel pour discuter plus tranquillement » / « tu sais du quel je parle » → 23:52 Ell1maCipher rejoint, Cam_Code_90 part.
- Remarque : Ell1maCipher → « Ell1maC » lu à l'envers = « Cam1llE » → probablement un alias de Camille (hypothèse).
- driftptr dit « maman » en parlant de la personne avec qui Camille vit → driftptr serait un enfant d'Annabelle (Charles ou Chloé) qui n'habite plus à la maison (à confirmer).
- Après le 17/11 : uniquement d'autres enquêteurs (txrx, padvu, axelh, visiteur…) → hors histoire, non utilisé.
### GitHub Cam-Code-90 (trouvé via la liste des forks de darama22/Malware-Research-Hub, fork daté du 2026-09-09 20:13 UTC = 22:13 heure FR)
- Compte créé le 2026-07-22. Followers : driftptr, 3ll1maCipher, Dvurechensky ; following : driftptr.
- Repos : irc-ufotopia (perso, « IRC ufotopia.fr », serveur ergo), plus des forks d'outils offensifs (bbot, hexstrike-ai, deepdarkCTI, ergo, Malware-Research-Hub…).
- Commits de irc-ufotopia : auteur « epitech » <camlle.martin.90@gmail.com> (avec une faute de frappe : camlle au lieu de camille).
- Commit d62f0e2 « add temporary environment configuration » ajoute un .env : IRC_CHANNEL=#secret / IRC_CHANNEL_PASSWORD=T3llN0on3 ; supprimé ensuite par 7d0a7c4 « remove accidentally committed environment file ».
- La tentative de rejoindre #secret avec cette clé a été BLOQUÉE de mon côté (identifiant fuité dans un dépôt = accès non autorisé). Décision laissée à l'utilisateur et à la responsable (cas limite « espace privé »).

## Mise à jour 8 (2026-12-02, ~14h15) — #secret, aveux de Camille
- Transcription complète : evidence/irc_secret_2026-09-09.txt. Accès autorisé explicitement par l'enquêteur, en lecture seule. Justification : clé publiée par négligence dans un dépôt GitHub public (commit d62f0e2).
- Ell1maCipher = Camille (« c'est toi cam ? » / « yep » ; « c'est ma darkside identity »).
- AVEU 1 : « tu te souviens l'éclipse du 12 aout ? » … « ouai ben c'est moi qui l'avait prise à ce moment la... » → Camille a pris la voiture le 12/08. Annabelle a failli porter plainte (« ma mère a faillit allez chez les keufs parce que la caisse était plus la »).
- AVEU 2 : il est retourné en voiture au « haunted hotel » (urbex) : « j'imagine que t'y est allé en bus 🤔 » / « pas vraiment » / « tu sais très bien » ; « promis c'est les 2 seules et unique fois » ; « alors c'était pour ca le poste insta ». Il y a tagué son « invader », visible « sur les photos référencées ».
- Lien .onion donné par Camille : qqugltfnewk5mmetrmjnsugoeh5ycsphly6jrblpg6exkivcesyovgid.onion (pas consulté : Tor ne passe pas par le proxy HTTP de la VM).
- Charles est au courant et garde le secret (« je garde ca pour moi », « fait juste gaffe ») → complice passif.
- Contexte du foyer : « entre les médocs et la nightwlaker » / « son traitement était hardcore » → somnambulisme et traitement d'Annabelle.
- Faux piratage : Camille a créé des profils (Ell1maCipher / 3ll1maCipher) et « fait comme si il essayait de hacker mon compte clean » → éclaire son post LinkedIn sur les « tentatives intempestives de connexion ».
- Indice suivant : « tu sais j'ai un pastebin » / « regarde bien la video que je t'ai envoyé / il y a un message vraiment bien caché ».
- Ambiguïté : « tu sais que ta soeur a emmené sa voiture au garage » (Camille parle à Charles → la sœur = Chloé ?) alors que dans son mail, Annabelle dit avoir emmené la voiture elle-même → à éclaircir.
### OneDrive (lien envoyé par driftptr) : « retrait_permis.jpeg »
- Lettre 48SI, Ministère de l'Intérieur : « M. MARTIN Camille, né le 09/03/1990 ». Permis à 0 point depuis le 09/12/2019 → « vous n'avez plus le droit de conduire un véhicule ». Liste d'infractions : Strasbourg, Mulhouse, Colmar, Haguenau, Schiltigheim, Illkirch, Bischheim, Sélestat.
  → Le « Permis B » de son CV est un MENSONGE. Annabelle a raison sur le fond (« pas titulaire du permis »).
### Identités
- driftptr = Charles Picard : github.com/driftptr/dev-tools/sync_paths.py contient « /Users/charles.picard/Documents/dev/freelance-july2026 » ; adresse de commit driftptr@proton.me ; SoundCloud driftptr = morceau « fldng » partagé par @charles_pi le 27/07.
  → Charles n'était donc pas en « stage » cet été mais en freelance (dossier « freelance-july2026 »), ce qui colle avec l'absence de stage d'été sur son CV.
- 3ll1maCipher (GitHub, créé le 2026-08-12, le JOUR de l'éclipse) : nom « PWN-KM1-404 », bio « Sometimes, the most dangerous lie is wearing a face that was never yours / ufotopia.fr » → c'est le LIEN dans l'histoire entre Camille et ufotopia.fr. Suit/est suivi par Cam-Code-90.
- Dvurechensky : vrai compte russe qui suit des centaines de milliers de comptes → bruit, ignoré.
- Pastebin pour 3ll1maCipher / Ell1maCipher / PWN-KM1-404 / Cam_Code_90 / driftptr : 404. Le « pastebin » de Camille est peut-être blackbox.ufotopia.fr (PrivateBin) → il faut un lien complet.

## Mise à jour 9 (2026-12-02, ~23h40) — vidéo du .onion et réarchivage
- Vidéo du .onion (fournie par l'enquêteur) comparée à l'original YouTube quyXS4a0JGQ (« 11B-X-1371 », Parker Warner Wright, 2015) :
  * mêmes caractéristiques (1920x1080, 25 i/s, 2991 images, 119,699 s, AAC 44,1 kHz)
  * audio décodé IDENTIQUE au bit près (md5 du PCM)
  * comparaison image par image en pleine résolution (seuil de 22/255, plus de 60 px) : 0 image différente
  * structure MP4 : aucune boîte en trop (ftyp/moov/udta « ©too »/free/mdat), pas de données après la fin
  * spectrogramme : « You are already dead » et « We are the antivirus », présents AUSSI dans l'original
  → Le « message vraiment bien caché » dont parle Camille = les messages du spectrogramme de l'original. Pas de modification propre à Camille dans le fichier.
- Réarchivage complet : voir INDEX.md. Les faux PDF (page captcha DoYouBuzz) sont renommés en BROKEN_*.html. Nouveaux PDF valides : CV de Camille (LinkedIn), CV de Charles (capture), lettre de retrait de permis.

## Mise à jour 10 (2026-12-02, ~23h55) — haunted hotel et Instagram
- « haunted hotel » = très probablement l'hôtel abandonné « hanté » de la RN83, 1 chemin de la Werb, 68590 Saint-Hippolyte (près de Sélestat, ville qui figure aussi dans la lettre 48SI de Camille). Fiche Google Maps « Hôtel abandonné » (Maison hantée).
- Photos publiques de la fiche : photo n°3 = « space invader » en pixel art noir sur fond rouge peint dans une fenêtre → correspond à « la ou j'ai taggé mon invader, ca se voit sur les photos référencées ». Fichiers : 12_haunted_hotel/. HYPOTHÈSE forte, auteur non prouvé.
- Instagram : seules les pages de profil publiques ont été consultées (sans compte).
  * camille_martin_90 : « Profile isn't available » ; cam_code_90, 3ll1macipher, ell1macipher, pwn_km1_404, camille.martin.90… : rien.
  * annabelle_67 (privé, 67 abonnés), chloepicard (561 abonnements), apicard1 (posts datés de 2012), cam_90 (privé) → homonymes / vrais comptes probables, NON exploités.
  → Le « post insta » de Camille n'a pas été trouvé.

## Mise à jour 11 (2026-12-02, ~23h55) — vidéo / pastebin, vérifications complémentaires
- Code source de la page .onion (fourni par l'enquêteur) : une simple balise <video src="/video.mp4"> + script lecture/pause. Pas de texte, pas de lien, pas de commentaire.
- Description YouTube de l'original : « Are you watching? » (Parker Wright, 30/09/2015).
- Spectrogrammes linéaires par tranches de 30 s (11_video_onion/spectro_lin_*.png) : seulement le contenu de l'original.
- Différence moyenne et maximale sur toutes les images (11_video_onion/diff_moyenne*.png, diff_max.png) : bruit de compression qui suit les contours de la scène, aucun texte ni filigrane (écart moyen ≈ 1/255, pic 112 sur un mouvement de main).
- Recherche de « blackbox », « privatebin » ou d'un lien ?id#clé dans toutes les preuves et dans tout l'historique git de irc-ufotopia : rien.
→ Conclusion : la vidéo du .onion = 11B-X-1371 réencodée (Lavf60.16.100), sans ajout. Le « message vraiment bien caché » = le spectrogramme de l'original (« You are already dead », « We are the antivirus »).
→ Le « pastebin » de Camille est sans doute blackbox.ufotopia.fr (PrivateBin), mais aucun lien de paste n'a été trouvé. Deviner un identifiant = brute-force, interdit → piste ouverte, à mettre dans « ce qui reste à éclaircir ».

## Mise à jour 12 (2026-12-03) — dump complet de l'IRC
- Client Python en lecture seule (websocket wss://irc.ufotopia.fr/webirc) : LIST, MODE, TOPIC, CHATHISTORY LATEST 1000 sur les 12 salons. Fichiers : 07_irc/irc_dump_brut_tous_salons.txt et irc_tous_salons_trie.txt.
- Serveur ergo-2.19.1, réseau « Ufotopia », créé le 2026-09-09 19:39:54 UTC.
- Modes : #private +k (Th3yAr3Watch1ngUs) ; #secret +kCmnst (T3llN0on3), +s = salon secret, absent de LIST. Aucun salon n'a de sujet (topic).
- Les historiques complets de #private (37 messages dans l'histoire) et #secret (104) confirment mot pour mot les transcriptions précédentes. Horodatage serveur en UTC : 21:19 UTC = 23:19 heure FR.
- Salons publics (#general, #osint, #cyber… : 25 messages) : uniquement d'autres enquêteurs à partir du 24/11 (Chronos, axelh, jason_wai…) → rien de lié à l'histoire.
→ Rien de nouveau sur le pastebin ni sur la vidéo dans l'IRC.

## Mise à jour 13 (2026-12-03) — essai « 11B X 1371 » comme identifiant pastebin.com
- Idée : un identifiant pastebin.com fait 8 caractères alphanumériques, comme 11BX1371. 10 variantes testées (11BX1371, 11bx1371, 11Bx1371, 11bX1371, 11B-X-1371, 11b-x-1371, 11B_X_1371, 11BX-1371, 11B-X1371, « 11B X 1371 ») sur /<id>, /raw/<id> et /u/<id> → toutes en 404.
- Contrôle : pastebin.com/u/apicard1 et /archive répondent bien → ce n'est pas un blocage.
- Pas testé sur blackbox.ufotopia.fr (fuzzing interdit sur ufotopia.fr ; un identifiant PrivateBin fait 16 caractères hexadécimaux, de toute façon incompatible).

## Mise à jour 14 (2026-12-03) — blog de Jean Benoit « Crayon Éclairé »
- URL : https://jeanbenoitlehmann.wixsite.com/crayoneclaire (lien apporté par l'enquêteur « depuis general » → à SOURCER autrement dans le rapport s'il vient d'un autre étudiant).
- Lien avec l'histoire : @JeanBenoit signe « - Crayon Eclairé 👁️ » son post Mastodon du 30/08 (5G) ; le blog reprend ce texte ; auteur Wix « jeanbenoitlehmann » → nom complet probable : Jean-Benoît LEHMANN.
- Non indexé par les moteurs de recherche (recherche « Crayon Eclairé » blog : rien) ; aucune capture Wayback.
- 3 articles (27/08 modifié le 30/08, 30/08, 04/09). Texte intégral + HTML + sitemap + RSS + images : 13_blog_jean_benoit/.
- Éléments utiles :
  * Linky : « quand vous partez en vacances, quand la maison est VIDE… » → il surveille les absences (il avait proposé de garder les plantes des Picard pendant leurs vacances → accès à la maison).
  * 5G : « Maux de tête, fatigue, insomnies — tout le quartier se plaint » → mêmes symptômes qu'Annabelle (fatigue) et Alain (« mal de tête persistant ») ; il les attribue à la 5G (fausse piste ; Annabelle est sous Zolpidem).
  * Téléphone (04/09, la veille du post d’Annabelle sur le « vol de carburant » du 05/09) : « je le laisse à la maison quand je pars quelque part d'important… personne ne sait où je suis » + « les gens qui laissent tout activé ET qui postent leurs photos en ligne juste après… (Suivez mon regard, je connais quelqu'un dans ma rue…) » → il vise un voisin qui poste ses photos géolocalisables (Camille et l'éclipse ? Alain et ses restaurants/OSM ?).
- Images : illustrations génériques (Photoshop, Getty/iStock 2018), sans EXIF utile. Commentaire « Ginette Beatrice » du 17/11 = probablement un autre enquêteur.
→ Jean Benoit : témoin qui surveille la rue et note tout ; rien ne prouve qu'il a utilisé la voiture (il a eu accès à la maison pendant les vacances).

## Mise à jour 15 (2026-12-03) — historique ancien des salons publics de l'IRC (correction)
- Mon dump précédent (CHATHISTORY LATEST/BEFORE) ne renvoyait que la fin de l'historique des salons publics. Nouveau dump avec CHATHISTORY AFTER depuis le 01/08 → 07_irc/irc_dump_publics_depuis_aout.txt, et extrait propre 07_irc/irc_publics_avant_novembre.txt.
- #general, 2026-09-10 20:41:40 UTC (22:41 heure FR) : <Crayon_eclaire> « Rester éclairé : jeanbenoitlehmann.wixsite.com/crayoneclaire » (arrivée à 20:41:14, départ à 20:42) → c'est Jean Benoit (signature « Crayon Eclairé » sur Mastodon) qui donne lui-même son blog sur le serveur de Camille, le soir qui suit les aveux de #secret (nuit du 9 au 10/09). Chemin dans l'histoire VALIDE vers le blog.
- Seuls comptes enregistrés (NickServ) vus sur le serveur : Cam_Code_90 et Ell1maCipher → cohérent avec un seul propriétaire, Camille.
- #gaming 2026-09-09 19:38 UTC : <Ell1maCipher> « hey il y a des gamers dans le chan ? ».
- Autres messages de septembre dans les salons publics (#cyber, #osint « winston_smith : J'ai l'impression d'être sur écoute », #urbex « userg9osjb8 : Je suis du bas-rhin… spots a partager », #ufo, BobLazar…) : pseudos anonymes sans lien démontré avec les personnages → ambiance ou figurants, gardés pour mémoire.

## Mise à jour 16 (2026-12-03) — Sherlock sur les nouveaux pseudos
- jeanbenoitlehmann, crayoneclaire, Crayon_eclaire : YouTube 404, Houzz = page anti-bot (renvoie 200 même pour un pseudo inexistant), omg.lol 404, Pychess 429 → TOUS FAUX POSITIFS.
- Ell1maCipher : YouTube 404 → faux positif.
- sandrine-k : Duolingo « Sandrine » créé en 2014 ; SoundCloud « Sandrine-k » avec des reposts d'il y a 12 ans ; Substack → sandrinek (sans lien) → vraies personnes homonymes antérieures à 2026, NON exploitées.
- Pseudos anonymes des salons publics (winston_smith, userXXXX…) : non lancés (noms trop génériques, risque de cibler de vraies personnes).
→ Aucune nouvelle présence en ligne pour les personnages.

## Mise à jour 17 — 2026-12-06 : recherche du site d'Alain (en cours)
- Pistes vérifiées sans résultat : champs du profil Mastodon @apicard1 (aucun, y compris la capture Wayback du 30/07/2026 13:18), profil OSM (description vide), sites ajoutés dans ses éditions OSM (tous des commerces), Panoramax (images de l'Eurométropole, pas d'Alain), GitHub (apicard1, apicard, alainpicard… = homonymes réels antérieurs à 2026, non exploités), recherches web, Bluesky/Pixelfed de Sandrine.
- Billet Meetup du 21/07 (photo d'Alain) : nom de membre Meetup « apicard », groupe « FRENGLISH Paris France ». Liste des participants Meetup = connexion requise → non consultée.
- **pastebin.com/u/apicard1 réévalué** : le compte a été créé le lundi 03/08/2026 04:57 CDT (11:57 heure de Paris), donc pendant la période de l'affaire. La barre latérale « crypto » était la liste des pastes publics du site, pas ceux du compte. Aucun paste public, 116 vues. → probablement le compte d'Alain ; pastes éventuels non listés. Fichier : 10_divers/pastebin_u_apicard1_20261206.html
- Source exacte du CV de Camille (P-11) : https://www.linkedin.com/posts/camille-martin-08016b425_cv-camille-martin-ats-ugcPost-7493949519575973888-0s7K/ ; l'identifiant LinkedIn date le post du 14/08/2026 08:39:56 UTC (10:39 heure de Paris), 16 min avant l'offre Mastodon.
- Test de domaines évidents (sur accord de l'enquêteur ; vérification d'existence uniquement, via RDAP AFNIC / Verisign) : alainpicard.fr/.com, alain-picard.fr/.com, apicard.fr/.com, apicard1.fr/.com, picard-traduction.fr/.com, picardtraduction.fr/.com, traduction(s)-picard.fr, apicard-traduction.fr, alainpicard-traduction.fr, picard-translation(s).com, picard-localisation.fr, apicard-translation.com → inexistants, ou enregistrés avant 2026 (alainpicard.com 2009, apicard.com 2010, apicard.fr 2024) = tiers réels, non consultés.
- Plateformes d'hébergement (wixsite, wordpress.com, github.io, carrd, canalblog, over-blog, blogspot) pour alainpicard / apicard / apicard1 : rien de lié (apicard.carrd.co = illustratrice thaïlandaise).
- Sherlock « apicard » : Crowdin (Antoine Picard), about.me (Alexandra Picard), GitLab (Alexandre Picard, 2023), pastebin.com/u/apicard (créé en 2020) = homonymes ; Gitea « Apicard » créé le 30/11/2026, vide. Rien d'exploitable.
- Bilan : site d'Alain toujours introuvable par recherche passive.

## Mise à jour 18 — 2026-12-06 : approfondissement Chloé
- Voir evidence/14_chloe/NOTES_chloe.md.
- Lieux : Temple du Donon (28/07, Lens), FAV Colmar (03–05/08, stand « L'atelier du burger », badge TECHNIQUE/ROAD 04/08), défilé ORT Strasbourg (10/08, Lens), festival FARSE Strasbourg (27–30/08).
- FAV 2026 : 31/07–09/08, ouverte 11h–1h ; 04/08 = concert de Gims (JDS).
- Remplacements d'images (04/08, 05/08) = mêmes photos en meilleure qualité → pas un indice (correction de P-36).
- « ta soeur a emmené sa voiture au garage » : décrit la démarche de la cliente (conso, usure) → lapsus probable de Camille, n'implique pas Chloé.
- Sherlock chloepicard / chloe_picard : homonymes antérieurs à 2026 ou faux positifs.
- Bilan : aucun élément ne prouve que Chloé conduit ou a pris la voiture ; seuls indices de connaissance : boost « pas de permis » + 😎 (15/08).

## Mise à jour 19 — 2026-12-06 : Alain et la voiture
- Voir evidence/15_alain/NOTES_alain.md : 13 éditions OSM datées (dont 5 en soirée, jusqu'à 23:39) dans le centre de Strasbourg, une à Mundolsheim (pharmacie, 21/07) ; pause pendant les vacances (≈ 29/07–03/08).
- 26/08 : Alain partage une séance de ciné plein air à La Wantzenau (19h, film vers 21h).
- Hypothèse H4 renforcée (sorties du soir + épouse sous somnifère + récit du somnambulisme venant de lui), mais aucune preuve qu'il prend la voiture d'Annabelle.
- Correction (remarque de l'enquêteur) : le somnambulisme d'Annabelle n'est pas rapporté par Alain seul ; Camille parle aussi de « la nightwlaker » dans #secret (P-18). Rapport, mindmap et NOTES_alain corrigés.

## Mise à jour 20 — 2026-12-06 : Jean Benoit
- Blog inchangé (sitemap au 06/12 = 3 articles). Relecture : « quand la maison est VIDE », « je connais quelqu'un dans ma rue » qui poste ses photos juste après ses sorties.
- IRC : Crayon_eclaire rejoint les 10 salons publics le 10/09 à 22:41 (auto-join), poste son blog, part 53 s plus tard. Jamais présent dans #private/#secret (septembre : seulement Cam_Code_90, driftptr, Ell1maCipher).
- Masque d'hôte partagé avec des pseudos anonymes de figurants → non exploité pour l'identification.
- Conclusion : témoin probable (« au courant »), non établi. Voir 16_jean_benoit/NOTES_jean_benoit.md.

## Mise à jour 21 — 2026-12-06 : rpicard5 = profil fabriqué
- Lens « correspondances exactes » : la photo « Au bar avec ma cousine » est la photo promo de La Mandragore (en ligne depuis 2016) ; la photo du Cosmos vient d'un article Pokaa du 17/04/2023.
- Le Cosmos a été inauguré le 2 juin 2023 (strasbourg.eu) → « Présent à l'ouverture du cinéma en juin dernier » (posté en nov. 2026) est faux.
- Se dit cousin·e d'Annabelle (née Martin) avec le nom Picard (nom du mari) : incohérent.
- Conclusion : persona fabriqué qui oriente vers un « réseau » extérieur ; auteur inconnu (mode opératoire compatible avec les faux profils avoués par Camille, non prouvé). Voir 17_rpicard5/NOTES_rpicard5.md.

## Mise à jour 22 — 2026-12-06 : asta56
- API Mastodon (06/12) : compte créé le 16/11/2026, aucun nom, aucun avatar, 0 publication mais `last_status_at` = 2026-11-24 → une publication a existé puis a été supprimée. Suit JeanBenoit, apicard1, charles_pi, camille_martin_90, chloepicard (pas Annabelle). 0 abonné.
- Wayback : captures du profil seulement à partir du 25/11/2026 (après la suppression) ; contenu non récupérable (Internet Archive par intermittence hors ligne).
- Conclusion : compte observateur, créé pendant la période où l'affaire est déjà enquêtée ; rien ne le relie à un personnage → non exploité (classé dans les impasses).

## Mise à jour 23 — 2026-12-06 : point d'entrée vers ufotopia.fr documenté
- Chemin retenu : pseudo de Camille (« Cam_90 », nom affiché Mastodon) → GitHub Cam-Code-90 → dépôt irc-ufotopia, description « IRC ufotopia.fr » (06_github/Cam-Code-90/repos.json) → ufotopia.fr ; confirmé par la bio de 3ll1maCipher (« ufotopia.fr »). La liste des forks du dépôt cité dans #private sert de confirmation ultérieure (Cam_Code_90 = Cam-Code-90).
- Rapport finalisé (v1.0).
- Correction (remarque de l'enquêteur) : le compte GitHub de Camille a été obtenu via son CV LinkedIn. L'adresse du CV, camlle.martin.90@gmail.com (faute de frappe comprise), est exactement l'adresse d'auteur des commits de Cam-Code-90 → dépôt « IRC ufotopia.fr » → ufotopia.fr. P-11, P-16, chaîne des pivots et rapport corrigés.
- Précision (enquêteur) : chemin exact = post LinkedIn du CV → profil LinkedIn de Camille → rubrique « Coordonnées » → lien GitHub Cam-Code-90. L'e-mail du CV identique à l'auteur des commits sert de confirmation. Capture attendue : 04_cv_linkedin_doyoubuzz/camille_linkedin_coordonnees.png.
