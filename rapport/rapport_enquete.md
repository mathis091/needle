---
title: "Rapport d'enquête — Utilisation non autorisée du véhicule de Mme Annabelle PICARD"
subtitle: "PI_Tech — Private Investigation Technology"
date: "Rapport final — version 1.0 — 6 décembre 2026"
lang: fr
---

> **Confidentiel — destiné à Mme Annabelle PICARD.**
> Ce rapport répond à la question posée dans votre mandat. Il s'appuie uniquement sur des sources ouvertes, toutes archivées.

# 0. Comment lire ce rapport

- **Sources.** Chaque affirmation renvoie à une preuve notée **[P-xx]**. L'annexe A donne, pour chaque preuve, l'adresse d'origine, la méthode utilisée, la date de collecte et le fichier archivé (dossier `evidence/`).
- **Niveaux de confiance.** **Établi** : source primaire vérifiable et archivée. **Probable** : plusieurs indices concordants. **Hypothèse** : piste plausible, non prouvée. **Écarté** : contredit par une source.
- **Heures.** Toutes les heures sont en heure de Paris (les sources en UTC ont été converties).
- **Navigation rapide.**

| Question | Section |
|---|---|
| Qui a utilisé la voiture ? | 1, 5.1 |
| Qui était au courant ? | 1, 5.2 |
| Comment avez-vous trouvé ces informations ? | 3, annexe A |
| Qu'avez-vous écarté ? | 5.5, 7 |
| Qu'est-ce qui reste flou ? | 6 |
| Chronologie complète | 8 |

# 1. Synthèse

Vous nous avez confié la question suivante : qui utilise votre voiture à votre insu, pourquoi, et qui est au courant [P-01].

**Ce qui est établi :**

1. **Votre frère, M. Camille MARTIN, a utilisé votre voiture à au moins deux reprises**, sans votre accord et alors que son permis de conduire est invalidé depuis le 9 décembre 2019 [P-18][P-20] :
   - le **soir du 12 août 2026**, pour photographier l'éclipse de soleil depuis un champ isolé. La première version de sa photo, publiée le lendemain puis recadrée, montre une Citroën C3 Picasso bleue [P-10] ; il l'a reconnu par écrit [P-18] ;
   - pour une sortie d'exploration urbaine (« urbex ») dans un **hôtel abandonné**, très probablement celui de la RN83 à Saint-Hippolyte (Haut-Rhin), à une soixantaine de kilomètres de votre domicile [P-18][P-22].
2. **Votre fils, M. Charles PICARD, est au courant et garde le secret.** C'est lui qui a abordé « la voiture » avec Camille, a reçu ses aveux et lui a répondu « je garde ca pour moi » [P-15][P-18].
3. Pourquoi : Camille dit avoir eu « besoin de bouger » ; ses deux sorties sont liées à ses passions (astrophotographie, urbex) [P-11][P-18].

**Ce qui n'est pas entièrement expliqué.** Camille affirme qu'il s'agit des « 2 seules et unique fois » [P-18], alors que vous décrivez des symptômes sur plusieurs mois (carburant, kilomètres, pneus) [P-01]. Deux trajets ne suffisent pas à tout expliquer : il a pu y en avoir d'autres, ou d'autres conducteurs.

**Autres éléments utiles (section 5.3) :**

- un compte « rpicard5 », qui se présente comme votre cousin, est un **profil fabriqué** créé en novembre pour vous orienter vers un faux « réseau » de voleurs extérieurs [P-30][P-42] ;
- votre voisin, M. Jean Benoit LEHMANN, surveille la rue et note les allées et venues depuis des mois : c'est le **témoin le plus probable** des déplacements de la voiture [P-27][P-28] ;
- votre mari sort souvent le soir ; rien ne montre toutefois qu'il utilise votre voiture [P-32][P-41] ;
- les éléments concernant votre fille Chloé sont faibles [P-36].

# 2. Mandat et périmètre

**Demande.** Mail du client (pièce P-01) : surconsommation de diesel « depuis quelques mois », pneus usés anormalement, kilométrage supérieur à l'usage réel, siège conducteur déréglé, radio réglée sur une station inhabituelle, voiture une fois garée ailleurs. Le garagiste n'a trouvé aucune fuite. Plusieurs personnes vivent sous votre toit ; vous souhaitez une enquête discrète, sans accuser sans preuve.

**Cadre de l'enquête.**

- Sources ouvertes uniquement : ce que les personnes ont elles-mêmes publié ou ce qui figure dans des registres publics.
- Aucun contact avec les personnes concernées ni avec des tiers.
- Aucune connexion à un compte qui ne nous appartient pas, aucune attaque, aucun contournement de protection.
- Point de départ fourni : votre compte Mastodon indiqué dans votre signature [P-01][P-02].

# 3. Méthodologie

Nous avons suivi le **cycle du renseignement** : orientation, collecte, traitement, analyse, diffusion.

## 3.1 Orientation : questions et hypothèses de départ

| Hypothèse de départ | Ce qui permettrait de la confirmer ou de l'écarter |
|---|---|
| Panne ou fuite | Avis du garagiste (déjà fait par vous) |
| Vol de carburant par des inconnus | N'expliquerait pas km, pneus, siège, radio, position |
| Usage par un proche du foyer | Traces publiques de déplacements, de photos, de propos |
| Déplacements pendant un épisode de somnambulisme | Éléments médicaux publiés, témoignages |

## 3.2 Collecte

Toutes les pièces ont été **archivées au moment de leur consultation** (fichier brut, et capture d'écran quand c'est utile), avec leur adresse d'origine et la date de collecte (annexe A). Les principales techniques :

| Technique | À quoi elle a servi | Preuves |
|---|---|---|
| Interface publique de Mastodon (profils, publications, abonnés, abonnements) | Cartographier le foyer et l'entourage | P-02 à P-09 |
| **Historique des modifications** d'une publication Mastodon | Retrouver l'image d'origine d'un post recadré | P-10, P-36 |
| Wayback Machine (archives du web) | Rechercher des publications supprimées et des versions anciennes de pages | P-23 |
| OpenStreetMap (historique public des contributions) | Lieux et heures des sorties | P-32 |
| Recherche d'image inversée (Google Lens) | Identifier un modèle de voiture, des lieux | P-09, P-10, P-33 |
| Journaux publics de certificats (crt.sh) | Trouver le service de discussion du site ufotopia.fr | P-14 |
| GitHub (profils, historique public des dépôts) | Relier des pseudonymes à des personnes | P-16, P-17, P-19, P-21 |
| Lecture seule d'un serveur de discussion IRC | Conversations entre Camille et Charles | P-15, P-18, P-29 |
| Sherlock (recherche d'un pseudonyme sur ≈ 400 sites) | Trouver d'autres comptes, avec vérification manuelle | P-39 |
| Analyse vidéo et audio (ffmpeg, comparaison image par image) | Vérifier un prétendu « message caché » | P-37 |

## 3.3 Traitement et analyse

- **Rattachement d'un compte à une personne :** uniquement avec au moins deux éléments indépendants (nom, mention par un proche, adresse e-mail, chemin de fichier, propos qu'elle seule peut tenir). Exemple : le pseudonyme « driftptr » est rattaché à Charles par un chemin de fichier `/Users/charles.picard/…` dans son code public **et** par ses propos (« ma mère », « tu vis avec maman ») [P-19].
- **Recoupement horaire :** toutes les heures sont converties en heure de Paris pour comparer posts, contributions et conversations.
- **Confrontation des déclarations :** par exemple, CV de Camille (« Permis B ») face à votre publication (« pas titulaire du permis ») et à la lettre officielle de retrait de permis [P-06][P-11][P-20].

## 3.4 Le fil principal, étape par étape

1. Votre signature mène à votre compte Mastodon, dont les abonnés donnent la famille et l'entourage [P-01][P-02].
2. Le 14 août, vous écrivez que votre frère « n'est pas titulaire du permis » [P-06].
3. Sa publication sur l'éclipse a été modifiée 5 fois : la **première version** montre une Citroën C3 Picasso bleue, retirée ensuite par recadrage [P-10].
4. Son offre d'emploi renvoie à LinkedIn, où son CV affiche « Permis B » [P-11].
5. Le CV est publié sur son profil LinkedIn, dont la rubrique « Coordonnées » renvoie vers son compte GitHub **Cam-Code-90** ; l'adresse e-mail du CV (camlle.martin.90@gmail.com, faute de frappe comprise) est d'ailleurs celle qui signe les contributions de ce compte. Son dépôt s'intitule « IRC ufotopia.fr » [P-11][P-16]. Le site **ufotopia.fr**, sur le thème des OVNI comme son profil (« #UFO »), est aussi cité dans la bio de son faux profil `3ll1maCipher` [P-21].
6. Le code public du site contient en clair une commande pour rejoindre un salon de discussion [P-13] ; les journaux publics de certificats révèlent le serveur **irc.ufotopia.fr** [P-14].
7. Dans le salon `#private`, « Cam_Code_90 » (Camille) et « driftptr » (Charles) évoquent « la voiture » et changent de salon [P-15].
8. L'historique public du dépôt GitHub de Camille contient, par erreur, le mot de passe du second salon `#secret` [P-17].
9. Dans `#secret`, Camille avoue l'usage de la voiture et Charles partage la lettre de retrait de permis [P-18][P-20].

## 3.5 Limites et choix déontologiques

- **Salon `#secret` (cas limite).** Son mot de passe n'a pas été deviné ni forcé : il avait été publié par erreur dans un dépôt public. L'accès a été fait en **lecture seule**, sans aucun message envoyé, sur décision explicite de l'enquêteur responsable [P-17][P-18].
- **Non fait volontairement :** page de connexion d'administration du site (non touchée), recherche de noms cachés sur le site (« fuzzing »), devinette d'identifiants de documents, contournement d'un captcha, exploitation d'homonymes réels.
- **Limites :** les métadonnées des photos (EXIF) sont supprimées par Mastodon ; aucune source ne donne la plaque d'immatriculation ; certaines pistes restent ouvertes (section 6).

# 4. Le foyer et l'entourage

| Personne | Lien avec vous | Comptes identifiés | Preuves |
|---|---|---|---|
| Alain PICARD | Mari, traducteur technique freelance | Mastodon `apicard1`, OpenStreetMap `apicard1`, Pastebin `apicard1` (probable) | P-03, P-32, P-40 |
| Charles PICARD | Fils, développeur et étudiant ; n'habite plus au foyer | Mastodon `charles_pi`, GitHub et IRC `driftptr`, CV DoYouBuzz | P-04, P-19, P-23 |
| Chloé PICARD | Fille, étudiante en mode | Mastodon `chloepicard` | P-05, P-36 |
| Camille MARTIN | Frère, 36 ans, vit chez vous, sans emploi | Mastodon `camille_martin_90`, LinkedIn, GitHub `Cam-Code-90`, IRC `Cam_Code_90` et `Ell1maCipher`, faux profil `3ll1maCipher`, site ufotopia.fr | P-06, P-11, P-15, P-16, P-18, P-21 |
| Jean Benoit LEHMANN | Voisin | Mastodon `JeanBenoit`, blog « Crayon Éclairé », IRC `Crayon_eclaire` | P-07, P-28, P-29 |
| « rpicard5 » | Se présente comme votre cousin·e ; profil fabriqué, identité réelle inconnue | Mastodon `rpicard5` (créé le 23/11/2026) | P-09, P-42 |

# 5. Constatations

## 5.1 Camille MARTIN a conduit votre voiture — *Établi*

**Le 12 août 2026 (éclipse).**

- Le 13 août à 11:31, Camille publie « Petit spot caché pour l'éclipse, il n'y avait personne ». La première version de l'image montre une **Citroën C3 Picasso bleue** garée en bord de champ [P-10].
- Le 14 août, il publie une offre d'emploi à 10:55, **recadre la photo pour faire disparaître la voiture à 11:07**, puis vous écrivez à 11:17 qu'il « n'est pas titulaire du permis » [P-06][P-10].
- Le 9 septembre, il l'avoue à Charles : « tu te souviens l'éclipse du 12 aout ? […] c'est moi qui l'avait prise à ce moment la... ». Charles indique que vous aviez « faillit allez chez les keufs parce que la caisse était plus la » et que vous en aviez besoin ce soir-là [P-18].

![Première version de la photo de l'éclipse (13/08/2026), avant recadrage — [P-10]](../evidence/01_mastodon/media/camille_eclipse_v1_C3.png){width=70%}

**L'hôtel abandonné (« haunted hotel »).**

- Camille dit être retourné à l'« haunted hotel » où il a « taggé [son] invader » ; à la question « t'y es allé en bus ? », il répond « pas vraiment / tu sais très bien » [P-18].
- Le lieu correspond très probablement à l'hôtel abandonné de la RN83 à Saint-Hippolyte : une photo publique de ce lieu montre un « space invader » peint dans une fenêtre [P-22]. *Probable* : l'auteur du dessin n'est pas prouvé, et la date du trajet est inconnue.

**Il n'a pas le droit de conduire.**

- Lettre officielle « 48SI » : le permis de M. MARTIN Camille, né le 09/03/1990, n'a plus de points et il n'a « plus le droit de conduire un véhicule » depuis le 09/12/2019 [P-20].
- Son CV public indique pourtant « Permis B » [P-11].

**Il a cherché à dissimuler.**

- Recadrage de la photo de l'éclipse [P-10].
- Faux profils de « pirate » (`3ll1maCipher`, créé le jour même de l'éclipse) qu'il a lui-même créés pour faire croire qu'on attaquait ses comptes [P-12][P-18][P-21].

## 5.2 Charles PICARD est au courant et le couvre — *Établi*

- Le 9 septembre, c'est Charles qui lance le sujet : « tu vis avec maman tu connais la situation » puis « la voiture on en parle ? » [P-15].
- Il reçoit les aveux, partage à Camille la lettre de retrait de permis (« tu veux un petit souvenir ? ») et conclut « je garde ca pour moi […] fait juste gaffe » [P-18][P-20].
- Il connaît aussi votre traitement (« son traitement était hardcore ») [P-18].
- Élément annexe : le « stage » d'été annoncé publiquement par Charles était en réalité une mission freelance (dossier de travail « freelance-july2026 », aucun stage d'été sur son CV) [P-19][P-23].

## 5.3 Autres personnes et éléments

Ces éléments n'ont pas le même niveau de preuve que les sections 5.1 et 5.2 ; le niveau de confiance est indiqué pour chacun.

| Personne | Éléments | Niveau / ce qui manque |
|---|---|---|
| Alain PICARD | Sorties répétées le soir dans le centre de Strasbourg, parfois après 23h [P-32][P-41] ; le 26/08, il partage une séance de cinéma en plein air à La Wantzenau en soirée [P-41] ; le 3 septembre, il annonce un Meetup mais publie des photos prises dans un autre restaurant [P-33] | *Hypothèse* : aucune preuve qu'il utilise votre voiture (ni photo du véhicule, ni aveu) |
| Chloé PICARD | Le 15/08, elle relaie votre post « pas de permis » puis répond « 😎 » sous la photo de l'éclipse de Camille [P-36] ; elle se déplace loin du domicile (Donon le 28/07, Foire aux Vins de Colmar du 3 au 5 août, foire ouverte jusqu'à 1h) sans que son moyen de transport soit visible [P-36] | *Indice faible* : aucune preuve qu'elle conduise ni qu'elle sache |
| Jean Benoit LEHMANN | Surveille la rue et dit « je note TOUT depuis des mois » [P-27] ; a eu accès à la maison pendant vos vacances [P-07] ; connaît le serveur de discussion de Camille, sans apparaître dans ses salons privés [P-29] ; vise sur son blog « quelqu'un dans ma rue » [P-28] | *Probable* : témoin des allées et venues ; ce qu'il sait exactement n'est pas public |
| « rpicard5 » | Compte apparu le 23/11 qui oriente vers un « réseau » de voleurs extérieur à l'aide d'un article hors sujet [P-30]. C'est un **profil fabriqué** : ses deux photos sont reprises du web (photo promotionnelle d'un bar, photo d'un article de 2023), il affirme avoir assisté à l'ouverture d'un cinéma « en juin dernier » alors qu'elle date de juin 2023, et il se dit votre cousin sous le nom de votre mari [P-42] | *Établi* (profil fabriqué) ; auteur inconnu |

## 5.4 Votre traitement et le somnambulisme — *Hypothèse*

Vous avez publié un nouveau traitement le 7 août (somnifère et antidépresseur), des épisodes de fatigue et une crise de somnambulisme rapportée par votre mari [P-25][P-26] ; votre frère y fait aussi allusion de son côté (« la nightwlaker ») [P-18]. Cela pourrait expliquer de petits changements (siège, radio), mais **pas des centaines de kilomètres**. Aucune source ne montre que vous avez conduit pendant un épisode.

## 5.5 Hypothèses écartées — *Écarté*

- **Panne ou fuite :** écartée par votre garagiste [P-01].
- **Vol de carburant par un réseau extérieur :** n'explique ni les kilomètres, ni l'usure des pneus, ni le siège, la radio ou la voiture déplacée [P-01]. L'article partagé par « rpicard5 » concerne en réalité une bande de voleurs de **métaux** en Haute-Savoie [P-30], et ce compte est un profil fabriqué [P-42].

# 6. Ce qui reste flou

- **« 2 fois » contre « plusieurs mois ».** Les deux trajets avoués ne suffisent pas à expliquer la surconsommation que vous décrivez [P-01][P-18].
- **Le garage.** Camille dit à Charles que « ta soeur a emmené sa voiture au garage », « à cause de la conso d'essence, usage prématuré » [P-18]. Cette description correspond à votre propre démarche [P-01] : il s'agit très probablement d'un lapsus de Camille (sa sœur, c'est-à-dire vous), et non d'une implication de Chloé [P-36].
- **Le « post insta »** évoqué par Charles n'a pas été retrouvé [P-18].
- **Le « pastebin » et la vidéo « avec un message caché »** annoncés par Camille : la vidéo est une copie exacte d'une vidéo publique de 2015, sans ajout ; aucun pastebin n'a été trouvé [P-37][P-38].
- **Qui se cache derrière « rpicard5 »** : le profil est fabriqué, mais rien ne permet de relier ce compte à une personne précise [P-42].

# 7. Pistes explorées sans résultat

| Piste | Résultat |
|---|---|
| Métadonnées des photos (EXIF) | Supprimées par la plateforme |
| Recherche de pseudonymes (Sherlock) | Uniquement des faux positifs ou des homonymes réels [P-39] |
| Instagram (pages publiques) | Comptes introuvables ou homonymes |
| Sous-domaines de ufotopia.fr | ≈ 40 pages leurres identiques [P-14] |
| Vidéo du lien .onion | Identique à l'original de 2015 [P-37] |
| « pastebin » de Camille | Introuvable [P-38] |
| Lieu exact de la photo de l'éclipse | Aucun repère identifiable dans le paysage |

# 8. Chronologie

| Date (heure de Paris) | Événement | Preuve |
|---|---|---|
| 09/12/2019 | Permis de Camille invalidé | P-20 |
| 21/07/2026 | Jean Benoit propose de garder vos plantes pendant les vacances | P-07 |
| 28/07/2026 | Chloé au Temple du Donon | P-36 |
| 03–05/08/2026 | Chloé travaille à la Foire aux Vins (Colmar) | P-36 |
| 04/08/2026 | Retour de vacances | P-02 |
| 07/08/2026 | Vous publiez votre nouveau traitement | P-25 |
| 12/08/2026 (soir) | **Camille prend la voiture pour l'éclipse** ; vous envisagez de porter plainte | P-10, P-18 |
| 14/08/2026 10:55–11:17 | Offre d'emploi de Camille → recadrage de la photo → votre post « pas de permis » | P-06, P-10 |
| 15/08/2026 | Chloé relaie ce post et réagit à la photo de l'éclipse | P-36 |
| 26/08/2026 | Alain partage une séance de cinéma en plein air à La Wantzenau (soir) | P-41 |
| 31/08/2026 | Crise de somnambulisme rapportée par Alain | P-26 |
| 03/09/2026 | Alain annonce un Meetup, photos prises ailleurs | P-33 |
| 05/09/2026 | Vous soupçonnez un vol de carburant | P-27 |
| 07/09/2026 | Jean Benoit : « je note TOUT depuis des mois » | P-27 |
| 09/09/2026 23:19 | Charles : « la voiture on en parle ? » | P-15 |
| 09–10/09/2026 | **Aveux de Camille à Charles** (éclipse, hôtel abandonné) | P-18 |
| 10/09/2026 22:41 | Jean Benoit publie son blog sur le serveur de Camille | P-29 |
| 23/11/2026 | « rpicard5 » apparaît et évoque un réseau de voleurs | P-30 |

# 9. Recommandations

- **Sécuriser les clés** du véhicule (sur vous ou dans un endroit fermé) et vérifier si un double circule dans la maison.
- **Relever le kilométrage** chaque soir pendant quelques semaines : cela permettra de dater d'éventuels nouveaux usages.
- **Parler à Camille.** Il conduit sans permis valide depuis 2019 [P-20] : en cas d'accident avec votre voiture, votre assurance et votre responsabilité seraient en jeu.
- **Ne pas tenir compte du « réseau de voleurs »** évoqué par « rpicard5 » : l'article est hors sujet et le compte est fabriqué [P-30][P-42].
- Votre voisin note les allées et venues de la rue [P-27] : s'il accepte de vous les communiquer, ses notes pourraient confirmer ou écarter d'autres usages de la voiture.
- Votre traitement et vos épisodes de somnambulisme relèvent de votre médecin ; si vous le souhaitez, signalez-lui qu'ils sont décrits par vos proches [P-25][P-26].

# Annexe A — Registre des preuves

Chaque preuve est archivée dans le dossier `evidence/` du dossier d'enquête. Les identifiants P-xx sont communs avec la mindmap du dossier ; les quelques pièces sans rapport avec la question du véhicule n'apparaissent pas dans ce rapport, d'où des numéros manquants.


### P-01 — Mail de mandat de la cliente

- **Ce que la source montre :** Surconsommation de diesel depuis plusieurs mois, pneus usés, kilométrage anormal, siège conducteur déréglé, radio sur une autre station, voiture garée ailleurs. Le garagiste n'a trouvé aucune fuite. Plusieurs personnes vivent sous le même toit.
- **Fiabilité :** Déclaratif (source primaire) · **Date des faits :** — · **Collecte :** 2026-12-01
- **Source :** Courriel de Mme Annabelle PICARD au cabinet PI_Tech (fourni avec le mandat)
- **Méthode :** Lecture du mandat ; extraction des symptômes et du point de départ (signature : https://mastodon.social/@annabelle_67).
- **Fichiers :** `evidence/00_mandat/mail_client.png`

### P-02 — Compte Mastodon de la cliente (point de départ)

- **Ce que la source montre :** Compte créé le 25/06/2026, bio « J'aime ma famille et les beaux arts ». Ses abonnés et abonnements donnent la famille et l'entourage (apicard1, charles_pi, chloepicard, camille_martin_90, JeanBenoit, rpicard5, asta56…).
- **Fiabilité :** Établi · **Date des faits :** 2026-06-25 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67` ; `https://mastodon.social/api/v1/accounts/lookup?acct=annabelle_67`
- **Méthode :** API publique Mastodon sans connexion : lookup, statuses, followers, following, puis /statuses/:id/history pour chaque post édité.
- **Fichiers :** `evidence/01_mastodon/annabelle_67.json` ; `evidence/01_mastodon/mastodon_export_lisible.md` ; `evidence/10_divers/script_dump_mastodon.py`

### P-03 — Alain Picard est le mari de la cliente

- **Ce que la source montre :** « En rando avec mon mari » (25/06) ; « Mon très cher mari @apicard1 » (31/08). Bio d'apicard1 : traducteur technique FR/EN, freelance.
- **Fiabilité :** Établi · **Date des faits :** 2026-06-25 / 2026-08-31 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67/116811193416751820` ; `https://mastodon.social/@annabelle_67/117191363673219156` ; `https://mastodon.social/@apicard1`
- **Méthode :** Lecture des posts et des mentions.
- **Fichiers :** `evidence/01_mastodon/annabelle_67.json` ; `evidence/01_mastodon/apicard1.json`

### P-04 — Charles Picard est le fils du couple

- **Ce que la source montre :** Bio « Dev & étudiant » ; Chloé lui répond « Bravo frangin ❤️ » (28/07). Dans #secret, Charles (driftptr) parle d'Annabelle comme de « ma mère ».
- **Fiabilité :** Établi · **Date des faits :** 2026-07-28 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@charles_pi` ; `https://mastodon.social/@chloepicard/116996736332616767` ; `https://www.doyoubuzz.com/picard-charles`
- **Méthode :** Lecture des réponses entre comptes ; recoupement avec P-18 (driftptr = Charles parle de « ma mère »).
- **Fichiers :** `evidence/01_mastodon/charles_pi.json` ; `evidence/01_mastodon/chloepicard.json`

### P-05 — Chloé Picard est la fille du couple

- **Ce que la source montre :** Étudiante en mode (cursus « Mode » en septembre 2026). Annabelle : « Tellement fière de toi ». Chloé répond « Ouiiiiii » à « Bientôt les vacances avec ma famille ».
- **Fiabilité :** Établi · **Date des faits :** 2026-08-10 / 2026-08-13 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@chloepicard/117071647799091914` ; `https://mastodon.social/@annabelle_67/117090102354326963` ; `https://mastodon.social/@chloepicard/116996930500565189`
- **Méthode :** Lecture des posts et réponses.
- **Fichiers :** `evidence/01_mastodon/chloepicard.json`

### P-06 — Camille Martin est le frère de la cliente et n'a pas le permis

- **Ce que la source montre :** 14/08 11:17 (Paris) : Annabelle relaie l'offre d'emploi de Camille : « Mon frère est actuellement en recherche d'emploi […] À noter qu'il n'est pas titulaire du permis de conduire. »
- **Fiabilité :** Établi · **Date des faits :** 2026-08-14 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67/117093110551078546` ; `https://mastodon.social/@camille_martin_90/117093023570288092`
- **Méthode :** Lecture d'un post citant (quote) l'offre d'emploi de Camille.
- **Fichiers :** `evidence/01_mastodon/annabelle_67.json` ; `evidence/01_mastodon/camille_martin_90.json`

### P-07 — Jean Benoit, voisin, garde les plantes pendant les vacances

- **Ce que la source montre :** « je viens garder vos plantes ? » / « Mais avec plaisirs !! » / « c'est toujours un plaisir de rendre service a ses voisins » : il a accès à la maison pendant les vacances de la famille (retour le 04/08).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-21 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67/116959339699638394` ; `https://mastodon.social/@JeanBenoit/116959375636488211` ; `https://mastodon.social/@JeanBenoit/116959651017314108`
- **Méthode :** Lecture du fil de réponses.
- **Fichiers :** `evidence/01_mastodon/JeanBenoit.json`

### P-09 — rpicard5 : compte tardif qui se dit cousin·e

- **Ce que la source montre :** Compte créé le 23/11/2026, 5 posts le même jour en 11 minutes. « Au bar avec ma cousine !! @annabelle_67 ». Lens : bar = La Mandragore (1 rue de la Grange, Strasbourg) ; cinéma = Le Cosmos (ex-Odyssée), Strasbourg.
- **Fiabilité :** Établi (faits) / identité inconnue · **Date des faits :** 2026-11-23 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@rpicard5` ; `https://mastodon.social/@rpicard5/117665257039451325` ; `https://mastodon.social/@rpicard5/117665266356584363`
- **Méthode :** API Mastodon ; Google Lens sur les 2 photos.
- **Fichiers :** `evidence/01_mastodon/rpicard5.json` ; `evidence/01_mastodon/media/rpicard5/2026-11-23_117665257039451325_09bc316fde5817b4.png` ; `evidence/01_mastodon/media/rpicard5/2026-11-23_117665266356584363_ef04d23f9fd2a839.png`

### P-10 — Post de l'éclipse : la v1 montre une Citroën C3 Picasso

- **Ce que la source montre :** « Petit spot caché pour l'éclipse, il n'y avait personne » (#EclipseEnSolo). 6 versions : v1 (13/08 11:31) contient une C3 Picasso bleue presque entière en bord de champ ; v3/v4 (14/08 10:14) recadrage ; v5 (14/08 11:07) voiture presque coupée. Le recadrage a lieu 12 min après son offre d'emploi et 10 min avant le post d'Annabelle « pas titulaire du permis ».
- **Fiabilité :** Établi · **Date des faits :** 2026-08-12 (soir) / posté le 2026-08-13 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@camille_martin_90/117087499927713454` ; `https://mastodon.social/api/v1/statuses/117087499927713454/history` ; `https://files.mastodon.social/media_attachments/files/117/087/489/669/665/211/original/b0ba8d736f2fe89c.png` ; `https://lens.google.com/uploadbyurl?url=(URL de l image v1)`
- **Méthode :** Historique des modifications Mastodon (/api/v1/statuses/:id/history) ; téléchargement de chaque version des médias ; Google Lens pour le modèle.
- **Fichiers :** `evidence/01_mastodon/media/camille_martin_90/EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png` ; `evidence/01_mastodon/media/camille_eclipse_v1_C3.png` ; `evidence/01_mastodon/camille_eclipse_v1_zoom_C3.png` ; `evidence/01_mastodon/camille_martin_90.json`

### P-11 — CV « ATS » de Camille : « Permis B »

- **Ce que la source montre :** « Mundolsheim, Bas-Rhin | 36 ans | Permis B | camlle.martin.90@gmail.com | LinkedIn » (adresse avec une faute de frappe, « camlle ») ; loisirs : astronomie, astrophotographie. Contredit P-06 et P-20. L'identifiant du post (ugcPost 7493949519575973888) le date du 14/08/2026 à 10:39, 16 min avant l'offre Mastodon.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-14 10:39 · **Collecte :** 2026-12-02
- **Source :** `https://www.linkedin.com/posts/camille-martin-08016b425_cv-camille-martin-ats-ugcPost-7493949519575973888-0s7K/` ; `https://lnkd.in/p/e6ERDDuQ (lien de l'offre Mastodon du 14/08)`
- **Méthode :** Navigation publique LinkedIn sans compte ; récupération des pages du document (images publiques 1920 px) et assemblage en PDF (img2pdf) ; datation par l'identifiant LinkedIn (41 premiers bits = horodatage en ms).
- **Fichiers :** `evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_LinkedIn.pdf` ; `evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page1.png` ; `evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page2.png` ; `evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1.jpg`

### P-12 — LinkedIn : Camille se plaint de tentatives de connexion

- **Ce que la source montre :** « Ca justifie les tentatives intempestives de connexion sur mes réseaux ! j'ai des demandes de reset de mot de passe toutes les semaines. » À relire avec P-18 : c'est lui qui simule ces attaques.
- **Fiabilité :** Établi · **Date des faits :** ≈ 2026-10 · **Collecte :** 2026-12-02
- **Source :** Profil LinkedIn public de Camille Martin (Mundolsheim), partage d'il y a ≈ 2 mois
- **Méthode :** Navigation publique, capture d'écran.
- **Fichiers :** `evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1_bas.jpg` ; `evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p2.jpg`

### P-13 — ufotopia.fr : clé du salon #private en clair dans script.js

- **Ce que la source montre :** Dernière ligne de script.js : « // /join #private Th3yAr3Watch1ngUs ». Le terminal du site contient un piège anti-fuzzing (chemins /f/u/z/z/i/n/g/… = « fuzzing are forbidden »), non suivi.
- **Fiabilité :** Établi · **Date des faits :** — · **Collecte :** 2026-12-02
- **Source :** `https://ufotopia.fr/` ; `https://ufotopia.fr/script.js`
- **Méthode :** Lecture du code source et des seules ressources chargées par la page (aucun chemin deviné).
- **Fichiers :** `evidence/05_ufotopia/ufotopia_.body` ; `evidence/05_ufotopia/ufotopia_script.js.body` ; `evidence/05_ufotopia/ufotopia_script.js.headers`

### P-14 — crt.sh : l'hôte irc.ufotopia.fr

- **Ce que la source montre :** 70 hôtes certifiés, ≈ 40 renvoient la même page leurre « UNREGISTERED NODE ». irc.ufotopia.fr = client web gamja → wss://irc.ufotopia.fr/webirc. Domaine enregistré le 21/08/2026 (RDAP, titulaire anonymisé). admin.ufotopia.fr (page de connexion) : non exploré.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-23 (certificat) · **Collecte :** 2026-12-02
- **Source :** `https://crt.sh/?q=ufotopia.fr` ; `https://irc.ufotopia.fr/`
- **Méthode :** Transparence des certificats (source passive publique) puis une seule requête GET par hôte listé, aucun nom deviné.
- **Fichiers :** `evidence/05_ufotopia/crtsh_ufotopia.json` ; `evidence/05_ufotopia/liste_hotes_crtsh.txt` ; `evidence/05_ufotopia/test_sous_domaines.txt` ; `evidence/05_ufotopia/irc_index.html` ; `evidence/05_ufotopia/irc_config.json` ; `evidence/05_ufotopia/leurre_underground.html` ; `evidence/05_ufotopia/rdap_ufotopia.json`

### P-15 — IRC #private (09/09) : Cam_Code_90 = Camille, « la voiture on en parle ? »

- **Ce que la source montre :** Cam_Code_90 administre le serveur (« la derniere maj que j'ai du faire sur le serveur ») et a « refait [son] CV en mode ATS » → Camille. driftptr : « tu vis avec maman tu connais la situation » / « la voiture on en parle ? ». Camille propose de changer de salon.
- **Fiabilité :** Établi · **Date des faits :** 2026-09-09 23:19–23:52 · **Collecte :** 2026-12-02 / 2026-12-03
- **Source :** `https://irc.ufotopia.fr/ (salon #private, clé publique P-13)`
- **Méthode :** Client IRC web puis client websocket en lecture seule (IRCv3 CHATHISTORY) ; aucun message envoyé.
- **Fichiers :** `evidence/07_irc/irc_private_2026-09-09.txt` ; `evidence/07_irc/irc_dump_brut_tous_salons.txt` ; `evidence/07_irc/irc_connexion_ufotopia_capture.jpg`

### P-16 — GitHub Cam-Code-90 : dépôt « IRC ufotopia.fr »

- **Ce que la source montre :** Lien affiché dans les coordonnées du profil LinkedIn de Camille. Compte créé le 22/07/2026. Son seul dépôt original, irc-ufotopia (créé le 07/09), a pour description « IRC ufotopia.fr » : c'est ce dépôt qui mène au site ufotopia.fr. Auteur des commits : camlle.martin.90@gmail.com, exactement l'adresse (avec la même faute de frappe) du CV LinkedIn de Camille (P-11). Abonnés : driftptr et 3ll1maCipher, dont la bio pointe aussi vers ufotopia.fr (P-21). Confirmation ultérieure : le dépôt cité par Cam_Code_90 dans #private (« je l'ai fork ») a bien un fork par Cam-Code-90 le soir même (09/09, 22:13).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-22 (compte) / 2026-09-07 (dépôt) · **Collecte :** 2026-12-02
- **Source :** `https://www.linkedin.com/in/camille-martin-08016b425/ (rubrique « Coordonnées »)` ; `https://github.com/Cam-Code-90` ; `https://github.com/Cam-Code-90/irc-ufotopia` ; `https://github.com/darama22/Malware-Research-Hub/forks`
- **Méthode :** Post LinkedIn du CV → profil LinkedIn de Camille → rubrique « Coordonnées », qui affiche le lien vers GitHub Cam-Code-90 ; puis API GitHub publique (profil, dépôts, abonnés) et clone complet du dépôt (git bundle). Confirmation : l'adresse d'auteur des commits est celle du CV, faute de frappe comprise.
- **Fichiers :** `evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_coordonnees.png` ; `evidence/06_github/Cam-Code-90/profil.json` ; `evidence/06_github/Cam-Code-90/repos.json` ; `evidence/06_github/Cam-Code-90/followers.json` ; `evidence/06_github/Cam-Code-90/irc-ufotopia_gitlog.txt` ; `evidence/06_github/Cam-Code-90/irc-ufotopia.bundle` ; `evidence/06_github/forks_Malware-Research-Hub.json`

### P-17 — Commit d62f0e2 : la clé de #secret a fuité dans un .env

- **Ce que la source montre :** « add temporary environment configuration » ajoute IRC_CHANNEL=#secret et IRC_CHANNEL_PASSWORD=T3llN0on3 ; le commit suivant supprime le fichier, mais l'historique public le conserve.
- **Fiabilité :** Établi · **Date des faits :** 2026-09 · **Collecte :** 2026-12-02
- **Source :** `https://github.com/Cam-Code-90/irc-ufotopia/commit/d62f0e2` ; `https://github.com/Cam-Code-90/irc-ufotopia/commit/7d0a7c4`
- **Méthode :** Lecture de l'historique git public (git log -p).
- **Fichiers :** `evidence/06_github/Cam-Code-90/commit_d62f0e2_env_fuite.txt` ; `evidence/06_github/Cam-Code-90/commit_7d0a7c4_env_supprime.txt`

### P-18 — ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles

- **Ce que la source montre :** Ell1maCipher = Camille (« c'est toi cam ? » / « yep »). Aveu 1 : la voiture le 12/08 (« c'est moi qui l'avait prise à ce moment la »), alors qu'Annabelle a failli porter plainte. Aveu 2 : retour au « haunted hotel » sans bus (« tu sais très bien »). « promis c'est les 2 seules et unique fois ». Charles : « je garde ca pour moi ». Camille a créé de faux profils qui « essayaient de hacker » son compte. Indices : lien OneDrive (P-20), .onion (P-37), « pastebin », « ta soeur a emmené sa voiture au garage ».
- **Fiabilité :** Établi (cas limite d'accès, voir Méthodologie) · **Date des faits :** 2026-09-09 23:52 → 2026-09-10 00:29 · **Collecte :** 2026-12-02 / 2026-12-03
- **Source :** `https://irc.ufotopia.fr/ (salon #secret, clé issue de P-17)`
- **Méthode :** Lecture seule de l'historique, accès décidé par l'enquêteur (clé publiée par négligence dans un dépôt public) ; aucun message envoyé.
- **Fichiers :** `evidence/07_irc/irc_secret_2026-09-09.txt` ; `evidence/07_irc/irc_dump_brut_tous_salons.txt` ; `evidence/07_irc/irc_tous_salons_trie.txt`

### P-19 — driftptr = Charles Picard

- **Ce que la source montre :** dev-tools/sync_paths.py : DEFAULT_PROJECT_ROOT = "/Users/charles.picard/Documents/dev/freelance-july2026". Commits driftptr@proton.me. Sur l'IRC, driftptr appelle Annabelle « ma mère » et dit à Camille « tu vis avec maman ».
- **Fiabilité :** Établi · **Date des faits :** 2026-07 / 2026-09 · **Collecte :** 2026-12-02
- **Source :** `https://github.com/driftptr` ; `https://github.com/driftptr/dev-tools` ; `https://mastodon.social/@charles_pi/116993888437117399`
- **Méthode :** Clone du dépôt public, lecture du code ; recoupement avec les propos IRC.
- **Fichiers :** `evidence/06_github/driftptr/dev-tools_sync_paths.py` ; `evidence/06_github/driftptr/dev-tools_gitlog.txt` ; `evidence/06_github/driftptr/profil.json` ; `evidence/06_github/driftptr/dev-tools.bundle`

### P-20 — Lettre 48SI : permis de Camille invalidé depuis 2019

- **Ce que la source montre :** Lettre 48SI du Ministère de l'Intérieur : M. MARTIN Camille, né le 09/03/1990, solde de points nul, « vous n'avez plus le droit de conduire un véhicule » depuis le 09/12/2019. Infractions dans tout le Bas-Rhin et le Haut-Rhin (dont Sélestat).
- **Fiabilité :** Établi · **Date des faits :** 2019-12-09 (invalidation) · **Collecte :** 2026-12-02
- **Source :** `https://1drv.ms/i/c/626C3FF1009CCB7C/IQC6Mlnra69KRZpkU95Wwnp2AWQP6P6vS8cgaBg0Sdjvazc?e=5fDrAe (lien public partagé par driftptr dans #secret)`
- **Méthode :** Ouverture du lien de partage public, téléchargement, conversion PDF.
- **Fichiers :** `evidence/08_permis/retrait_permis.jpeg` ; `evidence/08_permis/retrait_permis_camille.pdf` ; `evidence/08_permis/retrait_permis_capture_onedrive.jpg`

### P-21 — 3ll1maCipher : le faux « pirate », relié à ufotopia.fr

- **Ce que la source montre :** Nom « PWN-KM1-404 », bio « Sometimes, the most dangerous lie is wearing a face that was never yours / ufotopia.fr ». Créé le 12/08/2026, jour de l'éclipse. Suit Cam-Code-90 et est suivi par lui.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-12 (création) · **Collecte :** 2026-12-02
- **Source :** `https://github.com/3ll1maCipher`
- **Méthode :** API GitHub publique.
- **Fichiers :** `evidence/06_github/3ll1maCipher/profil.json` ; `evidence/06_github/3ll1maCipher/followers.json`

### P-22 — « Haunted hotel » : hôtel abandonné de Saint-Hippolyte (RN83)

- **Ce que la source montre :** Fiche « Hôtel abandonné » (catégorie Maison hantée), 1 chemin de la Werb, 68590 Saint-Hippolyte, ≈ 60 km de Mundolsheim. La photo n°3 montre un « space invader » peint dans une fenêtre, ce qui correspond à « la ou j'ai taggé mon invader, ca se voit sur les photos référencées ». Auteur du tag non prouvé.
- **Fiabilité :** Probable · **Date des faits :** date du trajet inconnue (avant le 09/09) · **Collecte :** 2026-12-02
- **Source :** `https://www.google.com/maps/place/H%C3%B4tel+abandonn%C3%A9/@48.2195547,7.4046588,17z` ; `https://www.jds.fr/actu/l-hotel-hante-de-la-rn-83-112032_A`
- **Méthode :** Recherche du lieu urbex « hanté » en Alsace ; photos publiques de la fiche Google Maps.
- **Fichiers :** `evidence/12_haunted_hotel/SOURCE.txt` ; `evidence/12_haunted_hotel/gmaps_photo_3_INVADER_fenetre.jpg`

### P-23 — Charles : « stage » d'été en réalité freelance

- **Ce que la source montre :** Posts « content d'avoir trouvé un stage pour cet été » et « prêt à commencer demain » ; le CV ne mentionne qu'un stage Sogeti (janvier 2026) ; le dossier de travail s'appelle « freelance-july2026 ». Le PDF du CV est derrière un captcha (non contourné).
- **Fiabilité :** Probable · **Date des faits :** 2026-07-17 / 2026-07-19 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@charles_pi/116937084408095540` ; `https://mastodon.social/@charles_pi/116947800611694192` ; `https://www.doyoubuzz.com/picard-charles`
- **Méthode :** Comparaison posts / CV (page live et capture Wayback identiques) / chemin de dossier P-19.
- **Fichiers :** `evidence/04_cv_linkedin_doyoubuzz/charles_CV_doyoubuzz_capture_20261202.pdf` ; `evidence/04_cv_linkedin_doyoubuzz/charles_CV_doyoubuzz_texte.txt` ; `evidence/02_wayback/cdx_www.doyoubuzz.com_picard-charlesX.txt`

### P-24 — Charles sans vélo du 28/07 au 03/08

- **Ce que la source montre :** « vélo à plat sur la route » (28/07) puis « vélo enfin récupéré » (03/08). Moyen de transport entre-temps : inconnu (la famille était en vacances jusqu'au 04/08).
- **Fiabilité :** Indice · **Date des faits :** 2026-07-28 → 2026-08-03 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@charles_pi/116996933505351428` ; `https://mastodon.social/@charles_pi/117031015945703286`
- **Méthode :** Lecture chronologique.
- **Fichiers :** `evidence/01_mastodon/charles_pi.json`

### P-25 — Annabelle : nouveau traitement (somnifère + antidépresseur) et fatigue

- **Ce que la source montre :** « Nouveau traitement » (07/08) : boîtes de Zolpidem 10 mg et de Sertraline 50 mg. « Je me suis endormie dans le bus » (06/08), « Fatiguée » (09/07, 21/08). Dans #secret : « entre les médocs et la nightwlaker », « son traitement était hardcore ».
- **Fiabilité :** Établi · **Date des faits :** 2026-07-09 → 2026-08-21 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67/117055384055595622` ; `https://mastodon.social/@annabelle_67/117048183146518300` ; `https://mastodon.social/@annabelle_67/116889222519764938` ; `https://mastodon.social/@annabelle_67/117132615848732236`
- **Méthode :** Lecture des posts ; lecture des boîtes visibles sur la photo publiée par la cliente.
- **Fichiers :** `evidence/01_mastodon/media/annabelle_67/2026-08-07_117055384055595622_7314afabffdb514d.png` ; `evidence/01_mastodon/annabelle_traitement_zolpidem_sertraline_capture.jpg`

### P-26 — Crise de somnambulisme rapportée par Alain

- **Ce que la source montre :** « Mon très cher mari @apicard1 m'a dit que j'ai ENCORE fait une crise de somnambulisme cette nuit !! » ; Alain : « ça commence à devenir inquiétant ». Le récit vient d'Alain, mais Camille évoque aussi de son côté « la nightwlaker » (la somnambule) dans #secret [P-18] : le somnambulisme est corroboré par deux proches.
- **Fiabilité :** Établi (récit rapporté) · **Date des faits :** nuit du 30 au 31/08 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67/117191363673219156` ; `https://mastodon.social/@apicard1/117191686177096327`
- **Méthode :** Lecture du fil.
- **Fichiers :** `evidence/01_mastodon/annabelle_67.json` ; `evidence/01_mastodon/apicard1.json`

### P-27 — La cliente soupçonne un vol de carburant ; Jean Benoit « note tout »

- **Ce que la source montre :** « je crois que je me fait voler mon carburant ». Jean Benoit : « Surveille bien ta rue la nuit, note les allées et venues. Moi je note TOUT depuis des mois. »
- **Fiabilité :** Établi · **Date des faits :** 2026-09-05 / 2026-09-07 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@annabelle_67/117219442093506848` ; `https://mastodon.social/@JeanBenoit/117231002712072790`
- **Méthode :** Lecture du fil.
- **Fichiers :** `evidence/01_mastodon/annabelle_67.json` ; `evidence/01_mastodon/JeanBenoit.json`

### P-28 — Blog « Crayon Éclairé » de Jean Benoit Lehmann

- **Ce que la source montre :** Signature « Crayon Eclairé 👁️ » identique sur Mastodon (30/08). Article Linky : il repère « quand la maison est VIDE ». Article téléphone (04/09) : « je connais quelqu'un dans ma rue » qui poste ses photos juste après ses sorties.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-27 → 2026-09-04 · **Collecte :** 2026-12-03
- **Source :** `https://jeanbenoitlehmann.wixsite.com/crayoneclaire` ; `https://mastodon.social/@JeanBenoit/117184880273718350`
- **Méthode :** Téléchargement des pages, du sitemap et du flux RSS ; Wayback (aucune capture).
- **Fichiers :** `evidence/16_jean_benoit/NOTES_jean_benoit.md` ; `evidence/13_blog_jean_benoit/articles_texte.txt` ; `evidence/13_blog_jean_benoit/sitemap.xml` ; `evidence/13_blog_jean_benoit/blog-feed.xml` ; `evidence/13_blog_jean_benoit/planche_images_blog.jpg`

### P-29 — IRC #general (10/09) : Crayon_eclaire publie son blog

- **Ce que la source montre :** Crayon_eclaire rejoint les 10 salons publics, poste « Rester éclairé : jeanbenoitlehmann.wixsite.com/crayoneclaire » dans #general et repart 53 s plus tard, le lendemain soir des aveux. Jean Benoit connaît donc le serveur de Camille, mais il n'apparaît jamais dans #private ni #secret.
- **Fiabilité :** Établi · **Date des faits :** 2026-09-10 22:41 · **Collecte :** 2026-12-03
- **Source :** `https://irc.ufotopia.fr/ (salon public #general)`
- **Méthode :** Historique IRC public (CHATHISTORY AFTER depuis le 01/08), lecture seule.
- **Fichiers :** `evidence/07_irc/irc_publics_avant_novembre.txt` ; `evidence/07_irc/irc_dump_publics_depuis_aout.txt`

### P-30 — rpicard5 relaie un article hors sujet (vols de métaux en Haute-Savoie)

- **Ce que la source montre :** « c'est un vrai réseau qui tourne dans la région […] Tu crois que c'est les mêmes qui rodent dans le quartier ?? ». L'article concerne une bande de voleurs de MÉTAUX en Haute-Savoie (tribunal de Bonneville) : ni carburant, ni Alsace. Le message oriente les soupçons vers l'extérieur.
- **Fiabilité :** Établi · **Date des faits :** 2026-11-23 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@rpicard5/117665245390469602` ; `https://www.facebook.com/france3rhonealpes/posts/1493103506183947/`
- **Méthode :** Identification de l'affaire citée (communiqué Gendarmerie) et comparaison avec le message.
- **Fichiers :** `evidence/10_divers/gendarmerie_vols_metaux_hautesavoie.html` ; `evidence/01_mastodon/rpicard5.json`

### P-32 — OpenStreetMap : 13 éditions d'Alain, surtout le soir à Strasbourg

- **Ce que la source montre :** Même pseudo que Mastodon ; éditions « local knowledge » de bars et restaurants de la Krutenau et de la Petite France, souvent le soir (ex. 17/07 23:39, 31/08 22:24, 01/09 22:37, heure de Paris). Horaires concordants avec ses posts (17/07 restaurant à la Krutenau ; 18/07 café).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-17 → 2026-09-01 · **Collecte :** 2026-12-02
- **Source :** `https://www.openstreetmap.org/user/apicard1/history` ; `https://api.openstreetmap.org/api/0.6/changesets?display_name=apicard1`
- **Méthode :** API OSM : changesets, contenu (osmChange), historique des nœuds (anciens noms).
- **Fichiers :** `evidence/03_osm/changesets_apicard1.xml` ; `evidence/03_osm/user_apicard1.json` ; `evidence/03_osm/cs_188388580.osc.xml` ; `evidence/03_osm/node_1211141262_history.xml` ; `evidence/03_osm/node_6400364590_history.xml`

### P-33 — 03/09 : Meetup annoncé, mais photos prises à La Fignette

- **Ce que la source montre :** Meetup « Weekly Language Exchange » le 03/09 de 19h à 21h chez les Lùschtig (86 Grand'Rue). À 20:45, Alain publie 2 photos identifiées par Google Lens comme prises au restaurant La Fignette (5 rue de la Vignette, Petite France) : il n'était pas au lieu annoncé.
- **Fiabilité :** Établi · **Date des faits :** 2026-09-03 · **Collecte :** 2026-12-02
- **Source :** `https://mastodon.social/@apicard1/117197640402289699` ; `https://www.meetup.com/meetupfrench-english/events/316337392/` ; `https://mastodon.social/@apicard1/117208587501573463`
- **Méthode :** Lien RSVP posté par Alain ; Google Lens sur ses 2 photos.
- **Fichiers :** `evidence/10_divers/meetup_event_316337392.html` ; `evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_181089bcd9425e20.png` ; `evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_6696efe451e5f1ba.png`

### P-36 — Chloé : déplacements et réactions, aucune preuve de conduite

- **Ce que la source montre :** 15/08 : Chloé booste le post « il n'est pas titulaire du permis » puis répond « 😎 » sous l'éclipse de Camille (indice de connaissance). Déplacements : Temple du Donon (28/07, ≈ 60 km), stand « L'atelier du burger » à la Foire aux Vins de Colmar du 03 au 05/08 (foire ouverte jusqu'à 1h ; 04/08 = concert de Gims), défilé de l'ORT Strasbourg (10/08), festival FARSE (fin août). Moyen de transport jamais visible. Les images « remplacées » (04 et 05/08) sont les mêmes photos en meilleure qualité : pas un indice. « ta soeur a emmené sa voiture au garage » (P-18) décrit la démarche de la cliente : lapsus probable de Camille.
- **Fiabilité :** Indice · **Date des faits :** 2026-07-28 → 2026-08-30 · **Collecte :** 2026-12-02 / 2026-12-06
- **Source :** `https://mastodon.social/@chloepicard/117098793692827206` ; `https://mastodon.social/@chloepicard/116996894606211524` ; `https://mastodon.social/@chloepicard/117037138639104752` ; `https://mastodon.social/@chloepicard/117071647799091914` ; `https://www.jds.fr/manifestations-et-animations/festival/foire-aux-vins-fav-colmar-123521_A`
- **Méthode :** Lecture des posts, boosts et historiques de modification ; Google Lens ; programme public de la FAV ; Sherlock (chloepicard, chloe_picard : homonymes).
- **Fichiers :** `evidence/14_chloe/NOTES_chloe.md` ; `evidence/14_chloe/lens_donon_capture.jpg` ; `evidence/14_chloe/lens_defile_ORT_capture.jpg` ; `evidence/01_mastodon/chloe_FAV_badge_burger_capture.jpg` ; `evidence/01_mastodon/chloepicard.json`

### P-37 — Vidéo du .onion = vidéo « 11B-X-1371 » sans ajout

- **Ce que la source montre :** Mêmes caractéristiques, audio identique au bit près, 0 image différente, aucune donnée en trop dans le MP4. Les messages du spectrogramme (« You are already dead », « We are the antivirus ») sont déjà dans l'original de 2015. Piste sans doute « rabbit hole ».
- **Fiabilité :** Établi (résultat négatif) · **Date des faits :** 2026-09-09 (lien) · **Collecte :** 2026-12-02
- **Source :** `http://qqugltfnewk5mmetrmjnsugoeh5ycsphly6jrblpg6exkivcesyovgid.onion/ (lien donné dans #secret)` ; `https://www.youtube.com/watch?v=quyXS4a0JGQ`
- **Méthode :** Tor Browser (enquêteur) ; yt-dlp ; ffprobe ; md5 du PCM audio ; comparaison image par image (OpenCV) ; spectrogrammes ffmpeg ; lecture des boîtes MP4 ; Google Lens.
- **Fichiers :** `evidence/11_video_onion/video_onion.mp4` ; `evidence/11_video_onion/original_youtube_quyXS4a0JGQ.mp4` ; `evidence/11_video_onion/spectro_full.png` ; `evidence/11_video_onion/spectro_original_youtube.png` ; `evidence/11_video_onion/diff_moyenne_contraste.png` ; `evidence/11_video_onion/youtube_description.txt`

### P-38 — Recherches du « pastebin » de Camille : rien

- **Ce que la source montre :** Tout en 404. blackbox.ufotopia.fr est un PrivateBin : sans lien complet, deviner un identifiant serait du brute-force (interdit). Piste ouverte.
- **Fiabilité :** Établi (résultat négatif) · **Date des faits :** — · **Collecte :** 2026-12-02 / 2026-12-03
- **Source :** `https://pastebin.com/u/<pseudo>` ; `https://pastebin.com/<id>` ; `https://blackbox.ufotopia.fr/ (PrivateBin, non sondé)`
- **Méthode :** Profils pastebin.com des pseudos connus ; 10 variantes de « 11BX1371 » comme identifiant ; recherche de liens PrivateBin dans toutes les preuves et l'historique git.
- **Fichiers :** `evidence/journal_preuves.md`

### P-39 — Sherlock : aucun nouveau compte exploitable

- **Ce que la source montre :** apicard1, JeanBenoit, camille_martin_90, rpicard5, jeanbenoitlehmann, crayoneclaire, Ell1maCipher : uniquement des faux positifs (404, pages anti-robot) ou des homonymes réels antérieurs à 2026, non exploités.
- **Fiabilité :** Établi (résultat négatif) · **Date des faits :** — · **Collecte :** 2026-12-02 / 2026-12-03
- **Source :** `https://github.com/sherlock-project/sherlock`
- **Méthode :** Sherlock (venv local) puis vérification manuelle de chaque « trouvé ».
- **Fichiers :** `evidence/10_divers/sherlock/apicard1.log` ; `evidence/journal_preuves.md`

### P-40 — Pastebin apicard1 : compte créé le 03/08/2026, sans paste public

- **Ce que la source montre :** Même pseudo qu'Alain sur Mastodon et OSM. Inscription le lundi 03/08/2026 04:57 CDT (11:57 heure de Paris), pendant la période de l'affaire ; aucun paste public, 116 vues. Les pastes « crypto » visibles à côté sont la liste publique de tout le site, pas ceux du compte. Rattachement probable, contenu inconnu.
- **Fiabilité :** Indice · **Date des faits :** 2026-08-03 11:57 · **Collecte :** 2026-12-06
- **Source :** `https://pastebin.com/u/apicard1`
- **Méthode :** Sherlock sur le pseudo d'Alain, puis lecture de la page publique (date d'inscription).
- **Fichiers :** `evidence/10_divers/pastebin_u_apicard1_20261206.html`

### P-41 — Alain : sorties du soir, dont un ciné plein air à La Wantzenau (26/08)

- **Ce que la source montre :** Sorties répétées le soir dans le centre de Strasbourg (éditions OSM jusqu'à 23:39), et le 26/08 Alain partage une séance « Ciné plein air – Mamma Mia » à La Wantzenau (19h, film vers 21h). Au même moment, la cliente « ne conduit presque pas », prend le bus (06/08) et est sous somnifère (07/08). Aucune source ne montre Alain dans la voiture d'Annabelle.
- **Fiabilité :** Indice · **Date des faits :** 2026-07-17 → 2026-09-03 · **Collecte :** 2026-12-06
- **Source :** `https://mastodon.social/@apicard1/117162747258290308` ; `https://www.jds.fr/strasbourg/spectacles/cinema/cine-plein-air-mamma-mia-1599014_A` ; `https://www.openstreetmap.org/user/apicard1/history`
- **Méthode :** Chronologie croisée Mastodon + changesets OSM (UTC → Paris) ; page de l'événement partagé.
- **Fichiers :** `evidence/15_alain/NOTES_alain.md` ; `evidence/15_alain/jds_cine_plein_air_mamma_mia_WebFetch_20261206.txt` ; `evidence/03_osm/changesets_apicard1.xml`

### P-42 — rpicard5 : profil fabriqué (photos reprises du web, date fausse)

- **Ce que la source montre :** La photo « Au bar avec ma cousine » est la photo promotionnelle du bar La Mandragore, en ligne depuis 2016 (Pinterest, Privateaser, site du bar). La photo du Cosmos est celle d'un article Pokaa du 17/04/2023, et le Cosmos a été inauguré le 2 juin 2023 : « présent à l'ouverture en juin dernier », écrit en novembre 2026, est faux. Le compte se dit cousin d'Annabelle (née Martin) sous le nom Picard (celui du mari). 5 posts en 11 minutes le jour de sa création, rien ensuite. Auteur inconnu.
- **Fiabilité :** Établi (faits) / auteur inconnu · **Date des faits :** 2026-11-23 · **Collecte :** 2026-12-06
- **Source :** `https://mastodon.social/@rpicard5/117665257039451325` ; `https://mastodon.social/@rpicard5/117665266356584363` ; `https://www.strasbourg.eu/-/webmag-ing-cosmos-20230603`
- **Méthode :** Google Lens, onglet « correspondances exactes » ; vérification de la date d'inauguration du Cosmos (strasbourg.eu).
- **Fichiers :** `evidence/17_rpicard5/NOTES_rpicard5.md` ; `evidence/17_rpicard5/lens_exact_mandragore.jpg` ; `evidence/17_rpicard5/lens_exact_cosmos.jpg`

# Annexe B — Glossaire

| Terme | Définition |
|---|---|
| OSINT | Renseignement en sources ouvertes : informations publiquement accessibles. |
| Mastodon | Réseau social décentralisé ; ses publications et leur historique de modification sont publics. |
| Wayback Machine | Service d'archivage du web (Internet Archive) qui conserve des copies datées de pages. |
| OpenStreetMap | Carte collaborative ; chaque contribution est publique, datée et signée par un pseudonyme. |
| crt.sh | Moteur de recherche dans les journaux publics de certificats de sécurité (HTTPS). |
| IRC | Système de discussion en salons ; un salon peut être protégé par une clé. |
| GitHub | Plateforme d'hébergement de code ; l'historique des modifications d'un dépôt public reste consultable. |
| Lettre 48SI | Courrier officiel informant qu'un permis de conduire a perdu tous ses points. |
| Urbex | Exploration urbaine de lieux abandonnés. |
