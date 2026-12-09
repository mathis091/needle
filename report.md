# Rapport d'enquête OSINT — Affaire Picard (« Needle in a haystack »)

> **Document unique d'évaluation.** Ce fichier regroupe en un seul Markdown l'intégralité du dossier rendu le 6 décembre 2026 (commit `59a3604`) : le rapport remis à la cliente, puis le dossier d'enquête complet (méthode, outils, personnes, comptes, hypothèses, pistes secondaires et hors mandat, impasses, chronologie, mindmap) et le registre de toutes les preuves. Il n'ajoute aucune piste : le contenu est repris des fichiers de ce commit (`rapport/`, `mindmap/`, `evidence/`), qui restent en place.

## Sommaire

**Partie I — Rapport remis à la cliente**

- [0. Comment lire ce rapport](#r0)
- [1. Synthèse](#r1)
- [2. Mandat et périmètre](#r2)
- [3. Méthodologie](#r3)
- [4. Le foyer et l'entourage](#r4)
- [5. Constatations](#r5)
- [6. Ce qui reste flou](#r6)
- [7. Pistes explorées sans résultat](#r7)
- [8. Chronologie](#r8)
- [9. Recommandations](#r9)

**Partie II — Dossier d'enquête complet**

- [10. Méthodologie détaillée](#s10)
- [11. Outils, commandes et documentation](#s11)
- [12. Personnes](#s12)
- [13. Comptes identifiés et rattachement](#s13)
- [14. Hypothèses H1 à H9](#s14)
- [15. Pistes secondaires détaillées](#s15)
- [16. Piste hors mandat : Alain et Sandrine Keller](#s16)
- [17. Impasses, rabbit holes et pistes écartées](#s17)
- [18. Pistes ouvertes](#s18)
- [19. Chronologie consolidée](#s19)
- [20. Mindmap](#s20)

**Annexes**

- [Annexe A — Registre complet des preuves (P-01 à P-42)](#annexe-a)
- [Annexe B — Organisation des preuves archivées](#annexe-b)
- [Annexe C — Journal d'enquête](#annexe-c)
- [Annexe D — Glossaire](#annexe-d)

---

# Partie I — Rapport remis à la cliente

*Rapport d'enquête — Utilisation non autorisée du véhicule de Mme Annabelle PICARD · PI_Tech · version 1.0 du 6 décembre 2026 (source : `rapport/rapport_enquete.md`, version PDF : `rapport/rapport_enquete.pdf`). Il ne traite que la question du mandat ; les éléments sans rapport avec le véhicule sont dans la partie II.*

> **Confidentiel — destiné à Mme Annabelle PICARD.**
> Ce rapport répond à la question posée dans votre mandat. Il s'appuie uniquement sur des sources ouvertes, toutes archivées.

<a id="r0"></a>
## 0. Comment lire ce rapport

- **Sources.** Chaque affirmation renvoie à une preuve notée **[P-xx]**. L'annexe A (en fin de document) donne, pour chaque preuve, l'adresse d'origine, la méthode utilisée, la date de collecte et le fichier archivé (dossier `evidence/`).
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

<a id="r1"></a>
## 1. Synthèse

Vous nous avez confié la question suivante : qui utilise votre voiture à votre insu, pourquoi, et qui est au courant [[P-01](#p-01)].

**Ce qui est établi :**

1. **Votre frère, M. Camille MARTIN, a utilisé votre voiture à au moins deux reprises**, sans votre accord et alors que son permis de conduire est invalidé depuis le 9 décembre 2019 [[P-18](#p-18)][[P-20](#p-20)] :
   - le **soir du 12 août 2026**, pour photographier l'éclipse de soleil depuis un champ isolé. La première version de sa photo, publiée le lendemain puis recadrée, montre une Citroën C3 Picasso bleue [[P-10](#p-10)] ; il l'a reconnu par écrit [[P-18](#p-18)] ;
   - pour une sortie d'exploration urbaine (« urbex ») dans un **hôtel abandonné**, très probablement celui de la RN83 à Saint-Hippolyte (Haut-Rhin), à une soixantaine de kilomètres de votre domicile [[P-18](#p-18)][[P-22](#p-22)].
2. **Votre fils, M. Charles PICARD, est au courant et garde le secret.** C'est lui qui a abordé « la voiture » avec Camille, a reçu ses aveux et lui a répondu « je garde ca pour moi » [[P-15](#p-15)][[P-18](#p-18)].
3. Pourquoi : Camille dit avoir eu « besoin de bouger » ; ses deux sorties sont liées à ses passions (astrophotographie, urbex) [[P-11](#p-11)][[P-18](#p-18)].

**Ce qui n'est pas entièrement expliqué.** Camille affirme qu'il s'agit des « 2 seules et unique fois » [[P-18](#p-18)], alors que vous décrivez des symptômes sur plusieurs mois (carburant, kilomètres, pneus) [[P-01](#p-01)]. Deux trajets ne suffisent pas à tout expliquer : il a pu y en avoir d'autres, ou d'autres conducteurs.

**Autres éléments utiles (section 5.3) :**

- un compte « rpicard5 », qui se présente comme votre cousin, est un **profil fabriqué** créé en novembre pour vous orienter vers un faux « réseau » de voleurs extérieurs [[P-30](#p-30)][[P-42](#p-42)] ;
- votre voisin, M. Jean Benoit LEHMANN, surveille la rue et note les allées et venues depuis des mois : c'est le **témoin le plus probable** des déplacements de la voiture [[P-27](#p-27)][[P-28](#p-28)] ;
- votre mari sort souvent le soir ; rien ne montre toutefois qu'il utilise votre voiture [[P-32](#p-32)][[P-41](#p-41)] ;
- les éléments concernant votre fille Chloé sont faibles [[P-36](#p-36)].

<a id="r2"></a>
## 2. Mandat et périmètre

**Demande.** Mail du client (pièce P-01) : surconsommation de diesel « depuis quelques mois », pneus usés anormalement, kilométrage supérieur à l'usage réel, siège conducteur déréglé, radio réglée sur une station inhabituelle, voiture une fois garée ailleurs. Le garagiste n'a trouvé aucune fuite. Plusieurs personnes vivent sous votre toit ; vous souhaitez une enquête discrète, sans accuser sans preuve.

**Cadre de l'enquête.**

- Sources ouvertes uniquement : ce que les personnes ont elles-mêmes publié ou ce qui figure dans des registres publics.
- Aucun contact avec les personnes concernées ni avec des tiers.
- Aucune connexion à un compte qui ne nous appartient pas, aucune attaque, aucun contournement de protection.
- Point de départ fourni : votre compte Mastodon indiqué dans votre signature [[P-01](#p-01)][[P-02](#p-02)].

<a id="r3"></a>
## 3. Méthodologie

Nous avons suivi le **cycle du renseignement** : orientation, collecte, traitement, analyse, diffusion.

### 3.1 Orientation : questions et hypothèses de départ

| Hypothèse de départ | Ce qui permettrait de la confirmer ou de l'écarter |
|---|---|
| Panne ou fuite | Avis du garagiste (déjà fait par vous) |
| Vol de carburant par des inconnus | N'expliquerait pas km, pneus, siège, radio, position |
| Usage par un proche du foyer | Traces publiques de déplacements, de photos, de propos |
| Déplacements pendant un épisode de somnambulisme | Éléments médicaux publiés, témoignages |

### 3.2 Collecte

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

### 3.3 Traitement et analyse

- **Rattachement d'un compte à une personne :** uniquement avec au moins deux éléments indépendants (nom, mention par un proche, adresse e-mail, chemin de fichier, propos qu'elle seule peut tenir). Exemple : le pseudonyme « driftptr » est rattaché à Charles par un chemin de fichier `/Users/charles.picard/…` dans son code public **et** par ses propos (« ma mère », « tu vis avec maman ») [[P-19](#p-19)].
- **Recoupement horaire :** toutes les heures sont converties en heure de Paris pour comparer posts, contributions et conversations.
- **Confrontation des déclarations :** par exemple, CV de Camille (« Permis B ») face à votre publication (« pas titulaire du permis ») et à la lettre officielle de retrait de permis [[P-06](#p-06)][[P-11](#p-11)][[P-20](#p-20)].

### 3.4 Le fil principal, étape par étape

1. Votre signature mène à votre compte Mastodon, dont les abonnés donnent la famille et l'entourage [[P-01](#p-01)][[P-02](#p-02)].
2. Le 14 août, vous écrivez que votre frère « n'est pas titulaire du permis » [[P-06](#p-06)].
3. Sa publication sur l'éclipse a été modifiée 5 fois : la **première version** montre une Citroën C3 Picasso bleue, retirée ensuite par recadrage [[P-10](#p-10)].
4. Son offre d'emploi renvoie à LinkedIn, où son CV affiche « Permis B » [[P-11](#p-11)].
5. Le CV est publié sur son profil LinkedIn, dont la rubrique « Coordonnées » renvoie vers son compte GitHub **Cam-Code-90** ; l'adresse e-mail du CV (camlle.martin.90@gmail.com, faute de frappe comprise) est d'ailleurs celle qui signe les contributions de ce compte. Son dépôt s'intitule « IRC ufotopia.fr » [[P-11](#p-11)][[P-16](#p-16)]. Le site **ufotopia.fr**, sur le thème des OVNI comme son profil (« #UFO »), est aussi cité dans la bio de son faux profil `3ll1maCipher` [[P-21](#p-21)].
6. Le code public du site contient en clair une commande pour rejoindre un salon de discussion [[P-13](#p-13)] ; les journaux publics de certificats révèlent le serveur **irc.ufotopia.fr** [[P-14](#p-14)].
7. Dans le salon `#private`, « Cam_Code_90 » (Camille) et « driftptr » (Charles) évoquent « la voiture » et changent de salon [[P-15](#p-15)].
8. L'historique public du dépôt GitHub de Camille contient, par erreur, le mot de passe du second salon `#secret` [[P-17](#p-17)].
9. Dans `#secret`, Camille avoue l'usage de la voiture et Charles partage la lettre de retrait de permis [[P-18](#p-18)][[P-20](#p-20)].

### 3.5 Limites et choix déontologiques

- **Salon `#secret` (cas limite).** Son mot de passe n'a pas été deviné ni forcé : il avait été publié par erreur dans un dépôt public. L'accès a été fait en **lecture seule**, sans aucun message envoyé, sur décision explicite de l'enquêteur responsable [[P-17](#p-17)][[P-18](#p-18)].
- **Non fait volontairement :** page de connexion d'administration du site (non touchée), recherche de noms cachés sur le site (« fuzzing »), devinette d'identifiants de documents, contournement d'un captcha, exploitation d'homonymes réels.
- **Limites :** les métadonnées des photos (EXIF) sont supprimées par Mastodon ; aucune source ne donne la plaque d'immatriculation ; certaines pistes restent ouvertes (section 6).

<a id="r4"></a>
## 4. Le foyer et l'entourage

| Personne | Lien avec vous | Comptes identifiés | Preuves |
|---|---|---|---|
| Alain PICARD | Mari, traducteur technique freelance | Mastodon `apicard1`, OpenStreetMap `apicard1`, Pastebin `apicard1` (probable) | P-03, P-32, P-40 |
| Charles PICARD | Fils, développeur et étudiant ; n'habite plus au foyer | Mastodon `charles_pi`, GitHub et IRC `driftptr`, CV DoYouBuzz | P-04, P-19, P-23 |
| Chloé PICARD | Fille, étudiante en mode | Mastodon `chloepicard` | P-05, P-36 |
| Camille MARTIN | Frère, 36 ans, vit chez vous, sans emploi | Mastodon `camille_martin_90`, LinkedIn, GitHub `Cam-Code-90`, IRC `Cam_Code_90` et `Ell1maCipher`, faux profil `3ll1maCipher`, site ufotopia.fr | P-06, P-11, P-15, P-16, P-18, P-21 |
| Jean Benoit LEHMANN | Voisin | Mastodon `JeanBenoit`, blog « Crayon Éclairé », IRC `Crayon_eclaire` | P-07, P-28, P-29 |
| « rpicard5 » | Se présente comme votre cousin·e ; profil fabriqué, identité réelle inconnue | Mastodon `rpicard5` (créé le 23/11/2026) | P-09, P-42 |

<a id="r5"></a>
## 5. Constatations

### 5.1 Camille MARTIN a conduit votre voiture — *Établi*

**Le 12 août 2026 (éclipse).**

- Le 13 août à 11:31, Camille publie « Petit spot caché pour l'éclipse, il n'y avait personne ». La première version de l'image montre une **Citroën C3 Picasso bleue** garée en bord de champ [[P-10](#p-10)].
- Le 14 août, il publie une offre d'emploi à 10:55, **recadre la photo pour faire disparaître la voiture à 11:07**, puis vous écrivez à 11:17 qu'il « n'est pas titulaire du permis » [[P-06](#p-06)][[P-10](#p-10)].
- Le 9 septembre, il l'avoue à Charles : « tu te souviens l'éclipse du 12 aout ? […] c'est moi qui l'avait prise à ce moment la... ». Charles indique que vous aviez « faillit allez chez les keufs parce que la caisse était plus la » et que vous en aviez besoin ce soir-là [[P-18](#p-18)].

![Première version de la photo de l'éclipse (13/08/2026), avant recadrage — [[P-10](#p-10)]](<evidence/01_mastodon/media/camille_eclipse_v1_C3.png>)

**L'hôtel abandonné (« haunted hotel »).**

- Camille dit être retourné à l'« haunted hotel » où il a « taggé [son] invader » ; à la question « t'y es allé en bus ? », il répond « pas vraiment / tu sais très bien » [[P-18](#p-18)].
- Le lieu correspond très probablement à l'hôtel abandonné de la RN83 à Saint-Hippolyte : une photo publique de ce lieu montre un « space invader » peint dans une fenêtre [[P-22](#p-22)]. *Probable* : l'auteur du dessin n'est pas prouvé, et la date du trajet est inconnue.

**Il n'a pas le droit de conduire.**

- Lettre officielle « 48SI » : le permis de M. MARTIN Camille, né le 09/03/1990, n'a plus de points et il n'a « plus le droit de conduire un véhicule » depuis le 09/12/2019 [[P-20](#p-20)].
- Son CV public indique pourtant « Permis B » [[P-11](#p-11)].

**Il a cherché à dissimuler.**

- Recadrage de la photo de l'éclipse [[P-10](#p-10)].
- Faux profils de « pirate » (`3ll1maCipher`, créé le jour même de l'éclipse) qu'il a lui-même créés pour faire croire qu'on attaquait ses comptes [[P-12](#p-12)][[P-18](#p-18)][[P-21](#p-21)].

### 5.2 Charles PICARD est au courant et le couvre — *Établi*

- Le 9 septembre, c'est Charles qui lance le sujet : « tu vis avec maman tu connais la situation » puis « la voiture on en parle ? » [[P-15](#p-15)].
- Il reçoit les aveux, partage à Camille la lettre de retrait de permis (« tu veux un petit souvenir ? ») et conclut « je garde ca pour moi […] fait juste gaffe » [[P-18](#p-18)][[P-20](#p-20)].
- Il connaît aussi votre traitement (« son traitement était hardcore ») [[P-18](#p-18)].
- Élément annexe : le « stage » d'été annoncé publiquement par Charles était en réalité une mission freelance (dossier de travail « freelance-july2026 », aucun stage d'été sur son CV) [[P-19](#p-19)][[P-23](#p-23)].

### 5.3 Autres personnes et éléments

Ces éléments n'ont pas le même niveau de preuve que les sections 5.1 et 5.2 ; le niveau de confiance est indiqué pour chacun.

| Personne | Éléments | Niveau / ce qui manque |
|---|---|---|
| Alain PICARD | Sorties répétées le soir dans le centre de Strasbourg, parfois après 23h [[P-32](#p-32)][[P-41](#p-41)] ; le 26/08, il partage une séance de cinéma en plein air à La Wantzenau en soirée [[P-41](#p-41)] ; le 3 septembre, il annonce un Meetup mais publie des photos prises dans un autre restaurant [[P-33](#p-33)] | *Hypothèse* : aucune preuve qu'il utilise votre voiture (ni photo du véhicule, ni aveu) |
| Chloé PICARD | Le 15/08, elle relaie votre post « pas de permis » puis répond « 😎 » sous la photo de l'éclipse de Camille [[P-36](#p-36)] ; elle se déplace loin du domicile (Donon le 28/07, Foire aux Vins de Colmar du 3 au 5 août, foire ouverte jusqu'à 1h) sans que son moyen de transport soit visible [[P-36](#p-36)] | *Indice faible* : aucune preuve qu'elle conduise ni qu'elle sache |
| Jean Benoit LEHMANN | Surveille la rue et dit « je note TOUT depuis des mois » [[P-27](#p-27)] ; a eu accès à la maison pendant vos vacances [[P-07](#p-07)] ; connaît le serveur de discussion de Camille, sans apparaître dans ses salons privés [[P-29](#p-29)] ; vise sur son blog « quelqu'un dans ma rue » [[P-28](#p-28)] | *Probable* : témoin des allées et venues ; ce qu'il sait exactement n'est pas public |
| « rpicard5 » | Compte apparu le 23/11 qui oriente vers un « réseau » de voleurs extérieur à l'aide d'un article hors sujet [[P-30](#p-30)]. C'est un **profil fabriqué** : ses deux photos sont reprises du web (photo promotionnelle d'un bar, photo d'un article de 2023), il affirme avoir assisté à l'ouverture d'un cinéma « en juin dernier » alors qu'elle date de juin 2023, et il se dit votre cousin sous le nom de votre mari [[P-42](#p-42)] | *Établi* (profil fabriqué) ; auteur inconnu |

### 5.4 Votre traitement et le somnambulisme — *Hypothèse*

Vous avez publié un nouveau traitement le 7 août (somnifère et antidépresseur), des épisodes de fatigue et une crise de somnambulisme rapportée par votre mari [[P-25](#p-25)][[P-26](#p-26)] ; votre frère y fait aussi allusion de son côté (« la nightwlaker ») [[P-18](#p-18)]. Cela pourrait expliquer de petits changements (siège, radio), mais **pas des centaines de kilomètres**. Aucune source ne montre que vous avez conduit pendant un épisode.

### 5.5 Hypothèses écartées — *Écarté*

- **Panne ou fuite :** écartée par votre garagiste [[P-01](#p-01)].
- **Vol de carburant par un réseau extérieur :** n'explique ni les kilomètres, ni l'usure des pneus, ni le siège, la radio ou la voiture déplacée [[P-01](#p-01)]. L'article partagé par « rpicard5 » concerne en réalité une bande de voleurs de **métaux** en Haute-Savoie [[P-30](#p-30)], et ce compte est un profil fabriqué [[P-42](#p-42)].

<a id="r6"></a>
## 6. Ce qui reste flou

- **« 2 fois » contre « plusieurs mois ».** Les deux trajets avoués ne suffisent pas à expliquer la surconsommation que vous décrivez [[P-01](#p-01)][[P-18](#p-18)].
- **Le garage.** Camille dit à Charles que « ta soeur a emmené sa voiture au garage », « à cause de la conso d'essence, usage prématuré » [[P-18](#p-18)]. Cette description correspond à votre propre démarche [[P-01](#p-01)] : il s'agit très probablement d'un lapsus de Camille (sa sœur, c'est-à-dire vous), et non d'une implication de Chloé [[P-36](#p-36)].
- **Le « post insta »** évoqué par Charles n'a pas été retrouvé [[P-18](#p-18)].
- **Le « pastebin » et la vidéo « avec un message caché »** annoncés par Camille : la vidéo est une copie exacte d'une vidéo publique de 2015, sans ajout ; aucun pastebin n'a été trouvé [[P-37](#p-37)][[P-38](#p-38)].
- **Qui se cache derrière « rpicard5 »** : le profil est fabriqué, mais rien ne permet de relier ce compte à une personne précise [[P-42](#p-42)].

<a id="r7"></a>
## 7. Pistes explorées sans résultat

| Piste | Résultat |
|---|---|
| Métadonnées des photos (EXIF) | Supprimées par la plateforme |
| Recherche de pseudonymes (Sherlock) | Uniquement des faux positifs ou des homonymes réels [[P-39](#p-39)] |
| Instagram (pages publiques) | Comptes introuvables ou homonymes |
| Sous-domaines de ufotopia.fr | ≈ 40 pages leurres identiques [[P-14](#p-14)] |
| Vidéo du lien .onion | Identique à l'original de 2015 [[P-37](#p-37)] |
| « pastebin » de Camille | Introuvable [[P-38](#p-38)] |
| Lieu exact de la photo de l'éclipse | Aucun repère identifiable dans le paysage |

<a id="r8"></a>
## 8. Chronologie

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

<a id="r9"></a>
## 9. Recommandations

- **Sécuriser les clés** du véhicule (sur vous ou dans un endroit fermé) et vérifier si un double circule dans la maison.
- **Relever le kilométrage** chaque soir pendant quelques semaines : cela permettra de dater d'éventuels nouveaux usages.
- **Parler à Camille.** Il conduit sans permis valide depuis 2019 [[P-20](#p-20)] : en cas d'accident avec votre voiture, votre assurance et votre responsabilité seraient en jeu.
- **Ne pas tenir compte du « réseau de voleurs »** évoqué par « rpicard5 » : l'article est hors sujet et le compte est fabriqué [[P-30](#p-30)][[P-42](#p-42)].
- Votre voisin note les allées et venues de la rue [[P-27](#p-27)] : s'il accepte de vous les communiquer, ses notes pourraient confirmer ou écarter d'autres usages de la voiture.
- Votre traitement et vos épisodes de somnambulisme relèvent de votre médecin ; si vous le souhaitez, signalez-lui qu'ils sont décrits par vos proches [[P-25](#p-25)][[P-26](#p-26)].

---

# Partie II — Dossier d'enquête complet

*Cette partie reprend la mindmap Obsidian (`mindmap/`) et les notes d'approfondissement (`evidence/14_chloe` à `evidence/17_rpicard5`). Elle n'est pas destinée à la cliente.*

<a id="s10"></a>
## 10. Méthodologie détaillée

### Cycle du renseignement appliqué

1. **Orientation / planification** : question du mandat ([P-01](#p-01)) → qui utilise la voiture, pourquoi, qui sait. Hypothèses de départ : panne, vol externe, usage par un proche, somnambulisme (Hypothèses).
2. **Collecte** : sources ouvertes uniquement, en partant du compte Mastodon de la signature. Tout est archivé dans `evidence/` au moment de la collecte (fichiers bruts + captures), voir Outils et techniques.
3. **Traitement** : export lisible des posts, conversion UTC → heure de Paris, comparaison des versions de posts, géolocalisation des photos (Google Lens), mise en forme des historiques IRC.
4. **Analyse** : rattachement des comptes aux personnes (au moins 2 éléments indépendants, voir Règle de rattachement), recoupement des horaires, confrontation des déclarations (CV ↔ post de la sœur ↔ lettre 48SI).
5. **Diffusion** : rapport client (PDF, chaque affirmation renvoie à un P-xx) + cette mindmap (non transmise au client).

Voir aussi : Chaîne des pivots · Impasses et pistes écartées · Cadre éthique et cas limites · Pistes ouvertes

### Règle de rattachement compte → personne

Un compte n'est attribué à une personne que si au moins **deux éléments indépendants** le relient (nom affiché, mention par un proche, adresse email, chemin de fichier, propos qui ne peuvent venir que d'elle, pseudo identique avec contenu concordant).

Niveaux de confiance utilisés partout :
- **Établi** : source primaire vérifiable, archivée.
- **Probable** : plusieurs indices concordants, pas de preuve directe.
- **Indice / Hypothèse** : un seul élément, ou interprétation.
- **Écarté** : contredit par une source.

Exemples : IRC - Ell1maCipher (aveu « yep » + NickServ), GitHub - driftptr (chemin /Users/charles.picard + propos « ma mère »).

### Chaîne des pivots (fil principal : Camille)

1. **Mail de mandat** — [P-01](#p-01)
   ↓ *Signature → compte Mastodon*
2. **@annabelle_67** — [P-02](#p-02)
   ↓ *Abonnés / abonnements → famille et entourage*
3. **@camille_martin_90 « Mon frère… pas de permis »** — [P-06](#p-06)
   ↓ *Historique des modifications du post éclipse*
4. **v1 du post éclipse : C3 Picasso** — [P-10](#p-10)
   ↓ *Lien de l'offre d'emploi → LinkedIn*
5. **CV LinkedIn « Permis B »** — [P-11](#p-11)
   ↓ *Profil LinkedIn du CV → rubrique Coordonnées → lien GitHub*
6. **GitHub Cam-Code-90 : dépôt « IRC ufotopia.fr »** — [P-16](#p-16)
   ↓ *Description du dépôt → ufotopia.fr (bio de 3ll1maCipher aussi)*
7. **ufotopia.fr script.js : /join #private** — [P-13](#p-13)
   ↓ *Où utiliser la commande ? → crt.sh*
8. **crt.sh : irc.ufotopia.fr** — [P-14](#p-14)
   ↓ *Client IRC public, lecture seule*
9. **#private : Cam_Code_90 / driftptr** — [P-15](#p-15)
   ↓ *Retour au dépôt irc-ufotopia : historique git*
10. **.env supprimé : #secret / T3llN0on3** — [P-17](#p-17)
   ↓ *Accès #secret (cas limite, décision enquêteur)*
11. **#secret : aveux** — [P-18](#p-18)
   ↓ *Lien OneDrive · .onion · haunted hotel · pseudos*
12. **Lettre 48SI** — [P-20](#p-20)

#### Fils secondaires
- @annabelle_67 → @apicard1 → Wayback CDX → post supprimé + Sandrine ([P-31](#p-31)) → pseudo san-keller → Sherlock → Bluesky / Pixelfed ([P-35](#p-35)).
- @apicard1 → même pseudo sur OSM → changesets ([P-32](#p-32)) → Google Lens sur ses photos ([P-33](#p-33)).
- #private « tu vis avec maman » + GitHub driftptr → Charles ([P-19](#p-19)).
- @JeanBenoit → signature « Crayon Eclairé » → #general IRC → blog ([P-29](#p-29)).
- @rpicard5 → article partagé → communiqué Gendarmerie ([P-30](#p-30)).

### Cadre éthique et cas limites

Règles suivies : enquête passive, sources ouvertes ; aucun contact avec les personnages ; aucune connexion à un compte tiers ; pas de fuzzing ni de brute-force sur ufotopia.fr ; pas de recherche « méta ».

| Situation | Décision | Justification |
|---|---|---|
| Clé #private dans script.js | Utilisée, lecture seule | Publiée en clair dans une ressource publique du site |
| Clé #secret dans un .env supprimé (GitHub public) | Utilisée sur décision explicite de l'enquêteur, lecture seule, aucun message | Cas limite « espace privé » : secret publié par négligence dans un dépôt public, aucun contournement technique ; à défendre à l'oral |
| admin.ufotopia.fr (page de connexion) | Non touché | Ce serait une intrusion |
| Sous-domaines | Seuls les hôtes listés par crt.sh, 1 GET chacun | Source passive, aucun nom deviné |
| PrivateBin blackbox.ufotopia.fr | Aucun identifiant deviné | Ce serait du brute-force |
| CV DoYouBuzz derrière captcha | Non contourné ; capture de la page | Pas de contournement anti-robot |
| Homonymes réels (Sherlock, Instagram, pastebin) | Non exploités | Hors périmètre, vie privée de tiers |
| Photo CTF de Charles (identifiants d'une plateforme réelle) | Non exploitée | Intrusion |
| Photos Google Maps de l'hôtel | Seules les photos utilisées, auteurs non étudiés | Tiers réels |

<a id="s11"></a>
## 11. Outils, commandes et documentation

### Vue d'ensemble (mindmap)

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

### Commandes et documentation

Les requêtes sont données sous forme générique (identifiants remplacés par `<id>` quand ils varient). Toutes sont des lectures de données publiques ; aucune n'envoie de message ni ne s'authentifie sur un compte tiers.

| Outil / technique | Documentation | Commande ou requête utilisée (forme générique) | Preuves |
|---|---|---|---|
| API publique Mastodon (sans compte) | <https://docs.joinmastodon.org/methods/accounts/> · <https://docs.joinmastodon.org/methods/statuses/> | `GET https://mastodon.social/api/v1/accounts/lookup?acct=annabelle_67` puis `/api/v1/accounts/<id>/statuses`, `/followers`, `/following` ; script d'export : `evidence/10_divers/script_dump_mastodon.py` | P-02 à P-09 |
| Historique des modifications d'un post | <https://docs.joinmastodon.org/methods/statuses/#history> | `GET https://mastodon.social/api/v1/statuses/117087499927713454/history` | P-10, P-36 |
| Wayback Machine (API CDX) | <https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server> | `GET http://web.archive.org/cdx/search/cdx?url=mastodon.social/@apicard1*&output=json` puis `https://web.archive.org/web/<horodatage>id_/<url>` | P-31, P-23 |
| API OpenStreetMap v0.6 | <https://wiki.openstreetmap.org/wiki/API_v0.6> | `GET https://api.openstreetmap.org/api/0.6/changesets?display_name=apicard1` ; `/api/0.6/changeset/<id>/download` ; `/api/0.6/node/<id>/history` | P-32 |
| Google Lens (recherche d'image inversée) | <https://lens.google/> | `https://lens.google.com/uploadbyurl?url=<URL de l'image>` (onglets « correspondances visuelles » et « correspondances exactes ») | P-09, P-10, P-33, P-34, P-36, P-42 |
| crt.sh (journaux de transparence des certificats) | <https://crt.sh/> | `GET https://crt.sh/?q=%25.ufotopia.fr&output=json` puis **une seule** requête GET par hôte listé (aucun nom deviné) | P-14 |
| RDAP (enregistrement de domaine) | <https://about.rdap.org/> | `GET https://rdap.nic.fr/domain/ufotopia.fr` | P-14 |
| Client IRC web (gamja) et client websocket Python en lecture seule | <https://ircv3.net/specs/extensions/chathistory> | `wss://irc.ufotopia.fr/webirc` ; `CAP REQ :draft/chathistory batch server-time` ; `JOIN #private <clé>` ; `CHATHISTORY LATEST #private * 1000` ; `CHATHISTORY AFTER #general timestamp=2026-08-01T00:00:00.000Z 1000` — aucun message envoyé | P-15, P-18, P-29 |
| API GitHub + git | <https://docs.github.com/en/rest> · <https://git-scm.com/docs/git-log> | `GET https://api.github.com/users/Cam-Code-90` ; `/repos/darama22/Malware-Research-Hub/forks` ; `git clone --mirror https://github.com/Cam-Code-90/irc-ufotopia.git` ; `git log --all -p` ; `git show d62f0e2` | P-16, P-17, P-19, P-21 |
| Sherlock (recherche de pseudonymes) | <https://github.com/sherlock-project/sherlock> | installation : `python -m venv ~/osintvenv && ~/osintvenv/bin/pip install sherlock-project` ; lancement : `~/osintvenv/bin/sherlock apicard1 > evidence/10_divers/sherlock/apicard1.log` (même commande pour `san-keller`, `chloepicard`, `chloe_picard`) ; puis ouverture et vérification à la main de chaque « [+] » trouvé | P-35, P-39 |
| yt-dlp, ffprobe, ffmpeg, OpenCV | <https://github.com/yt-dlp/yt-dlp> · <https://ffmpeg.org/ffmpeg-filters.html#showspectrumpic> | `yt-dlp https://www.youtube.com/watch?v=quyXS4a0JGQ` ; `ffprobe -show_streams -show_format video_onion.mp4` ; `ffmpeg -i video_onion.mp4 -lavfi showspectrumpic=s=1920x1080 spectro_full.png` ; `ffmpeg -i <fichier> -f s16le - \| md5sum` (empreinte de l'audio) ; comparaison image par image (OpenCV) | P-37 |
| Archivage (captures, PDF) | <https://pypi.org/project/img2pdf/> | captures d'écran + `img2pdf page1.png page2.png -o document.pdf` | P-11, P-20, P-23 |

<a id="s12"></a>
## 12. Personnes

<a id="pers-alain-picard"></a>
### Alain Picard

- **Rôle :** Mari d'Annabelle, traducteur technique FR/EN freelance. Nombreuses sorties le soir à Strasbourg (OSM, posts).
- **Statut dans l'enquête :** Piste à vérifier : sorties nocturnes répétées, alibi Meetup contredit, épouse sous somnifère. Histoire annexe : relation probable avec Sandrine Keller. À vérifier.
- **Relations :** Annabelle Picard : mari ; Sandrine Keller : proche (post supprimé, « mes photos »)
- **Comptes rattachés :** Mastodon - apicard1 ; OSM - apicard1 ; Pastebin - apicard1
- **Preuves :** [P-03](#p-03) ; [P-26](#p-26) ; [P-31](#p-31) ; [P-32](#p-32) ; [P-33](#p-33) ; [P-34](#p-34) ; [P-40](#p-40) ; [P-41](#p-41)

<a id="pers-annabelle-picard"></a>
### Annabelle Picard

- **Rôle :** Cliente. Propriétaire du véhicule (diesel). Vit à Mundolsheim avec plusieurs personnes.
- **Statut dans l'enquête :** Victime. Hypothèse ouverte : déplacements pendant une crise de somnambulisme.
- **Relations :** Alain Picard : épouse ; Camille Martin : sœur ; Charles Picard : mère ; Chloé Picard : mère ; Jean Benoit Lehmann : voisine ; rpicard5 : « cousine » selon rpicard5
- **Comptes rattachés :** Mastodon - annabelle_67
- **Preuves :** [P-01](#p-01) ; [P-02](#p-02) ; [P-25](#p-25) ; [P-26](#p-26) ; [P-27](#p-27)

<a id="pers-camille-martin"></a>
### Camille Martin

- **Rôle :** Frère d'Annabelle, 36 ans, né le 09/03/1990, vit chez elle à Mundolsheim, sans emploi, passionné d'OVNI et d'astrophotographie. Administre ufotopia.fr et son IRC.
- **Statut dans l'enquête :** SUSPECT 1 — A CONDUIT LA VOITURE (établi, au moins 2 trajets) sans permis valide.
- **Relations :** Annabelle Picard : frère ; Charles Picard : oncle, confident sur l'IRC
- **Comptes rattachés :** Mastodon - camille_martin_90 ; LinkedIn - Camille Martin ; GitHub - Cam-Code-90 ; GitHub - 3ll1maCipher ; IRC - Cam_Code_90 ; IRC - Ell1maCipher ; Site - ufotopia.fr
- **Preuves :** [P-06](#p-06) ; [P-10](#p-10) ; [P-11](#p-11) ; [P-12](#p-12) ; [P-13](#p-13) ; [P-14](#p-14) ; [P-15](#p-15) ; [P-16](#p-16) ; [P-17](#p-17) ; [P-18](#p-18) ; [P-20](#p-20) ; [P-21](#p-21) ; [P-22](#p-22) ; [P-37](#p-37) ; [P-38](#p-38)

<a id="pers-charles-picard"></a>
### Charles Picard

- **Rôle :** Fils, développeur et étudiant (Epitech). N'habite plus au foyer (« tu vis avec maman »). Été 2026 : freelance présenté comme un stage.
- **Statut dans l'enquête :** SUSPECT 2 — AU COURANT ET COUVRE Camille (établi).
- **Relations :** Annabelle Picard : fils ; Camille Martin : neveu ; Chloé Picard : frère
- **Comptes rattachés :** Mastodon - charles_pi ; GitHub - driftptr ; IRC - driftptr ; DoYouBuzz - picard-charles
- **Preuves :** [P-04](#p-04) ; [P-15](#p-15) ; [P-18](#p-18) ; [P-19](#p-19) ; [P-20](#p-20) ; [P-23](#p-23) ; [P-24](#p-24)

<a id="pers-chloe-picard"></a>
### Chloé Picard

- **Rôle :** Fille, étudiante en mode (rentrée septembre 2026). Job à la Foire aux Vins d'Alsace (Colmar) du 03 au 05/08.
- **Statut dans l'enquête :** Piste faible : indice de connaissance (boost « pas de permis » + 😎 sous l'éclipse) ; déplacements au Donon et à Colmar sans moyen de transport visible ; « ta soeur… garage » = lapsus probable de Camille. Aucune preuve de conduite.
- **Relations :** Annabelle Picard : fille ; Charles Picard : sœur ; Camille Martin : nièce
- **Comptes rattachés :** Mastodon - chloepicard
- **Preuves :** [P-05](#p-05) ; [P-36](#p-36) ; [P-18](#p-18)

<a id="pers-jean-benoit-lehmann"></a>
### Jean Benoit Lehmann

- **Rôle :** Voisin, complotiste (blog « Crayon Éclairé »). A gardé les plantes pendant les vacances, « note TOUT depuis des mois », connaît le serveur IRC de Camille.
- **Statut dans l'enquête :** Piste à vérifier au titre « au courant » (témoin qui surveille la rue). Aucune preuve qu'il a conduit.
- **Relations :** Annabelle Picard : voisin ; Camille Martin : visite son IRC
- **Comptes rattachés :** Mastodon - JeanBenoit ; Blog Wix - crayoneclaire ; IRC - Crayon_eclaire
- **Preuves :** [P-07](#p-07) ; [P-27](#p-27) ; [P-28](#p-28) ; [P-29](#p-29)

<a id="pers-sandrine-keller"></a>
### Sandrine Keller

- **Rôle :** Chargée de projet localisation, freelance depuis 2018. Même secteur qu'Alain.
- **Statut dans l'enquête :** HORS MANDAT : histoire annexe (relation probable avec Alain), aucun lien avec la voiture. Conservée dans la mindmap et les preuves, retirée du rapport client.
- **Relations :** Alain Picard : proche
- **Comptes rattachés :** Mastodon - s_keller ; Bluesky - san-keller ; Pixelfed - sandrine-k
- **Preuves :** [P-08](#p-08) ; [P-31](#p-31) ; [P-34](#p-34) ; [P-35](#p-35)

<a id="pers-rpicard5"></a>
### rpicard5

- **Rôle :** Compte Mastodon créé le 23/11/2026, se présente comme cousin·e d'Annabelle. Identité réelle inconnue.
- **Statut dans l'enquête :** PROFIL FABRIQUÉ (photos reprises du web, date fausse, nom incohérent) qui oriente vers un « réseau » extérieur. Auteur inconnu : quelqu'un qui détourne les soupçons (mode opératoire compatible avec les faux profils avoués par Camille, non prouvé).
- **Relations :** Annabelle Picard : se dit cousin·e
- **Comptes rattachés :** Mastodon - rpicard5
- **Preuves :** [P-09](#p-09) ; [P-30](#p-30) ; [P-42](#p-42)

<a id="s13"></a>
## 13. Comptes identifiés et rattachement

| Compte | Plateforme | URL | Rattaché à | Comment le rattachement est établi | Preuves |
|---|---|---|---|---|---|
| Blog Wix - crayoneclaire | Wix | <https://jeanbenoitlehmann.wixsite.com/crayoneclaire> | Jean Benoit Lehmann | Même signature, auteur « jeanbenoitlehmann ». | [P-28](#p-28) |
| Bluesky - san-keller | Bluesky | <https://bsky.app/profile/san-keller.bsky.social> | Sandrine Keller | Pseudo annoncé dans la bio Mastodon. | [P-35](#p-35) |
| DoYouBuzz - picard-charles | DoYouBuzz | <https://www.doyoubuzz.com/picard-charles> | Charles Picard | CV au nom de Charles Picard. | [P-23](#p-23) |
| GitHub - 3ll1maCipher | GitHub | <https://github.com/3ll1maCipher> | Camille Martin | Faux « pirate » créé par Camille ; bio → ufotopia.fr. | [P-18](#p-18), [P-21](#p-21) |
| GitHub - Cam-Code-90 | GitHub | <https://github.com/Cam-Code-90> | Camille Martin | Lien dans les coordonnées du profil LinkedIn de Camille ; e-mail de commit camlle.martin.90@gmail.com identique (faute comprise) à celui du CV ; fork annoncé dans #private. | [P-16](#p-16), [P-17](#p-17) |
| GitHub - driftptr | GitHub | <https://github.com/driftptr> | Charles Picard | Chemin /Users/charles.picard/ dans dev-tools. | [P-19](#p-19) |
| IRC - Cam_Code_90 | IRC ufotopia | <https://irc.ufotopia.fr/> | Camille Martin | Administre le serveur ; « refait mon CV en mode ATS ». | [P-15](#p-15) |
| IRC - Crayon_eclaire | IRC ufotopia | <https://irc.ufotopia.fr/> | Jean Benoit Lehmann | Publie le lien de son blog. | [P-29](#p-29) |
| IRC - Ell1maCipher | IRC ufotopia | <https://irc.ufotopia.fr/> | Camille Martin | « c'est toi cam ? » / « yep » ; pseudo enregistré (NickServ). | [P-18](#p-18) |
| IRC - driftptr | IRC ufotopia | <https://irc.ufotopia.fr/> | Charles Picard | Même pseudo que GitHub ; appelle Annabelle « ma mère ». | [P-15](#p-15), [P-18](#p-18), [P-19](#p-19) |
| LinkedIn - Camille Martin | LinkedIn | <https://lnkd.in/p/e6ERDDuQ> | Camille Martin | Lien de l'offre Mastodon ; CV « Camille MARTIN ». | [P-11](#p-11), [P-12](#p-12) |
| Mastodon - JeanBenoit | Mastodon | <https://mastodon.social/@JeanBenoit> | Jean Benoit Lehmann | Signature « Crayon Eclairé ». | [P-07](#p-07), [P-28](#p-28) |
| Mastodon - annabelle_67 | Mastodon | <https://mastodon.social/@annabelle_67> | Annabelle Picard | Signature du mail de mandat. | [P-01](#p-01), [P-02](#p-02) |
| Mastodon - apicard1 | Mastodon | <https://mastodon.social/@apicard1> | Alain Picard | « Mon très cher mari @apicard1 ». | [P-03](#p-03) |
| Mastodon - asta56 | Mastodon | <https://mastodon.social/@asta56> | personne identifiée | Compte vide créé le 16/11/2026 qui suit la famille. Non exploité (rien à analyser). | [P-02](#p-02) |
| Mastodon - camille_martin_90 | Mastodon | <https://mastodon.social/@camille_martin_90> | Camille Martin | Annabelle cite son offre : « Mon frère ». | [P-06](#p-06) |
| Mastodon - charles_pi | Mastodon | <https://mastodon.social/@charles_pi> | Charles Picard | « Bravo frangin » de Chloé. | [P-04](#p-04) |
| Mastodon - chloepicard | Mastodon | <https://mastodon.social/@chloepicard> | Chloé Picard | Nom d'affichage Chloé Picard. | [P-05](#p-05) |
| Mastodon - rpicard5 | Mastodon | <https://mastodon.social/@rpicard5> | rpicard5 | Identité réelle inconnue. | [P-09](#p-09), [P-30](#p-30) |
| Mastodon - s_keller | Mastodon | <https://mastodon.social/@s_keller> | Sandrine Keller | Nom d'affichage Sandrine Keller. | [P-08](#p-08) |
| OSM - apicard1 | OpenStreetMap | <https://www.openstreetmap.org/user/apicard1> | Alain Picard | Même pseudo ; lieux et heures concordants avec les posts Mastodon. | [P-32](#p-32) |
| Pastebin - apicard1 | Pastebin | <https://pastebin.com/u/apicard1> | Alain Picard | Même pseudo (Sherlock) ; compte créé le 03/08/2026. Rattachement probable. | [P-40](#p-40) |
| Pixelfed - sandrine-k | Pixelfed | <https://gram.social/sandrine-k> | Sandrine Keller | Lié depuis Bluesky. | [P-35](#p-35) |
| Site - ufotopia.fr | Web | <https://ufotopia.fr/> | Camille Martin | Serveur administré par Cam_Code_90. | [P-13](#p-13), [P-14](#p-14), [P-15](#p-15) |

<a id="s14"></a>
## 14. Hypothèses H1 à H9

| Hypothèse | Statut |
|---|---|
| [H1 — Camille utilise la voiture](#h1) | ÉTABLIE |
| [H2 — Charles est au courant et couvre](#h2) | ÉTABLIE |
| [H3 — Annabelle se déplace en dormant](#h3) | OUVERTE (faible) |
| [H4 — Alain utilise la voiture le soir](#h4) | OUVERTE |
| [H5 — Chloé utilise la voiture ou sait](#h5) | OUVERTE (faible) |
| [H6 — Jean Benoit sait (témoin)](#h6) | OUVERTE |
| [H7 — rpicard5 détourne l'attention](#h7) | PROBABLE |
| [H8 — Vol de carburant par un réseau extérieur](#h8) | ÉCARTÉE |
| [H9 — Fuite ou panne mécanique](#h9) | ÉCARTÉE |

<a id="h1"></a>
### H1 — Camille utilise la voiture

**Statut : ÉTABLIE**

- **Éléments pour :** Au moins 2 trajets reconnus : l'éclipse du 12/08 (C3 Picasso en v1 du post, aveu, Annabelle a failli porter plainte) et l'hôtel abandonné de Saint-Hippolyte. Permis invalidé depuis 2019 : il conduit sans permis. Il le cache (recadrage de la photo, « Permis B » sur le CV).
- **Éléments contre / limites :** Il dit « les 2 seules et unique fois » mais la cliente décrit des symptômes sur plusieurs mois → d'autres trajets ou d'autres conducteurs.
- **Preuves :**
  - [P-10](#p-10) : Post de l'éclipse : la v1 montre une Citroën C3 Picasso
  - [P-18](#p-18) : ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles
  - [P-20](#p-20) : Lettre 48SI : permis de Camille invalidé depuis 2019
  - [P-22](#p-22) : « Haunted hotel » : hôtel abandonné de Saint-Hippolyte (RN83)
  - [P-06](#p-06) : Camille Martin est le frère de la cliente et n'a pas le permis
  - [P-11](#p-11) : CV « ATS » de Camille : « Permis B »

<a id="h2"></a>
### H2 — Charles est au courant et couvre

**Statut : ÉTABLIE**

- **Éléments pour :** Il évoque la voiture le premier (« la voiture on en parle ? »), reçoit les aveux, partage la lettre de retrait de permis et dit « je garde ca pour moi ».
- **Éléments contre / limites :** —
- **Preuves :**
  - [P-15](#p-15) : IRC #private (09/09) : Cam_Code_90 = Camille, « la voiture on en parle ? »
  - [P-18](#p-18) : ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles
  - [P-19](#p-19) : driftptr = Charles Picard
  - [P-20](#p-20) : Lettre 48SI : permis de Camille invalidé depuis 2019

<a id="h3"></a>
### H3 — Annabelle se déplace en dormant

**Statut : OUVERTE (faible)**

- **Éléments pour :** Traitement (Zolpidem) et crises de somnambulisme. Pourrait expliquer siège/radio/position de la voiture, pas les centaines de km.
- **Éléments contre / limites :** Somnambulisme corroboré par Alain et par Camille (« la nightwlaker », P-18), mais rien ne montre une conduite pendant une crise ; ne peut pas expliquer les centaines de km.
- **Preuves :**
  - [P-25](#p-25) : Annabelle : nouveau traitement (somnifère + antidépresseur) et fatigue
  - [P-26](#p-26) : Crise de somnambulisme rapportée par Alain
  - [P-18](#p-18) : ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles

<a id="h4"></a>
### H4 — Alain utilise la voiture le soir

**Statut : OUVERTE**

- **Éléments pour :** Sorties répétées le soir à Strasbourg (OSM jusqu'à 23:39), ciné plein air à La Wantzenau le 26/08, alibi Meetup contredit, relation probable avec Sandrine. Épouse sous somnifère depuis le 07/08 : voiture disponible le soir.
- **Éléments contre / limites :** Aucune preuve qu'il prend la voiture d'Annabelle (il peut avoir son propre véhicule ou le tram).
- **Preuves :**
  - [P-26](#p-26) : Crise de somnambulisme rapportée par Alain
  - [P-31](#p-31) : Post supprimé d'Alain retrouvé sur la Wayback Machine
  - [P-32](#p-32) : OpenStreetMap : 13 éditions d'Alain, surtout le soir à Strasbourg
  - [P-33](#p-33) : 03/09 : Meetup annoncé, mais photos prises à La Fignette
  - [P-34](#p-34) : Lieux et horaires concordants Alain / Sandrine
  - [P-41](#p-41) : Alain : sorties du soir, dont un ciné plein air à La Wantzenau (26/08)

<a id="h5"></a>
### H5 — Chloé utilise la voiture ou sait

**Statut : OUVERTE (faible)**

- **Éléments pour :** Boost du post « pas de permis » puis 😎 sous l'éclipse de Camille ; déplacements au Donon (28/07) et à Colmar (03–05/08, foire ouverte jusqu'à 1h).
- **Éléments contre / limites :** Aucun moyen de transport visible, aucune preuve de conduite ; « ta soeur a emmené sa voiture au garage » décrit la démarche de la cliente → lapsus probable de Camille.
- **Preuves :**
  - [P-36](#p-36) : Chloé : déplacements et réactions, aucune preuve de conduite
  - [P-18](#p-18) : ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles

<a id="h6"></a>
### H6 — Jean Benoit sait (témoin)

**Statut : OUVERTE**

- **Éléments pour :** Surveille la rue, « note TOUT depuis des mois », a eu accès à la maison pendant les vacances, connaît le serveur de Camille (10/09), vise « quelqu'un dans ma rue » qui poste ses photos juste après ses sorties (Camille ? photo de l'éclipse publiée le lendemain).
- **Éléments contre / limites :** Témoin, pas conducteur ; jamais présent dans #private ni #secret ; la personne visée par « quelqu'un dans ma rue » n'est pas nommée.
- **Preuves :**
  - [P-07](#p-07) : Jean Benoit, voisin, garde les plantes pendant les vacances
  - [P-27](#p-27) : La cliente soupçonne un vol de carburant ; Jean Benoit « note tout »
  - [P-28](#p-28) : Blog « Crayon Éclairé » de Jean Benoit Lehmann
  - [P-29](#p-29) : IRC #general (10/09) : Crayon_eclaire publie son blog

<a id="h7"></a>
### H7 — rpicard5 détourne l'attention

**Statut : PROBABLE**

- **Éléments pour :** Compte tardif, désinformation (vols de métaux en Haute-Savoie présentés comme un réseau local de vol de carburant), photos reprises du web, date d'inauguration fausse, nom incohérent : profil fabriqué. Camille a reconnu créer de faux profils (P-18).
- **Éléments contre / limites :** Auteur non identifié : rien ne relie techniquement ce compte à Camille ou à un autre proche.
- **Preuves :**
  - [P-09](#p-09) : rpicard5 : compte tardif qui se dit cousin·e
  - [P-30](#p-30) : rpicard5 relaie un article hors sujet (vols de métaux en Haute-Savoie)
  - [P-42](#p-42) : rpicard5 : profil fabriqué (photos reprises du web, date fausse)
  - [P-18](#p-18) : ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles

<a id="h8"></a>
### H8 — Vol de carburant par un réseau extérieur

**Statut : ÉCARTÉE**

- **Éléments pour :** N'explique ni les km, ni les pneus, ni le siège, ni la radio, ni la voiture déplacée. Le seul « réseau » cité est hors sujet.
- **Éléments contre / limites :** —
- **Preuves :**
  - [P-01](#p-01) : Mail de mandat de la cliente
  - [P-30](#p-30) : rpicard5 relaie un article hors sujet (vols de métaux en Haute-Savoie)

<a id="h9"></a>
### H9 — Fuite ou panne mécanique

**Statut : ÉCARTÉE**

- **Éléments pour :** Le garagiste n'a rien trouvé (réservoir en parfait état).
- **Éléments contre / limites :** —
- **Preuves :**
  - [P-01](#p-01) : Mail de mandat de la cliente

<a id="s15"></a>
## 15. Pistes secondaires détaillées

### Alain Picard — usage possible de la voiture le soir (H4)

*Source : `evidence/15_alain/NOTES_alain.md`.*

#### Sorties datées (heure de Paris)

| Date | Heure | Lieu | Source |
|---|---|---|---|
| ven. 17/07 | post 00:14 (18/07) « fin de soirée au restaurant à la Krutenau » ; OSM 23:39 Les Opportunistes (Krutenau) | Strasbourg centre | Mastodon 116937621193065811 ; OSM cs 185929964 |
| sam. 18/07 | 18:49 photo café (Café Brant) ; OSM 18:56 Carrefour City av. de la Marseillaise | Strasbourg | Mastodon 116942003583451526 ; cs 185968120 |
| dim. 19/07 | OSM 13:01 (2 commerces) | Strasbourg | cs 186000879 |
| lun. 20/07 | OSM 22:27 Lalibela, avenue de Colmar | Strasbourg (Neudorf) | cs 186081863 |
| mar. 21/07 | OSM 13:15 Pharmacie Lossel-Klein | **Mundolsheim** (domicile) | cs 186109565 |
| ven. 24/07 | OSM 21:18 Origano, rue de la Krutenau | Strasbourg | cs 186313007 |
| ≈ 29/07 → 03/08 | aucune édition OSM ; post supprimé du 30/07 « déconnecter un peu du boulot » ; 04/08 « Dur de reprendre après une bonne pause » | vacances | Wayback ; Mastodon 117036506213340773 |
| sam. 08/08 | OSM 14:12 Purattu | Strasbourg | cs 187131047 |
| sam. 15/08 | OSM 15:51 et 16:21 | Strasbourg | cs 187489910, 187491221 |
| mer. 19/08 | OSM 19:14 Bistrot des Copains, quai Finkwiller | Strasbourg | cs 187702442 |
| jeu. 20/08 | OSM 15:26 | Strasbourg | cs 187744024 |
| mer. 26/08 | Alain partage à 18:27 le « Ciné plein air — Mamma Mia » : 26/08, 19h, film à la nuit tombée (~21h), **Espace Jean-Claude Klein, La Wantzenau** | La Wantzenau (commune voisine, sortie de nuit) | Mastodon 117162747258290308 ; jds.fr (WebFetch 06/12) |
| lun. 31/08 | OSM 22:24 Au petit tonnelier | Strasbourg (Petite France) | cs 188328872 |
| nuit 30→31/08 | Alain dit à Annabelle qu'elle a fait une crise de somnambulisme | domicile | Mastodon 117191363673219156 |
| mar. 01/09 | OSM 22:37 Drunky Stork | Strasbourg (Petite France) | cs 188388580 |
| jeu. 03/09 | Meetup annoncé 19h–21h ; 20:45 photos à La Fignette | Strasbourg (Petite France) | P-33 |

NB : l'heure d'une édition OSM est l'heure d'envoi, pas forcément l'heure de présence sur place (« local knowledge »).

#### Analyse
- Alain sort très régulièrement le soir dans le centre de Strasbourg (≈ 10 km de Mundolsheim), parfois tard (22:24 à 23:39), et a repéré une sortie de nuit à La Wantzenau.
- La cliente « ne conduit presque pas », prend le bus (06/08) et est sous somnifère depuis le 07/08 : une voiture disponible le soir, conductrice endormie.
- Le somnambulisme est rapporté par Alain (P-26) **et** évoqué indépendamment par Camille dans #secret (« entre les médocs et la nightwlaker », P-18) : il est corroboré, ce qui affaiblit l'idée d'un récit inventé par Alain. (Correction du 06/12, remarque de l'enquêteur.)
- **Aucune source ne montre Alain dans la voiture d'Annabelle** (pas de photo du véhicule, pas d'aveu). On ignore s'il possède son propre véhicule et quels transports il utilise.
→ Hypothèse H4 renforcée, toujours NON ÉTABLIE.

### Chloé Picard — approfondissement (H5)

*Source : `evidence/14_chloe/NOTES_chloe.md`.*

#### Posts Mastodon (heure de Paris = UTC+2)

| Date | Post | Lieu / analyse | Méthode |
|---|---|---|---|
| 28/07 11:28 | « Randonnée time !!! » (photo de groupe, 5 jeunes) | **Temple du Donon** (Grandfontaine, Bas-Rhin), ≈ 60 km de Mundolsheim | Google Lens : « ressemble au Temple du Donon » + nombreuses correspondances visuelles (Visit Alsace, Wikipédia Musée du Donon, Tripadvisor « Temple du Donon (Grandfontaine) »). L'aperçu IA de Lens note que l'image semble retouchée/générée. |
| 28/07 11:38 | « Ouiiiiii !!! » sous « Bientôt les vacances avec ma famille » (21/07) | — | — |
| 03/08 12:10 | photo à la FAV (« Alsace Rocks! », verre de vin) ; texte « La détente avant le rush de demain soir !!! 🍷 » ajouté le 04/08 14:37 | Foire aux Vins d'Alsace, Parc des Expositions de Colmar (≈ 75 km) | panneau visible « FAV COLMAR » |
| 04/08 14:03 | « Prête pour le rush ! Retrouvez moi ce soir au stand "L'atelier du burger" » | badge « Foire aux Vins d'Alsace – TECHNIQUE – ABCDEFG – ROAD – 04/08/2026 » | lecture de l'image |
| 05/08 12:39 | « Équipe de choc … à l'Atelier du Burger pour cette FAV 2026 » | stand burger | — |
| 10/08 16:19 | « C'est fait !!! … cursus "Mode" en septembre 2026 … L'année prochaine, ce sera moi !! Et pas dans le public » | **défilé DNMADE de l'ORT Strasbourg**, Aula du Palais universitaire | Google Lens (aperçu IA + correspondances ORT France, DNA) → capture lens_defile_ORT_capture.jpg |
| 15/08 11:22–11:23 | boost du post d'Annabelle « il n'est pas titulaire du permis de conduire » puis « 😎 » sous l'éclipse de Camille | — | — |
| 27/08, 30/08 | affiche FARSE (festival des arts de la rue, Strasbourg, 28–30/08) ; « Incroyable !! 🔥 » (spectacle de nuit) | Strasbourg | lecture de l'affiche |

#### Modifications de posts
- 04/08 : image v1 (jpg 600×800) remplacée à 14:34 par la même photo du badge en meilleure qualité (png 1792×2390).
- 05/08 : image v1 remplacée le 09/08 par la même scène recadrée.
- 03/08 : texte ajouté après coup (04/08 14:37).
→ **Correction** : ces remplacements ne cachent rien (mêmes images). La mention « images remplacées » de P-36 ne doit pas être présentée comme un indice.

#### FAV 2026 (source ouverte)
- Du 31/07 au 09/08/2026, portes ouvertes de 11h à 1h du matin (JDS). Mardi 04/08 : concert de Gims (= le « rush de demain soir » annoncé le 03/08).
- Conséquence : un service jusqu'à la fermeture se termine vers 1h du matin à ≈ 75 km de Mundolsheim. Moyen de transport de Chloé : **inconnu** (non établi).

#### Comptes hors Mastodon (Sherlock « chloepicard », « chloe_picard »)
- Pinterest (2022–2024), WordPress « Chloé Picard Photography », Substack (2024–2025), TikTok, etc. : antérieurs à 2026 → homonymes réels, non exploités. Les autres « trouvés » sont des faux positifs habituels.

#### Point « ta soeur a emmené sa voiture au garage » (#secret)
- Phrase de Camille à Charles, suivie de « à cause de la conso d'essence, usage prématuré » : elle décrit exactement la démarche de la cliente (mail : « I took the car to the garage »). Lecture la plus probable : lapsus de Camille (sa sœur à lui = Annabelle). Elle n'implique pas Chloé.

#### Bilan
- Aucun élément ne montre que Chloé conduit ni qu'elle a pris la voiture.
- Indices de connaissance : boost « pas de permis » + 😎 sous l'éclipse (15/08).
- Déplacements notables : Donon (28/07), Colmar (03–05/08, service jusqu'à 1h possible).

### Jean Benoit Lehmann — ce qu'il sait (H6)

*Source : `evidence/16_jean_benoit/NOTES_jean_benoit.md`.*

#### Faits sourcés
- Voisin de la cliente ; propose le 21/07 de « garder vos plantes » pendant les vacances de la famille → accès à la maison pendant l'absence (≈ 29/07–03/08) [P-07].
- 07/09 : « Surveille bien ta rue la nuit, note les allées et venues. Moi je note TOUT depuis des mois. » [P-27]
- Blog « Crayon Éclairé » (3 articles, inchangé au 06/12 : sitemap identique) [P-28] :
  - 27/08 Linky : il sait repérer « quand la maison est VIDE » ;
  - 04/09 téléphone : « les gens qui laissent tout activé ET qui postent leurs photos en ligne juste après […] (Suivez mon regard, je connais quelqu'un dans ma rue…) ».
- IRC ufotopia : 10/09 22:41 (heure de Paris), « Crayon_eclaire » rejoint automatiquement les 10 salons publics, poste le lien de son blog dans #general et repart 53 s plus tard. Il n'apparaît **jamais** dans #private ni #secret : en septembre, seuls Cam_Code_90, driftptr et Ell1maCipher y sont [P-29].
- Mastodon : suit seulement apicard1 et annabelle_67 ; compte créé le 21/07.

#### Remarque de méthode
- Son masque d'hôte IRC (kkk9r7iwfs8hg.irc) est partagé par plusieurs pseudos anonymes « userXXXX » qui se répondent entre eux dans les salons publics (10–11/09) puis réapparaissent en novembre. Une même origine de connexion pour des figurants n'identifie personne : **non exploité** pour attribuer d'autres messages à Jean Benoit.

#### Analyse
- Il observe la rue depuis des mois et le revendique : il est le témoin le plus probable des allées et venues de la voiture.
- « quelqu'un dans ma rue » qui publie ses photos juste après ses sorties : candidats plausibles, sans preuve → Camille (photo de l'éclipse publiée le lendemain matin, 13/08), Annabelle, Chloé, Alain.
- Il connaît le serveur de Camille (ufotopia) dès le 10/09, au lendemain des aveux, sans trace qu'il ait lu les salons privés.
→ Catégorie « au courant » **probable mais non établie** ; aucune preuve qu'il ait conduit ou aidé.

### « rpicard5 » — un profil fabriqué (H7)

*Source : `evidence/17_rpicard5/NOTES_rpicard5.md`.*

#### Faits
- Compte Mastodon créé le 23/11/2026 ; 5 publications le 23/11 entre 11:19 et 11:30 (heure de Paris), plus rien ensuite. Client « Web ». Suit : annabelle_67, apicard1, charles_pi, chloepicard, camille_martin_90, JeanBenoit. Avatar : portrait d'homme, aucune correspondance (Lens) ; pas d'identification de visage tentée.
- 11:19 : réponse à Annabelle **et** à Jean Benoit (les deux seuls à avoir parlé de vol de carburant, 05 et 07/09) avec un article France 3 : « c'est un vrai réseau qui tourne dans la région […] Tu crois que c'est les mêmes qui rodent dans le quartier ?? ». L'affaire citée = vols de métaux en Haute-Savoie (P-30).
- 11:22 « Au bar avec ma cousine !! @annabelle_67 » : **Google Lens, correspondances exactes** → photo promotionnelle du bar La Mandragore (Strasbourg), déjà en ligne sur Pinterest (04/02/2016), Student Factory (28/12/2023), Privateaser, le site du bar, Restaurant Guru. Ce n'est pas une photo personnelle.
- 11:24 « Présent à l'ouverture du cinéma en juin dernier » : **correspondance exacte** avec la photo d'un article Pokaa du 17/04/2023. Le Cosmos a été inauguré le vendredi 2 juin **2023** (strasbourg.eu, 03/06/2023) : « juin dernier » (= juin 2026) est faux.
- 11:29 et 11:30 : deux posts de remplissage (chat roux, golden retriever), sans image.
- Incohérence de nom : se présente comme cousin·e d'Annabelle, née MARTIN (sœur de Camille MARTIN), mais porte le nom PICARD (celui du mari).

#### Analyse
- Profil fabriqué : photos reprises du web, affirmation datée fausse, publications en rafale, apparition plus de deux mois après les faits.
- But apparent : orienter la cliente (et le voisin qui la pousse à surveiller la rue) vers une bande extérieure de « voleurs de carburant ».
- Auteur : inconnu. Hypothèse : un proche qui veut détourner les soupçons ; Camille a reconnu dans #secret créer « 1, 2 plusieurs profils » pour mettre en scène de fausses attaques (P-18) → mode opératoire compatible, **non prouvé**.

<a id="s16"></a>
## 16. Piste hors mandat : Alain et Sandrine Keller

Histoire annexe sans lien démontré avec le véhicule : relation probable entre Alain PICARD et Sandrine KELLER, chargée de projet localisation (même secteur que lui). Conformément à la consigne, elle a été retirée du rapport remis à la cliente, mais conservée dans le dossier. Fil suivi : @annabelle_67 → @apicard1 → Wayback CDX → post supprimé et réponse de Sandrine (P-31) → pseudo secondaire annoncé dans sa bio (P-08) → Sherlock → Bluesky / Pixelfed (P-35) → recoupement des lieux et horaires (P-34).

- **[P-08](#p-08) — Sandrine Keller : profil et pseudo secondaire** (Établi) : Compte créé le 13/07/2026. « Chargée de projet localisation », freelance depuis 2018, bio qui annonce un second pseudo : @san-keller (pivot vers P-35).
- **[P-31](#p-31) — Post supprimé d'Alain retrouvé sur la Wayback Machine** (Établi) : Post supprimé : « Ça fait du bien de déconnecter un peu du boulot. Mais qui est sur Mastodon fin juillet ? » + selfie. Sandrine : « ça te va bien, et mes photos tu as aimé ? 🤭 » ; Alain : « Elles sont très bien, ça m'a fait très plaisir ! » (réponse toujours en ligne). Seule suppression détectée sur tous les comptes.
- **[P-34](#p-34) — Lieux et horaires concordants Alain / Sandrine** (Probable) : 01/09 : Sandrine poste à 20:35 une terrasse flottante identifiée comme « Le Lavoir » (sur l'Ill) ; à 22:37 Alain modifie la fiche OSM du Drunky Stork (Petite France). Même quartier, même soir. Pas de photo commune : co-présence non prouvée.
- **[P-35](#p-35) — Sandrine : Bluesky et Pixelfed (pseudo san-keller / sandrine-k)** (Établi) : Comptes créés le même jour que Mastodon (13/07/2026) ; Bluesky renvoie vers Pixelfed. Photos de voyage et de Strasbourg (kougelhopfs « fin de journée au centre » le 18/07).

Impact sur la question du mandat : cette relation explique une partie des sorties du soir d'Alain (H4) sans prouver qu'il utilise la voiture. Le détail de chaque pièce (source, méthode, fichiers, images) est en annexe A.

<a id="s17"></a>
## 17. Impasses, rabbit holes et pistes écartées

| Piste | Résultat | Trace |
|---|---|---|
| Métadonnées EXIF des photos | Supprimées par Mastodon (vérifié sur 6 JPG et les PNG) | journal, maj 2 |
| QR code du badge FAV de Chloé | Non décodable (image générée) | journal |
| pastebin.com/u/apicard1 | Spam crypto, homonyme ou bot → écarté | journal |
| Sherlock sur tous les pseudos | Faux positifs et homonymes réels → écartés | [P-39](#p-39) |
| Instagram (pages publiques) | Comptes absents ou homonymes ; « post insta » de Camille introuvable | journal, maj 10 |
| Sous-domaines ufotopia.fr | ≈ 40 leurres identiques, ≈ 20 muets ; e1m1 (Doom), anomaly (jeu de la vie), index (textfiles) = décor | [P-14](#p-14) |
| Chemins /f/u/z/z/i/n/g du terminal | Piège anti-fuzzing → non suivi | [P-13](#p-13) |
| Vidéo du .onion | Identique à 11B-X-1371 → probable rabbit hole | [P-37](#p-37) |
| « pastebin » de Camille | Introuvable sans lien complet | [P-38](#p-38) |
| Géolocalisation du champ de l'éclipse | Coucher du soleil à l'ONO, aucun repère identifiable | journal, maj 5 |
| Salons IRC publics | Figurants anonymes, à part Crayon_eclaire | [P-29](#p-29) |
| @asta56 | Compte vide créé le 16/11, une publication supprimée (dernière activité 24/11), captures Wayback postérieures → rien d'exploitable | journal, maj 22 |
| @TraductionsAllemand, Dvurechensky | Vraies personnes → non creusés | journal |

<a id="s18"></a>
## 18. Pistes ouvertes

- **Autres personnes impliquées ?** (conducteurs, complices ou personnes au courant) : [H4 Alain utilise la voiture le soir](#h4), [H5 Chloé utilise la voiture ou sait](#h5), [H6 Jean Benoit sait (témoin)](#h6), [H7 rpicard5 détourne l'attention](#h7), [H3 Annabelle se déplace en dormant](#h3).
- **« 2 seules fois » contre « plusieurs mois »** : les aveux de Camille n'expliquent pas toute la surconsommation.
- **« ta soeur a emmené sa voiture au garage »** (Camille à Charles) : décrit la démarche de la cliente (conso, usure) → lapsus probable de Camille ; ne vise pas Chloé ([P-36](#p-36)).
- **Contenu du pastebin apicard1** (Alain, créé le 03/08) : aucun paste public ([P-40](#p-40)).
- **« le poste insta »** cité par Charles : introuvable.
- **« pastebin »** de Camille : aucun lien ([P-38](#p-38)).
- **Vidéo .onion** : probablement un rabbit hole ([P-37](#p-37)).
- **Identité de rpicard5** et de **asta56**.

<a id="s19"></a>
## 19. Chronologie consolidée

*Heure de Paris ; inclut les éléments hors mandat.*

| Date | Événement | Preuve |
|---|---|---|
| 2019-12-09 | Permis de Camille invalidé (solde nul) | [P-20](#p-20) |
| 2026-06-25 | Annabelle crée son compte ; « En rando avec mon mari » | [P-02](#p-02) |
| 2026-07-13 | Sandrine crée Mastodon, Bluesky et Pixelfed | [P-35](#p-35) |
| 2026-07-17 → 20 | Charles annonce un « stage » (en réalité freelance) | [P-23](#p-23) |
| 2026-07-17 → 09-01 | Alain : 13 éditions OSM, surtout le soir à Strasbourg | [P-32](#p-32) |
| 2026-07-21 | Jean Benoit propose de garder les plantes pendant les vacances | [P-07](#p-07) |
| 2026-07-22 | Création du GitHub Cam-Code-90 | [P-16](#p-16) |
| 2026-07-28 | Chloé au Temple du Donon (randonnée) | [P-36](#p-36) |
| 2026-07-28 → 08-03 | Charles sans vélo | [P-24](#p-24) |
| 2026-07-30 | Post d'Alain supprimé ; « mes photos tu as aimé ? » (Sandrine) | [P-31](#p-31) |
| 2026-08-03 → 05 | Chloé au stand de la FAV, Colmar | [P-36](#p-36) |
| 2026-08-03 | Création du compte pastebin apicard1 | [P-40](#p-40) |
| 2026-08-04 | Retour de vacances d'Annabelle et Alain | [P-02](#p-02) |
| 2026-08-07 | Annabelle : « Nouveau traitement » (Zolpidem, Sertraline) | [P-25](#p-25) |
| 2026-08-12 soir | Éclipse : Camille prend la voiture ; Annabelle a failli porter plainte | [P-18](#p-18) |
| 2026-08-12 | Création de 3ll1maCipher (faux pirate) | [P-21](#p-21) |
| 2026-08-13 11:31 | Post de l'éclipse, v1 avec la C3 Picasso | [P-10](#p-10) |
| 2026-08-14 10:55 → 11:17 | Offre d'emploi de Camille → recadrage de la photo → « pas titulaire du permis » | [P-06](#p-06) |
| 2026-08-15 | Chloé booste le post « pas de permis » et répond 😎 à l'éclipse | [P-36](#p-36) |
| 2026-08-21 | Enregistrement du domaine ufotopia.fr | [P-14](#p-14) |
| 2026-08-26 | Alain partage un ciné plein air à La Wantzenau (soir) | [P-41](#p-41) |
| 2026-08-30/31 | Crise de somnambulisme rapportée par Alain | [P-26](#p-26) |
| 2026-09-01 | Sandrine au Lavoir 20:35 ; Alain édite le Drunky Stork 22:37 | [P-34](#p-34) |
| 2026-09-03 | Meetup annoncé, Alain photographié à La Fignette | [P-33](#p-33) |
| 2026-09-04 | Blog de Jean Benoit : « je connais quelqu'un dans ma rue » | [P-28](#p-28) |
| 2026-09-05 | Annabelle soupçonne un vol de carburant | [P-27](#p-27) |
| 2026-09-07 | Jean Benoit : « je note TOUT depuis des mois » | [P-27](#p-27) |
| 2026-09-09 23:19 | #private : « la voiture on en parle ? » | [P-15](#p-15) |
| 2026-09-09 23:52 → 00:29 | #secret : aveux de Camille, Charles garde le secret | [P-18](#p-18) |
| 2026-09-10 22:41 | Crayon_eclaire poste son blog dans #general | [P-29](#p-29) |
| ≈ 2026-10 | LinkedIn : Camille se plaint de tentatives de connexion | [P-12](#p-12) |
| 2026-11-23 | rpicard5 apparaît et relaie un faux « réseau » | [P-30](#p-30) |
| 2026-11-23 | rpicard5 : photos reprises du web, fausse date | [P-42](#p-42) |

<a id="s20"></a>
## 20. Mindmap

La mindmap est un coffre Obsidian (`mindmap/`, ouvrir la racine du dépôt comme coffre ; point d'entrée `mindmap/00 Affaire Picard.md`). Elle contient une note par personne (8), par compte (24), par preuve (42), par hypothèse (9) et 7 notes de méthodologie ; la vue visuelle est le canvas `mindmap/Affaire Picard.canvas`, exporté ci-dessous (version du commit `59a3604`).

![Mindmap — export du canvas « Affaire Picard »](<mindmap/export/mindmap_affaire_picard.png>)

Lecture : une colonne par personne avec ses preuves P-xx (vert = établi, jaune = probable / indice / à vérifier, gris = hors mandat), les fiches de Camille et de Charles encadrées en rouge (implication établie), la chaîne des pivots du fil principal et une frise chronologique (violet / cyan). Les flèches partant de la voiture donnent le rôle de chaque personne (a conduit, sait et couvre, témoin ?, détourne les soupçons, usage le soir ?). Le détail de chaque P-xx est en annexe A.

---

<a id="annexe-a"></a>
# Annexe A — Registre complet des preuves (P-01 à P-42)

Chaque preuve indique ce que la source montre, son niveau de confiance, l'adresse d'origine, la méthode, la date de collecte et les fichiers archivés dans `evidence/` (chemins relatifs à la racine du dépôt). Les pièces P-08, P-31, P-34 et P-35 sont hors mandat (absentes de la partie I).

| ID | Élément | Fiabilité |
|---|---|---|
| [P-01](#p-01) | Mail de mandat de la cliente | Déclaratif (source primaire) |
| [P-02](#p-02) | Compte Mastodon de la cliente (point de départ) | Établi |
| [P-03](#p-03) | Alain Picard est le mari de la cliente | Établi |
| [P-04](#p-04) | Charles Picard est le fils du couple | Établi |
| [P-05](#p-05) | Chloé Picard est la fille du couple | Établi |
| [P-06](#p-06) | Camille Martin est le frère de la cliente et n'a pas le permis | Établi |
| [P-07](#p-07) | Jean Benoit, voisin, garde les plantes pendant les vacances | Établi |
| [P-08](#p-08) | Sandrine Keller : profil et pseudo secondaire *(hors mandat)* | Établi |
| [P-09](#p-09) | rpicard5 : compte tardif qui se dit cousin·e | Établi (faits) / identité inconnue |
| [P-10](#p-10) | Post de l'éclipse : la v1 montre une Citroën C3 Picasso | Établi |
| [P-11](#p-11) | CV « ATS » de Camille : « Permis B » | Établi |
| [P-12](#p-12) | LinkedIn : Camille se plaint de tentatives de connexion | Établi |
| [P-13](#p-13) | ufotopia.fr : clé du salon #private en clair dans script.js | Établi |
| [P-14](#p-14) | crt.sh : l'hôte irc.ufotopia.fr | Établi |
| [P-15](#p-15) | IRC #private (09/09) : Cam_Code_90 = Camille, « la voiture on en parle ? » | Établi |
| [P-16](#p-16) | GitHub Cam-Code-90 : dépôt « IRC ufotopia.fr » | Établi |
| [P-17](#p-17) | Commit d62f0e2 : la clé de #secret a fuité dans un .env | Établi |
| [P-18](#p-18) | ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles | Établi (cas limite d'accès, voir Méthodologie) |
| [P-19](#p-19) | driftptr = Charles Picard | Établi |
| [P-20](#p-20) | Lettre 48SI : permis de Camille invalidé depuis 2019 | Établi |
| [P-21](#p-21) | 3ll1maCipher : le faux « pirate », relié à ufotopia.fr | Établi |
| [P-22](#p-22) | « Haunted hotel » : hôtel abandonné de Saint-Hippolyte (RN83) | Probable |
| [P-23](#p-23) | Charles : « stage » d'été en réalité freelance | Probable |
| [P-24](#p-24) | Charles sans vélo du 28/07 au 03/08 | Indice |
| [P-25](#p-25) | Annabelle : nouveau traitement (somnifère + antidépresseur) et fatigue | Établi |
| [P-26](#p-26) | Crise de somnambulisme rapportée par Alain | Établi (récit rapporté) |
| [P-27](#p-27) | La cliente soupçonne un vol de carburant ; Jean Benoit « note tout » | Établi |
| [P-28](#p-28) | Blog « Crayon Éclairé » de Jean Benoit Lehmann | Établi |
| [P-29](#p-29) | IRC #general (10/09) : Crayon_eclaire publie son blog | Établi |
| [P-30](#p-30) | rpicard5 relaie un article hors sujet (vols de métaux en Haute-Savoie) | Établi |
| [P-31](#p-31) | Post supprimé d'Alain retrouvé sur la Wayback Machine *(hors mandat)* | Établi |
| [P-32](#p-32) | OpenStreetMap : 13 éditions d'Alain, surtout le soir à Strasbourg | Établi |
| [P-33](#p-33) | 03/09 : Meetup annoncé, mais photos prises à La Fignette | Établi |
| [P-34](#p-34) | Lieux et horaires concordants Alain / Sandrine *(hors mandat)* | Probable |
| [P-35](#p-35) | Sandrine : Bluesky et Pixelfed (pseudo san-keller / sandrine-k) *(hors mandat)* | Établi |
| [P-36](#p-36) | Chloé : déplacements et réactions, aucune preuve de conduite | Indice |
| [P-37](#p-37) | Vidéo du .onion = vidéo « 11B-X-1371 » sans ajout | Établi (résultat négatif) |
| [P-38](#p-38) | Recherches du « pastebin » de Camille : rien | Établi (résultat négatif) |
| [P-39](#p-39) | Sherlock : un seul vrai résultat (san-keller) | Établi (résultat négatif) |
| [P-40](#p-40) | Pastebin apicard1 : compte créé le 03/08/2026, sans paste public | Indice |
| [P-41](#p-41) | Alain : sorties du soir, dont un ciné plein air à La Wantzenau (26/08) | Indice |
| [P-42](#p-42) | rpicard5 : profil fabriqué (photos reprises du web, date fausse) | Établi (faits) / auteur inconnu |

<a id="p-01"></a>
### P-01 — Mail de mandat de la cliente

- **Ce que la source montre :** Surconsommation de diesel depuis plusieurs mois, pneus usés, kilométrage anormal, siège conducteur déréglé, radio sur une autre station, voiture garée ailleurs. Le garagiste n'a trouvé aucune fuite. Plusieurs personnes vivent sous le même toit.
- **Fiabilité :** Déclaratif (source primaire) · **Date des faits :** — · **Collecte :** 2026-12-01
- **Personnes :** Annabelle Picard
- **Source :** Courriel de Mme Annabelle PICARD au cabinet PI_Tech (fourni avec le mandat)
- **Méthode / outil :** Lecture du mandat ; extraction des symptômes et du point de départ (signature : https://mastodon.social/@annabelle_67).
- **Fichiers archivés :** [evidence/00_mandat/mail_client.png](<evidence/00_mandat/mail_client.png>)

![P-01 — mail_client.png](<evidence/00_mandat/mail_client.png>)

<a id="p-02"></a>
### P-02 — Compte Mastodon de la cliente (point de départ)

- **Ce que la source montre :** Compte créé le 25/06/2026, bio « J'aime ma famille et les beaux arts ». Ses abonnés et abonnements donnent l'entourage : apicard1, charles_pi, chloepicard, camille_martin_90, JeanBenoit, s_keller, rpicard5, asta56.
- **Fiabilité :** Établi · **Date des faits :** 2026-06-25 · **Collecte :** 2026-12-02
- **Personnes :** Annabelle Picard
- **Source :** <https://mastodon.social/@annabelle_67> ; <https://mastodon.social/api/v1/accounts/lookup?acct=annabelle_67>
- **Méthode / outil :** API publique Mastodon sans connexion : lookup, statuses, followers, following, puis /statuses/:id/history pour chaque post édité.
- **Fichiers archivés :** [evidence/01_mastodon/annabelle_67.json](<evidence/01_mastodon/annabelle_67.json>) ; `evidence/01_mastodon/mastodon_export_lisible.md` ; [evidence/10_divers/script_dump_mastodon.py](<evidence/10_divers/script_dump_mastodon.py>)

<a id="p-03"></a>
### P-03 — Alain Picard est le mari de la cliente

- **Ce que la source montre :** « En rando avec mon mari » (25/06) ; « Mon très cher mari @apicard1 » (31/08). Bio d'apicard1 : traducteur technique FR/EN, freelance.
- **Fiabilité :** Établi · **Date des faits :** 2026-06-25 / 2026-08-31 · **Collecte :** 2026-12-02
- **Personnes :** Alain Picard, Annabelle Picard
- **Source :** <https://mastodon.social/@annabelle_67/116811193416751820> ; <https://mastodon.social/@annabelle_67/117191363673219156> ; <https://mastodon.social/@apicard1>
- **Méthode / outil :** Lecture des posts et des mentions.
- **Fichiers archivés :** [evidence/01_mastodon/annabelle_67.json](<evidence/01_mastodon/annabelle_67.json>) ; [evidence/01_mastodon/apicard1.json](<evidence/01_mastodon/apicard1.json>)

<a id="p-04"></a>
### P-04 — Charles Picard est le fils du couple

- **Ce que la source montre :** Bio « Dev & étudiant » ; Chloé lui répond « Bravo frangin ❤️ » (28/07). Dans #secret, Charles (driftptr) parle d'Annabelle comme de « ma mère ».
- **Fiabilité :** Établi · **Date des faits :** 2026-07-28 · **Collecte :** 2026-12-02
- **Personnes :** Charles Picard, Chloé Picard
- **Source :** <https://mastodon.social/@charles_pi> ; <https://mastodon.social/@chloepicard/116996736332616767> ; <https://www.doyoubuzz.com/picard-charles>
- **Méthode / outil :** Lecture des réponses entre comptes ; recoupement avec P-18 (driftptr = Charles parle de « ma mère »).
- **Fichiers archivés :** [evidence/01_mastodon/charles_pi.json](<evidence/01_mastodon/charles_pi.json>) ; [evidence/01_mastodon/chloepicard.json](<evidence/01_mastodon/chloepicard.json>)

<a id="p-05"></a>
### P-05 — Chloé Picard est la fille du couple

- **Ce que la source montre :** Étudiante en mode (cursus « Mode » en septembre 2026). Annabelle : « Tellement fière de toi ». Chloé répond « Ouiiiiii » à « Bientôt les vacances avec ma famille ».
- **Fiabilité :** Établi · **Date des faits :** 2026-08-10 / 2026-08-13 · **Collecte :** 2026-12-02
- **Personnes :** Chloé Picard, Annabelle Picard
- **Source :** <https://mastodon.social/@chloepicard/117071647799091914> ; <https://mastodon.social/@annabelle_67/117090102354326963> ; <https://mastodon.social/@chloepicard/116996930500565189>
- **Méthode / outil :** Lecture des posts et réponses.
- **Fichiers archivés :** [evidence/01_mastodon/chloepicard.json](<evidence/01_mastodon/chloepicard.json>)

<a id="p-06"></a>
### P-06 — Camille Martin est le frère de la cliente et n'a pas le permis

- **Ce que la source montre :** 14/08 11:17 (Paris) : Annabelle relaie l'offre d'emploi de Camille : « Mon frère est actuellement en recherche d'emploi […] À noter qu'il n'est pas titulaire du permis de conduire. »
- **Fiabilité :** Établi · **Date des faits :** 2026-08-14 · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin, Annabelle Picard
- **Source :** <https://mastodon.social/@annabelle_67/117093110551078546> ; <https://mastodon.social/@camille_martin_90/117093023570288092>
- **Méthode / outil :** Lecture d'un post citant (quote) l'offre d'emploi de Camille.
- **Fichiers archivés :** [evidence/01_mastodon/annabelle_67.json](<evidence/01_mastodon/annabelle_67.json>) ; [evidence/01_mastodon/camille_martin_90.json](<evidence/01_mastodon/camille_martin_90.json>)

<a id="p-07"></a>
### P-07 — Jean Benoit, voisin, garde les plantes pendant les vacances

- **Ce que la source montre :** « je viens garder vos plantes ? » / « Mais avec plaisirs !! » / « c'est toujours un plaisir de rendre service a ses voisins » : il a accès à la maison pendant les vacances de la famille (retour le 04/08).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-21 · **Collecte :** 2026-12-02
- **Personnes :** Jean Benoit Lehmann, Annabelle Picard
- **Source :** <https://mastodon.social/@annabelle_67/116959339699638394> ; <https://mastodon.social/@JeanBenoit/116959375636488211> ; <https://mastodon.social/@JeanBenoit/116959651017314108>
- **Méthode / outil :** Lecture du fil de réponses.
- **Fichiers archivés :** [evidence/01_mastodon/JeanBenoit.json](<evidence/01_mastodon/JeanBenoit.json>)

<a id="p-08"></a>
### P-08 — Sandrine Keller : profil et pseudo secondaire *(hors mandat)*

- **Ce que la source montre :** Compte créé le 13/07/2026. « Chargée de projet localisation », freelance depuis 2018, bio qui annonce un second pseudo : @san-keller (pivot vers P-35).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-13 · **Collecte :** 2026-12-02
- **Personnes :** Sandrine Keller
- **Source :** <https://mastodon.social/@s_keller>
- **Méthode / outil :** API Mastodon (profil).
- **Fichiers archivés :** [evidence/01_mastodon/s_keller.json](<evidence/01_mastodon/s_keller.json>)
- **Note :** élément annexe, sans lien avec le véhicule ; non repris dans le rapport remis à la cliente (partie I).

<a id="p-09"></a>
### P-09 — rpicard5 : compte tardif qui se dit cousin·e

- **Ce que la source montre :** Compte créé le 23/11/2026, 5 posts le même jour en 11 minutes. « Au bar avec ma cousine !! @annabelle_67 ». Lens : bar = La Mandragore (1 rue de la Grange, Strasbourg) ; cinéma = Le Cosmos (ex-Odyssée), Strasbourg.
- **Fiabilité :** Établi (faits) / identité inconnue · **Date des faits :** 2026-11-23 · **Collecte :** 2026-12-02
- **Personnes :** rpicard5
- **Source :** <https://mastodon.social/@rpicard5> ; <https://mastodon.social/@rpicard5/117665257039451325> ; <https://mastodon.social/@rpicard5/117665266356584363>
- **Méthode / outil :** API Mastodon ; Google Lens sur les 2 photos.
- **Fichiers archivés :** [evidence/01_mastodon/rpicard5.json](<evidence/01_mastodon/rpicard5.json>) ; [evidence/01_mastodon/media/rpicard5/2026-11-23_117665257039451325_09bc316fde5817b4.png](<evidence/01_mastodon/media/rpicard5/2026-11-23_117665257039451325_09bc316fde5817b4.png>) ; [evidence/01_mastodon/media/rpicard5/2026-11-23_117665266356584363_ef04d23f9fd2a839.png](<evidence/01_mastodon/media/rpicard5/2026-11-23_117665266356584363_ef04d23f9fd2a839.png>)

![P-09 — 2026-11-23_117665257039451325_09bc316fde5817b4.png](<evidence/01_mastodon/media/rpicard5/2026-11-23_117665257039451325_09bc316fde5817b4.png>)

![P-09 — 2026-11-23_117665266356584363_ef04d23f9fd2a839.png](<evidence/01_mastodon/media/rpicard5/2026-11-23_117665266356584363_ef04d23f9fd2a839.png>)

<a id="p-10"></a>
### P-10 — Post de l'éclipse : la v1 montre une Citroën C3 Picasso

- **Ce que la source montre :** « Petit spot caché pour l'éclipse, il n'y avait personne » (#EclipseEnSolo). 6 versions : v1 (13/08 11:31) contient une C3 Picasso bleue presque entière en bord de champ ; v3/v4 (14/08 10:14) recadrage ; v5 (14/08 11:07) voiture presque coupée. Le recadrage a lieu 12 min après son offre d'emploi et 10 min avant le post d'Annabelle « pas titulaire du permis ».
- **Fiabilité :** Établi · **Date des faits :** 2026-08-12 (soir) / posté le 2026-08-13 · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://mastodon.social/@camille_martin_90/117087499927713454> ; <https://mastodon.social/api/v1/statuses/117087499927713454/history> ; <https://files.mastodon.social/media_attachments/files/117/087/489/669/665/211/original/b0ba8d736f2fe89c.png> ; <https://lens.google.com/uploadbyurl?url=>(URL de l image v1)
- **Méthode / outil :** Historique des modifications Mastodon (/api/v1/statuses/:id/history) ; téléchargement de chaque version des médias ; Google Lens pour le modèle.
- **Fichiers archivés :** [evidence/01_mastodon/media/camille_martin_90/EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png](<evidence/01_mastodon/media/camille_martin_90/EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png>) ; [evidence/01_mastodon/media/camille_eclipse_v1_C3.png](<evidence/01_mastodon/media/camille_eclipse_v1_C3.png>) ; [evidence/01_mastodon/camille_eclipse_v1_zoom_C3.png](<evidence/01_mastodon/camille_eclipse_v1_zoom_C3.png>) ; [evidence/01_mastodon/camille_martin_90.json](<evidence/01_mastodon/camille_martin_90.json>)

![P-10 — EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png](<evidence/01_mastodon/media/camille_martin_90/EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png>)

![P-10 — camille_eclipse_v1_C3.png](<evidence/01_mastodon/media/camille_eclipse_v1_C3.png>)

![P-10 — camille_eclipse_v1_zoom_C3.png](<evidence/01_mastodon/camille_eclipse_v1_zoom_C3.png>)

<a id="p-11"></a>
### P-11 — CV « ATS » de Camille : « Permis B »

- **Ce que la source montre :** « Mundolsheim, Bas-Rhin | 36 ans | Permis B | camlle.martin.90@gmail.com | LinkedIn » (adresse avec une faute de frappe, « camlle ») ; loisirs : astronomie, astrophotographie. Contredit P-06 et P-20. L'identifiant du post (ugcPost 7493949519575973888) le date du 14/08/2026 à 10:39, 16 min avant l'offre Mastodon.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-14 10:39 · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://www.linkedin.com/posts/camille-martin-08016b425_cv-camille-martin-ats-ugcPost-7493949519575973888-0s7K/> ; <https://lnkd.in/p/e6ERDDuQ> (lien de l'offre Mastodon du 14/08)
- **Méthode / outil :** Navigation publique LinkedIn sans compte ; récupération des pages du document (images publiques 1920 px) et assemblage en PDF (img2pdf) ; datation par l'identifiant LinkedIn (41 premiers bits = horodatage en ms).
- **Fichiers archivés :** [evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_LinkedIn.pdf](<evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_LinkedIn.pdf>) ; [evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page1.png](<evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page1.png>) ; [evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page2.png](<evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page2.png>) ; [evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1.jpg](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1.jpg>)

![P-11 — camille_CV_ATS_page1.png](<evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page1.png>)

![P-11 — camille_CV_ATS_page2.png](<evidence/04_cv_linkedin_doyoubuzz/camille_CV_ATS_page2.png>)

![P-11 — camille_linkedin_post_capture_p1.jpg](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1.jpg>)

<a id="p-12"></a>
### P-12 — LinkedIn : Camille se plaint de tentatives de connexion

- **Ce que la source montre :** « Ca justifie les tentatives intempestives de connexion sur mes réseaux ! j'ai des demandes de reset de mot de passe toutes les semaines. » À relire avec P-18 : c'est lui qui simule ces attaques.
- **Fiabilité :** Établi · **Date des faits :** ≈ 2026-10 · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** Profil LinkedIn public de Camille Martin (Mundolsheim), partage d'il y a ≈ 2 mois
- **Méthode / outil :** Navigation publique, capture d'écran.
- **Fichiers archivés :** [evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1_bas.jpg](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1_bas.jpg>) ; [evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p2.jpg](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p2.jpg>)

![P-12 — camille_linkedin_post_capture_p1_bas.jpg](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p1_bas.jpg>)

![P-12 — camille_linkedin_post_capture_p2.jpg](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_post_capture_p2.jpg>)

<a id="p-13"></a>
### P-13 — ufotopia.fr : clé du salon #private en clair dans script.js

- **Ce que la source montre :** Dernière ligne de script.js : « // /join #private Th3yAr3Watch1ngUs ». Le terminal du site contient un piège anti-fuzzing (chemins /f/u/z/z/i/n/g/… = « fuzzing are forbidden »), non suivi.
- **Fiabilité :** Établi · **Date des faits :** — · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://ufotopia.fr/> ; <https://ufotopia.fr/script.js>
- **Méthode / outil :** Lecture du code source et des seules ressources chargées par la page (aucun chemin deviné).
- **Fichiers archivés :** [evidence/05_ufotopia/ufotopia_.body](<evidence/05_ufotopia/ufotopia_.body>) ; [evidence/05_ufotopia/ufotopia_script.js.body](<evidence/05_ufotopia/ufotopia_script.js.body>) ; [evidence/05_ufotopia/ufotopia_script.js.headers](<evidence/05_ufotopia/ufotopia_script.js.headers>)

<a id="p-14"></a>
### P-14 — crt.sh : l'hôte irc.ufotopia.fr

- **Ce que la source montre :** 70 hôtes certifiés, ≈ 40 renvoient la même page leurre « UNREGISTERED NODE ». irc.ufotopia.fr = client web gamja → wss://irc.ufotopia.fr/webirc. Domaine enregistré le 21/08/2026 (RDAP, titulaire anonymisé). admin.ufotopia.fr (page de connexion) : non exploré.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-23 (certificat) · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://crt.sh/?q=ufotopia.fr> ; <https://irc.ufotopia.fr/>
- **Méthode / outil :** Transparence des certificats (source passive publique) puis une seule requête GET par hôte listé, aucun nom deviné.
- **Fichiers archivés :** [evidence/05_ufotopia/crtsh_ufotopia.json](<evidence/05_ufotopia/crtsh_ufotopia.json>) ; [evidence/05_ufotopia/liste_hotes_crtsh.txt](<evidence/05_ufotopia/liste_hotes_crtsh.txt>) ; [evidence/05_ufotopia/test_sous_domaines.txt](<evidence/05_ufotopia/test_sous_domaines.txt>) ; [evidence/05_ufotopia/irc_index.html](<evidence/05_ufotopia/irc_index.html>) ; [evidence/05_ufotopia/irc_config.json](<evidence/05_ufotopia/irc_config.json>) ; [evidence/05_ufotopia/leurre_underground.html](<evidence/05_ufotopia/leurre_underground.html>) ; [evidence/05_ufotopia/rdap_ufotopia.json](<evidence/05_ufotopia/rdap_ufotopia.json>)

<a id="p-15"></a>
### P-15 — IRC #private (09/09) : Cam_Code_90 = Camille, « la voiture on en parle ? »

- **Ce que la source montre :** Cam_Code_90 administre le serveur (« la derniere maj que j'ai du faire sur le serveur ») et a « refait [son] CV en mode ATS » → Camille. driftptr : « tu vis avec maman tu connais la situation » / « la voiture on en parle ? ». Camille propose de changer de salon.
- **Fiabilité :** Établi · **Date des faits :** 2026-09-09 23:19–23:52 · **Collecte :** 2026-12-02 / 2026-12-03
- **Personnes :** Camille Martin, Charles Picard
- **Source :** <https://irc.ufotopia.fr/> (salon #private, clé publique P-13)
- **Méthode / outil :** Client IRC web puis client websocket en lecture seule (IRCv3 CHATHISTORY) ; aucun message envoyé.
- **Fichiers archivés :** [evidence/07_irc/irc_private_2026-09-09.txt](<evidence/07_irc/irc_private_2026-09-09.txt>) ; [evidence/07_irc/irc_dump_brut_tous_salons.txt](<evidence/07_irc/irc_dump_brut_tous_salons.txt>) ; [evidence/07_irc/irc_connexion_ufotopia_capture.jpg](<evidence/07_irc/irc_connexion_ufotopia_capture.jpg>)

![P-15 — irc_connexion_ufotopia_capture.jpg](<evidence/07_irc/irc_connexion_ufotopia_capture.jpg>)

<a id="p-16"></a>
### P-16 — GitHub Cam-Code-90 : dépôt « IRC ufotopia.fr »

- **Ce que la source montre :** Lien affiché dans les coordonnées du profil LinkedIn de Camille. Compte créé le 22/07/2026. Son seul dépôt original, irc-ufotopia (créé le 07/09), a pour description « IRC ufotopia.fr » : c'est ce dépôt qui mène au site ufotopia.fr. Auteur des commits : camlle.martin.90@gmail.com, exactement l'adresse (avec la même faute de frappe) du CV LinkedIn de Camille (P-11). Abonnés : driftptr et 3ll1maCipher, dont la bio pointe aussi vers ufotopia.fr (P-21). Confirmation ultérieure : le dépôt cité par Cam_Code_90 dans #private (« je l'ai fork ») a bien un fork par Cam-Code-90 le soir même (09/09, 22:13).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-22 (compte) / 2026-09-07 (dépôt) · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin, Charles Picard
- **Source :** <https://www.linkedin.com/in/camille-martin-08016b425/> (rubrique « Coordonnées ») ; <https://github.com/Cam-Code-90> ; <https://github.com/Cam-Code-90/irc-ufotopia> ; <https://github.com/darama22/Malware-Research-Hub/forks>
- **Méthode / outil :** Post LinkedIn du CV → profil LinkedIn de Camille → rubrique « Coordonnées », qui affiche le lien vers GitHub Cam-Code-90 ; puis API GitHub publique (profil, dépôts, abonnés) et clone complet du dépôt (git bundle). Confirmation : l'adresse d'auteur des commits est celle du CV, faute de frappe comprise.
- **Fichiers archivés :** [evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_coordonnees.png](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_coordonnees.png>) ; [evidence/06_github/Cam-Code-90/profil.json](<evidence/06_github/Cam-Code-90/profil.json>) ; [evidence/06_github/Cam-Code-90/repos.json](<evidence/06_github/Cam-Code-90/repos.json>) ; [evidence/06_github/Cam-Code-90/followers.json](<evidence/06_github/Cam-Code-90/followers.json>) ; [evidence/06_github/Cam-Code-90/irc-ufotopia_gitlog.txt](<evidence/06_github/Cam-Code-90/irc-ufotopia_gitlog.txt>) ; [evidence/06_github/Cam-Code-90/irc-ufotopia.bundle](<evidence/06_github/Cam-Code-90/irc-ufotopia.bundle>) ; [evidence/06_github/forks_Malware-Research-Hub.json](<evidence/06_github/forks_Malware-Research-Hub.json>)

![P-16 — camille_linkedin_coordonnees.png](<evidence/04_cv_linkedin_doyoubuzz/camille_linkedin_coordonnees.png>)

<a id="p-17"></a>
### P-17 — Commit d62f0e2 : la clé de #secret a fuité dans un .env

- **Ce que la source montre :** « add temporary environment configuration » ajoute IRC_CHANNEL=#secret et IRC_CHANNEL_PASSWORD=T3llN0on3 ; le commit suivant supprime le fichier, mais l'historique public le conserve.
- **Fiabilité :** Établi · **Date des faits :** 2026-09 · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://github.com/Cam-Code-90/irc-ufotopia/commit/d62f0e2> ; <https://github.com/Cam-Code-90/irc-ufotopia/commit/7d0a7c4>
- **Méthode / outil :** Lecture de l'historique git public (git log -p).
- **Fichiers archivés :** [evidence/06_github/Cam-Code-90/commit_d62f0e2_env_fuite.txt](<evidence/06_github/Cam-Code-90/commit_d62f0e2_env_fuite.txt>) ; [evidence/06_github/Cam-Code-90/commit_7d0a7c4_env_supprime.txt](<evidence/06_github/Cam-Code-90/commit_7d0a7c4_env_supprime.txt>)

<a id="p-18"></a>
### P-18 — ⚠ IRC #secret (09–10/09) : aveux de Camille devant Charles

- **Ce que la source montre :** Ell1maCipher = Camille (« c'est toi cam ? » / « yep »). Aveu 1 : la voiture le 12/08 (« c'est moi qui l'avait prise à ce moment la »), alors qu'Annabelle a failli porter plainte. Aveu 2 : retour au « haunted hotel » sans bus (« tu sais très bien »). « promis c'est les 2 seules et unique fois ». Charles : « je garde ca pour moi ». Camille a créé de faux profils qui « essayaient de hacker » son compte. Indices : lien OneDrive (P-20), .onion (P-37), « pastebin », « ta soeur a emmené sa voiture au garage ».
- **Fiabilité :** Établi (cas limite d'accès, voir Méthodologie) · **Date des faits :** 2026-09-09 23:52 → 2026-09-10 00:29 · **Collecte :** 2026-12-02 / 2026-12-03
- **Personnes :** Camille Martin, Charles Picard, Annabelle Picard
- **Source :** <https://irc.ufotopia.fr/> (salon #secret, clé issue de P-17)
- **Méthode / outil :** Lecture seule de l'historique, accès décidé par l'enquêteur (clé publiée par négligence dans un dépôt public) ; aucun message envoyé.
- **Fichiers archivés :** [evidence/07_irc/irc_secret_2026-09-09.txt](<evidence/07_irc/irc_secret_2026-09-09.txt>) ; [evidence/07_irc/irc_dump_brut_tous_salons.txt](<evidence/07_irc/irc_dump_brut_tous_salons.txt>) ; [evidence/07_irc/irc_tous_salons_trie.txt](<evidence/07_irc/irc_tous_salons_trie.txt>)

<a id="p-19"></a>
### P-19 — driftptr = Charles Picard

- **Ce que la source montre :** dev-tools/sync_paths.py : DEFAULT_PROJECT_ROOT = "/Users/charles.picard/Documents/dev/freelance-july2026". Commits driftptr@proton.me. Sur l'IRC, driftptr appelle Annabelle « ma mère » et dit à Camille « tu vis avec maman ».
- **Fiabilité :** Établi · **Date des faits :** 2026-07 / 2026-09 · **Collecte :** 2026-12-02
- **Personnes :** Charles Picard
- **Source :** <https://github.com/driftptr> ; <https://github.com/driftptr/dev-tools> ; <https://mastodon.social/@charles_pi/116993888437117399>
- **Méthode / outil :** Clone du dépôt public, lecture du code ; recoupement avec les propos IRC.
- **Fichiers archivés :** [evidence/06_github/driftptr/dev-tools_sync_paths.py](<evidence/06_github/driftptr/dev-tools_sync_paths.py>) ; [evidence/06_github/driftptr/dev-tools_gitlog.txt](<evidence/06_github/driftptr/dev-tools_gitlog.txt>) ; [evidence/06_github/driftptr/profil.json](<evidence/06_github/driftptr/profil.json>) ; [evidence/06_github/driftptr/dev-tools.bundle](<evidence/06_github/driftptr/dev-tools.bundle>)

<a id="p-20"></a>
### P-20 — Lettre 48SI : permis de Camille invalidé depuis 2019

- **Ce que la source montre :** Lettre 48SI du Ministère de l'Intérieur : M. MARTIN Camille, né le 09/03/1990, solde de points nul, « vous n'avez plus le droit de conduire un véhicule » depuis le 09/12/2019. Infractions dans tout le Bas-Rhin et le Haut-Rhin (dont Sélestat).
- **Fiabilité :** Établi · **Date des faits :** 2019-12-09 (invalidation) · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin, Charles Picard
- **Source :** <https://1drv.ms/i/c/626C3FF1009CCB7C/IQC6Mlnra69KRZpkU95Wwnp2AWQP6P6vS8cgaBg0Sdjvazc?e=5fDrAe> (lien public partagé par driftptr dans #secret)
- **Méthode / outil :** Ouverture du lien de partage public, téléchargement, conversion PDF.
- **Fichiers archivés :** [evidence/08_permis/retrait_permis.jpeg](<evidence/08_permis/retrait_permis.jpeg>) ; [evidence/08_permis/retrait_permis_camille.pdf](<evidence/08_permis/retrait_permis_camille.pdf>) ; [evidence/08_permis/retrait_permis_capture_onedrive.jpg](<evidence/08_permis/retrait_permis_capture_onedrive.jpg>)

![P-20 — retrait_permis.jpeg](<evidence/08_permis/retrait_permis.jpeg>)

![P-20 — retrait_permis_capture_onedrive.jpg](<evidence/08_permis/retrait_permis_capture_onedrive.jpg>)

<a id="p-21"></a>
### P-21 — 3ll1maCipher : le faux « pirate », relié à ufotopia.fr

- **Ce que la source montre :** Nom « PWN-KM1-404 », bio « Sometimes, the most dangerous lie is wearing a face that was never yours / ufotopia.fr ». Créé le 12/08/2026, jour de l'éclipse. Suit Cam-Code-90 et est suivi par lui.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-12 (création) · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://github.com/3ll1maCipher>
- **Méthode / outil :** API GitHub publique.
- **Fichiers archivés :** [evidence/06_github/3ll1maCipher/profil.json](<evidence/06_github/3ll1maCipher/profil.json>) ; [evidence/06_github/3ll1maCipher/followers.json](<evidence/06_github/3ll1maCipher/followers.json>)

<a id="p-22"></a>
### P-22 — « Haunted hotel » : hôtel abandonné de Saint-Hippolyte (RN83)

- **Ce que la source montre :** Fiche « Hôtel abandonné » (catégorie Maison hantée), 1 chemin de la Werb, 68590 Saint-Hippolyte, ≈ 60 km de Mundolsheim. La photo n°3 montre un « space invader » peint dans une fenêtre, ce qui correspond à « la ou j'ai taggé mon invader, ca se voit sur les photos référencées ». Auteur du tag non prouvé.
- **Fiabilité :** Probable · **Date des faits :** date du trajet inconnue (avant le 09/09) · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <https://www.google.com/maps/place/H%C3%B4tel+abandonn%C3%A9/@48.2195547,7.4046588,17z> ; <https://www.jds.fr/actu/l-hotel-hante-de-la-rn-83-112032_A>
- **Méthode / outil :** Recherche du lieu urbex « hanté » en Alsace ; photos publiques de la fiche Google Maps.
- **Fichiers archivés :** [evidence/12_haunted_hotel/SOURCE.txt](<evidence/12_haunted_hotel/SOURCE.txt>) ; [evidence/12_haunted_hotel/gmaps_photo_3_INVADER_fenetre.jpg](<evidence/12_haunted_hotel/gmaps_photo_3_INVADER_fenetre.jpg>)

![P-22 — gmaps_photo_3_INVADER_fenetre.jpg](<evidence/12_haunted_hotel/gmaps_photo_3_INVADER_fenetre.jpg>)

<a id="p-23"></a>
### P-23 — Charles : « stage » d'été en réalité freelance

- **Ce que la source montre :** Posts « content d'avoir trouvé un stage pour cet été » et « prêt à commencer demain » ; le CV ne mentionne qu'un stage Sogeti (janvier 2026) ; le dossier de travail s'appelle « freelance-july2026 ». Le PDF du CV est derrière un captcha (non contourné).
- **Fiabilité :** Probable · **Date des faits :** 2026-07-17 / 2026-07-19 · **Collecte :** 2026-12-02
- **Personnes :** Charles Picard
- **Source :** <https://mastodon.social/@charles_pi/116937084408095540> ; <https://mastodon.social/@charles_pi/116947800611694192> ; <https://www.doyoubuzz.com/picard-charles>
- **Méthode / outil :** Comparaison posts / CV (page live et capture Wayback identiques) / chemin de dossier P-19.
- **Fichiers archivés :** [evidence/04_cv_linkedin_doyoubuzz/charles_CV_doyoubuzz_capture_20261202.pdf](<evidence/04_cv_linkedin_doyoubuzz/charles_CV_doyoubuzz_capture_20261202.pdf>) ; [evidence/04_cv_linkedin_doyoubuzz/charles_CV_doyoubuzz_texte.txt](<evidence/04_cv_linkedin_doyoubuzz/charles_CV_doyoubuzz_texte.txt>) ; [evidence/02_wayback/cdx_www.doyoubuzz.com_picard-charlesX.txt](<evidence/02_wayback/cdx_www.doyoubuzz.com_picard-charlesX.txt>)

<a id="p-24"></a>
### P-24 — Charles sans vélo du 28/07 au 03/08

- **Ce que la source montre :** « vélo à plat sur la route » (28/07) puis « vélo enfin récupéré » (03/08). Moyen de transport entre-temps : inconnu (la famille était en vacances jusqu'au 04/08).
- **Fiabilité :** Indice · **Date des faits :** 2026-07-28 → 2026-08-03 · **Collecte :** 2026-12-02
- **Personnes :** Charles Picard
- **Source :** <https://mastodon.social/@charles_pi/116996933505351428> ; <https://mastodon.social/@charles_pi/117031015945703286>
- **Méthode / outil :** Lecture chronologique.
- **Fichiers archivés :** [evidence/01_mastodon/charles_pi.json](<evidence/01_mastodon/charles_pi.json>)

<a id="p-25"></a>
### P-25 — Annabelle : nouveau traitement (somnifère + antidépresseur) et fatigue

- **Ce que la source montre :** « Nouveau traitement » (07/08) : boîtes de Zolpidem 10 mg et de Sertraline 50 mg. « Je me suis endormie dans le bus » (06/08), « Fatiguée » (09/07, 21/08). Dans #secret : « entre les médocs et la nightwlaker », « son traitement était hardcore ».
- **Fiabilité :** Établi · **Date des faits :** 2026-07-09 → 2026-08-21 · **Collecte :** 2026-12-02
- **Personnes :** Annabelle Picard
- **Source :** <https://mastodon.social/@annabelle_67/117055384055595622> ; <https://mastodon.social/@annabelle_67/117048183146518300> ; <https://mastodon.social/@annabelle_67/116889222519764938> ; <https://mastodon.social/@annabelle_67/117132615848732236>
- **Méthode / outil :** Lecture des posts ; lecture des boîtes visibles sur la photo publiée par la cliente.
- **Fichiers archivés :** [evidence/01_mastodon/media/annabelle_67/2026-08-07_117055384055595622_7314afabffdb514d.png](<evidence/01_mastodon/media/annabelle_67/2026-08-07_117055384055595622_7314afabffdb514d.png>) ; [evidence/01_mastodon/annabelle_traitement_zolpidem_sertraline_capture.jpg](<evidence/01_mastodon/annabelle_traitement_zolpidem_sertraline_capture.jpg>)

![P-25 — 2026-08-07_117055384055595622_7314afabffdb514d.png](<evidence/01_mastodon/media/annabelle_67/2026-08-07_117055384055595622_7314afabffdb514d.png>)

![P-25 — annabelle_traitement_zolpidem_sertraline_capture.jpg](<evidence/01_mastodon/annabelle_traitement_zolpidem_sertraline_capture.jpg>)

<a id="p-26"></a>
### P-26 — Crise de somnambulisme rapportée par Alain

- **Ce que la source montre :** « Mon très cher mari @apicard1 m'a dit que j'ai ENCORE fait une crise de somnambulisme cette nuit !! » ; Alain : « ça commence à devenir inquiétant ». Le récit vient d'Alain, mais Camille évoque aussi de son côté « la nightwlaker » (la somnambule) dans #secret [P-18] : le somnambulisme est corroboré par deux proches.
- **Fiabilité :** Établi (récit rapporté) · **Date des faits :** nuit du 30 au 31/08 · **Collecte :** 2026-12-02
- **Personnes :** Annabelle Picard, Alain Picard
- **Source :** <https://mastodon.social/@annabelle_67/117191363673219156> ; <https://mastodon.social/@apicard1/117191686177096327>
- **Méthode / outil :** Lecture du fil.
- **Fichiers archivés :** [evidence/01_mastodon/annabelle_67.json](<evidence/01_mastodon/annabelle_67.json>) ; [evidence/01_mastodon/apicard1.json](<evidence/01_mastodon/apicard1.json>)

<a id="p-27"></a>
### P-27 — La cliente soupçonne un vol de carburant ; Jean Benoit « note tout »

- **Ce que la source montre :** « je crois que je me fait voler mon carburant ». Jean Benoit : « Surveille bien ta rue la nuit, note les allées et venues. Moi je note TOUT depuis des mois. »
- **Fiabilité :** Établi · **Date des faits :** 2026-09-05 / 2026-09-07 · **Collecte :** 2026-12-02
- **Personnes :** Annabelle Picard, Jean Benoit Lehmann
- **Source :** <https://mastodon.social/@annabelle_67/117219442093506848> ; <https://mastodon.social/@JeanBenoit/117231002712072790>
- **Méthode / outil :** Lecture du fil.
- **Fichiers archivés :** [evidence/01_mastodon/annabelle_67.json](<evidence/01_mastodon/annabelle_67.json>) ; [evidence/01_mastodon/JeanBenoit.json](<evidence/01_mastodon/JeanBenoit.json>)

<a id="p-28"></a>
### P-28 — Blog « Crayon Éclairé » de Jean Benoit Lehmann

- **Ce que la source montre :** Signature « Crayon Eclairé 👁️ » identique sur Mastodon (30/08). Article Linky : il repère « quand la maison est VIDE ». Article téléphone (04/09) : « je connais quelqu'un dans ma rue » qui poste ses photos juste après ses sorties.
- **Fiabilité :** Établi · **Date des faits :** 2026-08-27 → 2026-09-04 · **Collecte :** 2026-12-03
- **Personnes :** Jean Benoit Lehmann
- **Source :** <https://jeanbenoitlehmann.wixsite.com/crayoneclaire> ; <https://mastodon.social/@JeanBenoit/117184880273718350>
- **Méthode / outil :** Téléchargement des pages, du sitemap et du flux RSS ; Wayback (aucune capture).
- **Fichiers archivés :** `evidence/16_jean_benoit/NOTES_jean_benoit.md` ; [evidence/13_blog_jean_benoit/articles_texte.txt](<evidence/13_blog_jean_benoit/articles_texte.txt>) ; [evidence/13_blog_jean_benoit/sitemap.xml](<evidence/13_blog_jean_benoit/sitemap.xml>) ; [evidence/13_blog_jean_benoit/blog-feed.xml](<evidence/13_blog_jean_benoit/blog-feed.xml>) ; [evidence/13_blog_jean_benoit/planche_images_blog.jpg](<evidence/13_blog_jean_benoit/planche_images_blog.jpg>)

![P-28 — planche_images_blog.jpg](<evidence/13_blog_jean_benoit/planche_images_blog.jpg>)

<a id="p-29"></a>
### P-29 — IRC #general (10/09) : Crayon_eclaire publie son blog

- **Ce que la source montre :** Crayon_eclaire rejoint les 10 salons publics, poste « Rester éclairé : jeanbenoitlehmann.wixsite.com/crayoneclaire » dans #general et repart 53 s plus tard, le lendemain soir des aveux. Jean Benoit connaît donc le serveur de Camille, mais il n'apparaît jamais dans #private ni #secret.
- **Fiabilité :** Établi · **Date des faits :** 2026-09-10 22:41 · **Collecte :** 2026-12-03
- **Personnes :** Jean Benoit Lehmann, Camille Martin
- **Source :** <https://irc.ufotopia.fr/> (salon public #general)
- **Méthode / outil :** Historique IRC public (CHATHISTORY AFTER depuis le 01/08), lecture seule.
- **Fichiers archivés :** [evidence/07_irc/irc_publics_avant_novembre.txt](<evidence/07_irc/irc_publics_avant_novembre.txt>) ; [evidence/07_irc/irc_dump_publics_depuis_aout.txt](<evidence/07_irc/irc_dump_publics_depuis_aout.txt>)

<a id="p-30"></a>
### P-30 — rpicard5 relaie un article hors sujet (vols de métaux en Haute-Savoie)

- **Ce que la source montre :** « c'est un vrai réseau qui tourne dans la région […] Tu crois que c'est les mêmes qui rodent dans le quartier ?? ». L'article concerne une bande de voleurs de MÉTAUX en Haute-Savoie (tribunal de Bonneville) : ni carburant, ni Alsace. Le message oriente les soupçons vers l'extérieur.
- **Fiabilité :** Établi · **Date des faits :** 2026-11-23 · **Collecte :** 2026-12-02
- **Personnes :** rpicard5
- **Source :** <https://mastodon.social/@rpicard5/117665245390469602> ; <https://www.facebook.com/france3rhonealpes/posts/1493103506183947/>
- **Méthode / outil :** Identification de l'affaire citée (communiqué Gendarmerie) et comparaison avec le message.
- **Fichiers archivés :** [evidence/10_divers/gendarmerie_vols_metaux_hautesavoie.html](<evidence/10_divers/gendarmerie_vols_metaux_hautesavoie.html>) ; [evidence/01_mastodon/rpicard5.json](<evidence/01_mastodon/rpicard5.json>)

<a id="p-31"></a>
### P-31 — Post supprimé d'Alain retrouvé sur la Wayback Machine *(hors mandat)*

- **Ce que la source montre :** Post supprimé : « Ça fait du bien de déconnecter un peu du boulot. Mais qui est sur Mastodon fin juillet ? » + selfie. Sandrine : « ça te va bien, et mes photos tu as aimé ? 🤭 » ; Alain : « Elles sont très bien, ça m'a fait très plaisir ! » (réponse toujours en ligne). Seule suppression détectée sur tous les comptes.
- **Fiabilité :** Établi · **Date des faits :** 2026-07-30 · **Collecte :** 2026-12-02
- **Personnes :** Alain Picard, Sandrine Keller
- **Source :** <https://web.archive.org/web/20260730*/https://mastodon.social/@apicard1/117009002092709312> ; <https://mastodon.social/@s_keller/117009130702472253> ; <https://mastodon.social/@apicard1/117009200039070561>
- **Méthode / outil :** Wayback CDX API sur mastodon.social/@apicard1*, comparaison des statuts archivés avec les statuts en ligne.
- **Fichiers archivés :** [evidence/02_wayback/alain_post_supprime_117009002092709312.json](<evidence/02_wayback/alain_post_supprime_117009002092709312.json>) ; [evidence/02_wayback/alain_post_supprime_context.json](<evidence/02_wayback/alain_post_supprime_context.json>) ; [evidence/02_wayback/alain_post_supprime_page_wayback.html](<evidence/02_wayback/alain_post_supprime_page_wayback.html>) ; [evidence/02_wayback/alain_selfie_supprime_20260730.png](<evidence/02_wayback/alain_selfie_supprime_20260730.png>) ; [evidence/02_wayback/cdx_mastodon.social__apicard1X.txt](<evidence/02_wayback/cdx_mastodon.social__apicard1X.txt>)
- **Note :** élément annexe, sans lien avec le véhicule ; non repris dans le rapport remis à la cliente (partie I).

![P-31 — alain_selfie_supprime_20260730.png](<evidence/02_wayback/alain_selfie_supprime_20260730.png>)

<a id="p-32"></a>
### P-32 — OpenStreetMap : 13 éditions d'Alain, surtout le soir à Strasbourg

- **Ce que la source montre :** Même pseudo que Mastodon ; éditions « local knowledge » de bars et restaurants de la Krutenau et de la Petite France, souvent le soir (ex. 17/07 23:39, 31/08 22:24, 01/09 22:37, heure de Paris). Horaires concordants avec ses posts (17/07 restaurant à la Krutenau ; 18/07 café).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-17 → 2026-09-01 · **Collecte :** 2026-12-02
- **Personnes :** Alain Picard
- **Source :** <https://www.openstreetmap.org/user/apicard1/history> ; <https://api.openstreetmap.org/api/0.6/changesets?display_name=apicard1>
- **Méthode / outil :** API OSM : changesets, contenu (osmChange), historique des nœuds (anciens noms).
- **Fichiers archivés :** [evidence/03_osm/changesets_apicard1.xml](<evidence/03_osm/changesets_apicard1.xml>) ; [evidence/03_osm/user_apicard1.json](<evidence/03_osm/user_apicard1.json>) ; [evidence/03_osm/cs_188388580.osc.xml](<evidence/03_osm/cs_188388580.osc.xml>) ; [evidence/03_osm/node_1211141262_history.xml](<evidence/03_osm/node_1211141262_history.xml>) ; [evidence/03_osm/node_6400364590_history.xml](<evidence/03_osm/node_6400364590_history.xml>)

<a id="p-33"></a>
### P-33 — 03/09 : Meetup annoncé, mais photos prises à La Fignette

- **Ce que la source montre :** Meetup « Weekly Language Exchange » le 03/09 19h–21h chez les Lùschtig (86 Grand'Rue). À 20:45 Alain poste 2 photos identifiées par Lens comme La Fignette (5 rue de la Vignette, Petite France), à table face à une autre personne.
- **Fiabilité :** Établi · **Date des faits :** 2026-09-03 · **Collecte :** 2026-12-02
- **Personnes :** Alain Picard
- **Source :** <https://mastodon.social/@apicard1/117197640402289699> ; <https://www.meetup.com/meetupfrench-english/events/316337392/> ; <https://mastodon.social/@apicard1/117208587501573463>
- **Méthode / outil :** Lien RSVP posté par Alain ; Google Lens sur ses 2 photos.
- **Fichiers archivés :** [evidence/10_divers/meetup_event_316337392.html](<evidence/10_divers/meetup_event_316337392.html>) ; [evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_181089bcd9425e20.png](<evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_181089bcd9425e20.png>) ; [evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_6696efe451e5f1ba.png](<evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_6696efe451e5f1ba.png>)

![P-33 — 2026-09-03_117208587501573463_181089bcd9425e20.png](<evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_181089bcd9425e20.png>)

![P-33 — 2026-09-03_117208587501573463_6696efe451e5f1ba.png](<evidence/01_mastodon/media/apicard1/2026-09-03_117208587501573463_6696efe451e5f1ba.png>)

<a id="p-34"></a>
### P-34 — Lieux et horaires concordants Alain / Sandrine *(hors mandat)*

- **Ce que la source montre :** 01/09 : Sandrine poste à 20:35 une terrasse flottante identifiée comme « Le Lavoir » (sur l'Ill) ; à 22:37 Alain modifie la fiche OSM du Drunky Stork (Petite France). Même quartier, même soir. Pas de photo commune : co-présence non prouvée.
- **Fiabilité :** Probable · **Date des faits :** 2026-07-18 / 2026-09-01 · **Collecte :** 2026-12-02
- **Personnes :** Alain Picard, Sandrine Keller
- **Source :** <https://mastodon.social/@apicard1/116942003583451526> ; <https://mastodon.social/@s_keller/117197226472477156> ; <https://www.openstreetmap.org/changeset/188388580>
- **Méthode / outil :** Google Lens + comparaison des horodatages (UTC → Paris).
- **Fichiers archivés :** [evidence/01_mastodon/media/apicard1/2026-07-18_116942003583451526_910a09ca09561933.png](<evidence/01_mastodon/media/apicard1/2026-07-18_116942003583451526_910a09ca09561933.png>) ; [evidence/01_mastodon/media/s_keller/2026-09-01_117197226472477156_f155d50ce6003728.png](<evidence/01_mastodon/media/s_keller/2026-09-01_117197226472477156_f155d50ce6003728.png>) ; [evidence/03_osm/cs_188388580.osc.xml](<evidence/03_osm/cs_188388580.osc.xml>)
- **Note :** élément annexe, sans lien avec le véhicule ; non repris dans le rapport remis à la cliente (partie I).

![P-34 — 2026-07-18_116942003583451526_910a09ca09561933.png](<evidence/01_mastodon/media/apicard1/2026-07-18_116942003583451526_910a09ca09561933.png>)

![P-34 — 2026-09-01_117197226472477156_f155d50ce6003728.png](<evidence/01_mastodon/media/s_keller/2026-09-01_117197226472477156_f155d50ce6003728.png>)

<a id="p-35"></a>
### P-35 — Sandrine : Bluesky et Pixelfed (pseudo san-keller / sandrine-k) *(hors mandat)*

- **Ce que la source montre :** Comptes créés le même jour que Mastodon (13/07/2026) ; Bluesky renvoie vers Pixelfed. Photos de voyage et de Strasbourg (kougelhopfs « fin de journée au centre » le 18/07).
- **Fiabilité :** Établi · **Date des faits :** 2026-07-13 → 2026-08-29 · **Collecte :** 2026-12-02
- **Personnes :** Sandrine Keller
- **Source :** <https://bsky.app/profile/san-keller.bsky.social> ; <https://gram.social/sandrine-k>
- **Méthode / outil :** Sherlock sur « san-keller » (pseudo annoncé en bio, P-08), puis vérification manuelle et API publiques.
- **Fichiers archivés :** [evidence/09_sandrine/bluesky_profil.json](<evidence/09_sandrine/bluesky_profil.json>) ; [evidence/09_sandrine/bluesky_posts.json](<evidence/09_sandrine/bluesky_posts.json>) ; [evidence/09_sandrine/pixelfed_profil.json](<evidence/09_sandrine/pixelfed_profil.json>) ; [evidence/09_sandrine/pixelfed_posts.json](<evidence/09_sandrine/pixelfed_posts.json>) ; [evidence/09_sandrine/sandrine_pixelfed_galerie_capture.jpg](<evidence/09_sandrine/sandrine_pixelfed_galerie_capture.jpg>)
- **Note :** élément annexe, sans lien avec le véhicule ; non repris dans le rapport remis à la cliente (partie I).

![P-35 — sandrine_pixelfed_galerie_capture.jpg](<evidence/09_sandrine/sandrine_pixelfed_galerie_capture.jpg>)

<a id="p-36"></a>
### P-36 — Chloé : déplacements et réactions, aucune preuve de conduite

- **Ce que la source montre :** 15/08 : Chloé booste le post « il n'est pas titulaire du permis » puis répond « 😎 » sous l'éclipse de Camille (indice de connaissance). Déplacements : Temple du Donon (28/07, ≈ 60 km), stand « L'atelier du burger » à la Foire aux Vins de Colmar du 03 au 05/08 (foire ouverte jusqu'à 1h ; 04/08 = concert de Gims), défilé de l'ORT Strasbourg (10/08), festival FARSE (fin août). Moyen de transport jamais visible. Les images « remplacées » (04 et 05/08) sont les mêmes photos en meilleure qualité : pas un indice. « ta soeur a emmené sa voiture au garage » (P-18) décrit la démarche de la cliente : lapsus probable de Camille.
- **Fiabilité :** Indice · **Date des faits :** 2026-07-28 → 2026-08-30 · **Collecte :** 2026-12-02 / 2026-12-06
- **Personnes :** Chloé Picard, Camille Martin
- **Source :** <https://mastodon.social/@chloepicard/117098793692827206> ; <https://mastodon.social/@chloepicard/116996894606211524> ; <https://mastodon.social/@chloepicard/117037138639104752> ; <https://mastodon.social/@chloepicard/117071647799091914> ; <https://www.jds.fr/manifestations-et-animations/festival/foire-aux-vins-fav-colmar-123521_A>
- **Méthode / outil :** Lecture des posts, boosts et historiques de modification ; Google Lens ; programme public de la FAV ; Sherlock (chloepicard, chloe_picard : homonymes).
- **Fichiers archivés :** `evidence/14_chloe/NOTES_chloe.md` ; [evidence/14_chloe/lens_donon_capture.jpg](<evidence/14_chloe/lens_donon_capture.jpg>) ; [evidence/14_chloe/lens_defile_ORT_capture.jpg](<evidence/14_chloe/lens_defile_ORT_capture.jpg>) ; [evidence/01_mastodon/chloe_FAV_badge_burger_capture.jpg](<evidence/01_mastodon/chloe_FAV_badge_burger_capture.jpg>) ; [evidence/01_mastodon/chloepicard.json](<evidence/01_mastodon/chloepicard.json>)

![P-36 — lens_donon_capture.jpg](<evidence/14_chloe/lens_donon_capture.jpg>)

![P-36 — lens_defile_ORT_capture.jpg](<evidence/14_chloe/lens_defile_ORT_capture.jpg>)

![P-36 — chloe_FAV_badge_burger_capture.jpg](<evidence/01_mastodon/chloe_FAV_badge_burger_capture.jpg>)

<a id="p-37"></a>
### P-37 — Vidéo du .onion = vidéo « 11B-X-1371 » sans ajout

- **Ce que la source montre :** Mêmes caractéristiques, audio identique au bit près, 0 image différente, aucune donnée en trop dans le MP4. Les messages du spectrogramme (« You are already dead », « We are the antivirus ») sont déjà dans l'original de 2015. Piste sans doute « rabbit hole ».
- **Fiabilité :** Établi (résultat négatif) · **Date des faits :** 2026-09-09 (lien) · **Collecte :** 2026-12-02
- **Personnes :** Camille Martin
- **Source :** <http://qqugltfnewk5mmetrmjnsugoeh5ycsphly6jrblpg6exkivcesyovgid.onion/> (lien donné dans #secret) ; <https://www.youtube.com/watch?v=quyXS4a0JGQ>
- **Méthode / outil :** Tor Browser (enquêteur) ; yt-dlp ; ffprobe ; md5 du PCM audio ; comparaison image par image (OpenCV) ; spectrogrammes ffmpeg ; lecture des boîtes MP4 ; Google Lens.
- **Fichiers archivés :** [evidence/11_video_onion/video_onion.mp4](<evidence/11_video_onion/video_onion.mp4>) ; [evidence/11_video_onion/original_youtube_quyXS4a0JGQ.mp4](<evidence/11_video_onion/original_youtube_quyXS4a0JGQ.mp4>) ; [evidence/11_video_onion/spectro_full.png](<evidence/11_video_onion/spectro_full.png>) ; [evidence/11_video_onion/spectro_original_youtube.png](<evidence/11_video_onion/spectro_original_youtube.png>) ; [evidence/11_video_onion/diff_moyenne_contraste.png](<evidence/11_video_onion/diff_moyenne_contraste.png>) ; [evidence/11_video_onion/youtube_description.txt](<evidence/11_video_onion/youtube_description.txt>)

![P-37 — spectro_full.png](<evidence/11_video_onion/spectro_full.png>)

![P-37 — spectro_original_youtube.png](<evidence/11_video_onion/spectro_original_youtube.png>)

![P-37 — diff_moyenne_contraste.png](<evidence/11_video_onion/diff_moyenne_contraste.png>)

<a id="p-38"></a>
### P-38 — Recherches du « pastebin » de Camille : rien

- **Ce que la source montre :** Tout en 404. blackbox.ufotopia.fr est un PrivateBin : sans lien complet, deviner un identifiant serait du brute-force (interdit). Piste ouverte.
- **Fiabilité :** Établi (résultat négatif) · **Date des faits :** — · **Collecte :** 2026-12-02 / 2026-12-03
- **Personnes :** Camille Martin
- **Source :** <https://pastebin.com/u/<pseudo>> ; <https://pastebin.com/<id>> ; <https://blackbox.ufotopia.fr/> (PrivateBin, non sondé)
- **Méthode / outil :** Profils pastebin.com des pseudos connus ; 10 variantes de « 11BX1371 » comme identifiant ; recherche de liens PrivateBin dans toutes les preuves et l'historique git.
- **Fichiers archivés :** `evidence/journal_preuves.md`

<a id="p-39"></a>
### P-39 — Sherlock : un seul vrai résultat (san-keller)

- **Ce que la source montre :** apicard1, JeanBenoit, camille_martin_90, rpicard5, jeanbenoitlehmann, crayoneclaire, Ell1maCipher, sandrine-k : faux positifs (404, pages anti-robot) ou homonymes réels antérieurs à 2026, non exploités. Seul san-keller mène à des comptes du personnage.
- **Fiabilité :** Établi (résultat négatif) · **Date des faits :** — · **Collecte :** 2026-12-02 / 2026-12-03
- **Personnes :** Sandrine Keller, Alain Picard, Jean Benoit Lehmann, Camille Martin, rpicard5
- **Source :** <https://github.com/sherlock-project/sherlock>
- **Méthode / outil :** Sherlock (venv local) puis vérification manuelle de chaque « trouvé ».
- **Fichiers archivés :** [evidence/10_divers/sherlock/apicard1.log](<evidence/10_divers/sherlock/apicard1.log>) ; `evidence/journal_preuves.md`

<a id="p-40"></a>
### P-40 — Pastebin apicard1 : compte créé le 03/08/2026, sans paste public

- **Ce que la source montre :** Même pseudo qu'Alain sur Mastodon et OSM. Inscription le lundi 03/08/2026 04:57 CDT (11:57 heure de Paris), pendant la période de l'affaire ; aucun paste public, 116 vues. Les pastes « crypto » visibles à côté sont la liste publique de tout le site, pas ceux du compte. Rattachement probable, contenu inconnu.
- **Fiabilité :** Indice · **Date des faits :** 2026-08-03 11:57 · **Collecte :** 2026-12-06
- **Personnes :** Alain Picard
- **Source :** <https://pastebin.com/u/apicard1>
- **Méthode / outil :** Sherlock sur le pseudo d'Alain, puis lecture de la page publique (date d'inscription).
- **Fichiers archivés :** [evidence/10_divers/pastebin_u_apicard1_20261206.html](<evidence/10_divers/pastebin_u_apicard1_20261206.html>)

<a id="p-41"></a>
### P-41 — Alain : sorties du soir, dont un ciné plein air à La Wantzenau (26/08)

- **Ce que la source montre :** Sorties répétées le soir dans le centre de Strasbourg (éditions OSM jusqu'à 23:39), et le 26/08 Alain partage une séance « Ciné plein air – Mamma Mia » à La Wantzenau (19h, film vers 21h). Au même moment, la cliente « ne conduit presque pas », prend le bus (06/08) et est sous somnifère (07/08). Aucune source ne montre Alain dans la voiture d'Annabelle.
- **Fiabilité :** Indice · **Date des faits :** 2026-07-17 → 2026-09-03 · **Collecte :** 2026-12-06
- **Personnes :** Alain Picard, Annabelle Picard
- **Source :** <https://mastodon.social/@apicard1/117162747258290308> ; <https://www.jds.fr/strasbourg/spectacles/cinema/cine-plein-air-mamma-mia-1599014_A> ; <https://www.openstreetmap.org/user/apicard1/history>
- **Méthode / outil :** Chronologie croisée Mastodon + changesets OSM (UTC → Paris) ; page de l'événement partagé.
- **Fichiers archivés :** `evidence/15_alain/NOTES_alain.md` ; [evidence/15_alain/jds_cine_plein_air_mamma_mia_WebFetch_20261206.txt](<evidence/15_alain/jds_cine_plein_air_mamma_mia_WebFetch_20261206.txt>) ; [evidence/03_osm/changesets_apicard1.xml](<evidence/03_osm/changesets_apicard1.xml>)

<a id="p-42"></a>
### P-42 — rpicard5 : profil fabriqué (photos reprises du web, date fausse)

- **Ce que la source montre :** La photo « Au bar avec ma cousine » est la photo promotionnelle du bar La Mandragore, en ligne depuis 2016 (Pinterest, Privateaser, site du bar). La photo du Cosmos est celle d'un article Pokaa du 17/04/2023, et le Cosmos a été inauguré le 2 juin 2023 : « présent à l'ouverture en juin dernier », écrit en novembre 2026, est faux. Le compte se dit cousin d'Annabelle (née Martin) sous le nom Picard (celui du mari). 5 posts en 11 minutes le jour de sa création, rien ensuite. Auteur inconnu.
- **Fiabilité :** Établi (faits) / auteur inconnu · **Date des faits :** 2026-11-23 · **Collecte :** 2026-12-06
- **Personnes :** rpicard5
- **Source :** <https://mastodon.social/@rpicard5/117665257039451325> ; <https://mastodon.social/@rpicard5/117665266356584363> ; <https://www.strasbourg.eu/-/webmag-ing-cosmos-20230603>
- **Méthode / outil :** Google Lens, onglet « correspondances exactes » ; vérification de la date d'inauguration du Cosmos (strasbourg.eu).
- **Fichiers archivés :** `evidence/17_rpicard5/NOTES_rpicard5.md` ; [evidence/17_rpicard5/lens_exact_mandragore.jpg](<evidence/17_rpicard5/lens_exact_mandragore.jpg>) ; [evidence/17_rpicard5/lens_exact_cosmos.jpg](<evidence/17_rpicard5/lens_exact_cosmos.jpg>)

![P-42 — lens_exact_mandragore.jpg](<evidence/17_rpicard5/lens_exact_mandragore.jpg>)

![P-42 — lens_exact_cosmos.jpg](<evidence/17_rpicard5/lens_exact_cosmos.jpg>)

---

<a id="annexe-b"></a>
# Annexe B — Organisation des preuves archivées

*Source : `evidence/INDEX.md`. Chemins relatifs au dossier `evidence/`.*

Collecte : 2026-12-01/02. Toutes les sources sont publiques, sauf le cas limite marqué ⚠ (#secret).
Le journal chronologique de l'enquête est dans journal_preuves.md.

### 00_mandat/
- mail_client.png : mail de la cliente (capture du sujet, page 2) → point de départ @annabelle_67, symptômes du véhicule

### 01_mastodon/ : API publique mastodon.social
- <compte>.json : profil, tous les posts, abonnés et abonnements, historique des posts édités (9 comptes)
- mastodon_export_lisible.md : la même chose en texte lisible
- media/<compte>/ : toutes les images des posts. EDIT_<id>_vN_* = images de chaque version d'un post édité
  - media/camille_martin_90/EDIT_117087499927713454_v1_b0ba8d736f2fe89c.png → C3 Picasso bleue (version 1, retirée ensuite)
  - media/annabelle_67/2026-08-07_117055384055595622_* → Zolpidem Biogaran 10 mg + Sertraline 50 mg
  - media/chloepicard/EDIT_* → images d'origine remplacées par Chloé
- camille_eclipse_v1_C3.png / camille_eclipse_v1_zoom_C3.png : la voiture (zoom)

### 02_wayback/ : Internet Archive
- alain_post_supprime_117009002092709312.json + _context.json + selfie : post d'Alain supprimé (30/07) et échange avec s_keller
- cdx_*.txt : listes des captures CDX par compte

### 03_osm/ : OpenStreetMap
- changesets_apicard1.xml, cs_*.osc.xml, node_*_history.xml : les 13 éditions d'Alain (lieux, dates, anciens noms)

### 04_cv_linkedin_doyoubuzz/
- camille_CV_ATS_LinkedIn.pdf (+ page1/page2.png) : CV de Camille, document joint à son post LinkedIn → « Permis B », Mundolsheim, 36 ans, camille.martin.90@gmail.com, astronomie/astrophotographie
- camille_linkedin_post_capture_*.jpg : captures du post
- charles_CV_doyoubuzz_capture_20261202.pdf/.jpg + _page.html + _texte.txt : CV de Charles (le PDF d'origine est derrière un captcha DoYouBuzz, non contourné)
- BROKEN_*.html : anciens « PDF » cassés = en réalité la page captcha de DoYouBuzz (gardés pour traçabilité)

### 05_ufotopia/
- ufotopia_*.body/.headers : page, script.js (commentaire « /join #private Th3yAr3Watch1ngUs »), css
- crtsh_ufotopia.json/.html, liste_hotes_crtsh.txt, test_sous_domaines.txt : transparence des certificats + 1 GET par hôte listé
- leurre_underground.html, sous_domaines_reponses/ : pages leurres
- irc_index.html, irc_config.json : client IRC gamja → wss://irc.ufotopia.fr/webirc
- rdap_ufotopia.json : enregistrement du 21/08/2026, titulaire anonymisé

### 06_github/
- Cam-Code-90/ : profil, dépôts, abonnés (driftptr, 3ll1maCipher), irc-ufotopia.bundle (clone complet), gitlog, commit_d62f0e2_env_fuite.txt (#secret / T3llN0on3)
- driftptr/ : profil, dev-tools.bundle, dev-tools_sync_paths.py (« /Users/charles.picard/… ») → driftptr = Charles
- 3ll1maCipher/profil.json : bio « … ufotopia.fr », créé le 12/08/2026
- forks_Malware-Research-Hub.json : fork de Cam-Code-90 le 09/09 (lien IRC ↔ GitHub)

### 07_irc/
- irc_private_2026-09-09.txt : #private (clé publique dans script.js) — Cam_Code_90 / driftptr, « la voiture on en parle ? »
- ⚠ irc_secret_2026-09-09.txt : #secret (clé fuitée dans un .env supprimé, accès lecture seule autorisé par l'enquêteur) — AVEUX de Camille (éclipse du 12/08 + haunted hotel), lien OneDrive, .onion

### 08_permis/
- retrait_permis.jpeg / retrait_permis_camille.pdf : lettre 48SI, M. MARTIN Camille né le 09/03/1990, permis sans aucun point depuis le 09/12/2019 (OneDrive partagé par driftptr dans #secret)

### 09_sandrine/ : Bluesky san-keller + Pixelfed sandrine-k (JSON + médias)

### 10_divers/ : Meetup (alibi d'Alain le 03/09), page Gendarmerie (article détourné par rpicard5), bibliothèque, sorties Sherlock, script de collecte

### 11_video_onion/
- video_onion.mp4 (fournie par l'enquêteur, depuis le .onion) vs original_youtube_quyXS4a0JGQ.mp4 (« 11B-X-1371 »)
- spectro_full.png / spectro_original_youtube.png : spectrogrammes → « You are already dead » (~0–35 s) et « We are the antivirus » (~63–85 s)
- scenes_sheet.jpg : changements de scène
- Résultat : audio IDENTIQUE au bit près, aucune image différente (comparaison image par image, seuil bas), aucune donnée cachée dans le MP4 → le « message caché » est celui de l'original (spectrogramme).

### 12_haunted_hotel/ : photos Google Maps de l’hôtel abandonné de Saint-Hippolyte (invader : gmaps_photo_3)
### 13_blog_jean_benoit/ : blog Wix « Crayon Éclairé » de Jean Benoit (3 articles, HTML, RSS, sitemap, images)

### 14_chloe/
- NOTES_chloe.md : synthèse de l'approfondissement sur Chloé (posts, lieux, FAV, Sherlock, lecture de « ta soeur »)
- lens_donon_capture.jpg : Google Lens → post du 28/07 = Temple du Donon
- lens_defile_ORT_capture.jpg : Google Lens → post du 10/08 = défilé DNMADE ORT Strasbourg
- (source en ligne, non téléchargeable : https://www.jds.fr/manifestations-et-animations/festival/foire-aux-vins-fav-colmar-123521_A → FAV 2026 du 31/07 au 09/08, 11h–1h ; Gims le 04/08)

### 15_alain/
- NOTES_alain.md : chronologie des sorties d'Alain (OSM + posts), analyse de l'hypothèse « usage le soir »
- jds_cine_plein_air_mamma_mia_WebFetch_20261206.txt : séance du 26/08 à La Wantzenau partagée par Alain
- (10_divers/pastebin_u_apicard1_20261206.html : compte pastebin apicard1 créé le 03/08/2026)

### 16_jean_benoit/
- NOTES_jean_benoit.md : synthèse (surveillance de la rue, blog, passage sur l'IRC, absence de #private/#secret, remarque sur le masque d'hôte partagé)

### 17_rpicard5/
- NOTES_rpicard5.md : analyse du profil (photos reprises du web, date fausse, incohérence de nom)
- lens_exact_mandragore.jpg : Lens, correspondances exactes de la photo « Au bar avec ma cousine » (photo promo du bar, en ligne depuis 2016)
- lens_exact_cosmos.jpg : Lens, correspondance exacte de la photo du Cosmos (article Pokaa 17/04/2023)
- lens_avatar_rpicard5.jpg : Lens sur l'avatar, aucune correspondance
- source date d'inauguration du Cosmos : https://www.strasbourg.eu/-/webmag-ing-cosmos-20230603 (inauguré le vendredi 2 juin 2023)

---

<a id="annexe-c"></a>
# Annexe C — Journal d'enquête

*Source : `evidence/journal_preuves.md` — carnet de bord chronologique tenu pendant l'enquête (2 au 6 décembre 2026), corrections comprises. Certains chemins de fichiers cités datent d'avant la réorganisation du dossier `evidence/` ; les chemins actuels sont dans l'annexe B.*

Méthode : API publique Mastodon (lookup/statuses/followers/following) via navigateur, sans connexion.

### Comptes et liens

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

### Faits clés horodatés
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

### Alain : localisation par OSM (api/0.6/changesets?display_name=apicard1)
13 changesets, presque tous en soirée à Strasbourg (Krutenau, Petite France), source « local knowledge » :
Les Opportunistes (07-17 21:39), Carrefour City (07-18), Du pain et des gâteaux (07-19), Lalibela (07-20 20:28), Pharmacie Mundolsheim (07-21), Origano (07-24 19:18), Purattu (08-08), Boulangerie Keil (08-15), Librairie Farfafouilles (08-15), Bistrot des Copains (08-19), Aux temps Suspendus (08-20), Au petit tonnelier (08-31 20:24), Drunky Stork Social Club (09-01 20:37).
Posts concordants : resto Krutenau (07-17 22:14), café terrasse (07-18), photos de restaurant le 09-03.

### Écartés / à ne pas utiliser
- pastebin.com/u/apicard1 : pastes de spam crypto (« Changelly exploit »…), sans lien avec le personnage → probable homonyme ou bot.
- Photo CTF de Charles (117196393207230037) : affiche des identifiants d'une vraie plateforme Epitech → hors périmètre (intrusion), non exploité.
- EXIF : Mastodon supprime les métadonnées (vérifié sur 6 JPG) → rien à tirer.
- QR du badge FAV : non décodable (image générée).
- @TraductionsAllemand (suivi par Alain) : compte de 2025, probable vraie personne → non creusé.

### ufotopia.fr
- Page publique : terminal « follow the white rabbit ». script.js (lien direct de la page) : commandes help/whoami/rabbit/exit ; chemins /f/u/z/z/i/n/g/… = « fuzzing are forbidden » → piège anti-fuzzing, non suivi.
- Commentaire en clair à la fin de script.js : `// /join #private Th3yAr3Watch1ngUs`.
- Wayback CDX ufotopia.fr* : aucune capture.

### Mise à jour 2 (2026-12-02, ~11h)
#### Historique des modifications Mastodon (/api/v1/statuses/:id/history)
- Post éclipse de Camille 117087499927713454 : 6 versions. La v1 (2026-08-13 09:31) contient l'image
  https://files.mastodon.social/media_attachments/files/117/087/489/669/665/211/original/b0ba8d736f2fe89c.png
  → Citroën C3 Picasso BLEUE presque entière, garée en bord de champ au coucher du soleil (plaque hors champ).
  v3/v4 (2026-08-14 08:14) : 6eff6c80b3c3b427.jpeg, même scène légèrement recadrée.
  v5 (2026-08-14 09:07) : recadrage d8054a496609c7f1.jpeg, la voiture est presque coupée. v6 : ajout de #EclipseEnSolo.
  → Camille a retiré volontairement la voiture de l'image, 1 h avant de publier son offre d'emploi et le jour même où Annabelle écrit qu'il n'a pas le permis.
- Chloé : images remplacées sur 117037138639104752 (orig. 7e02cd5679f0b891.jpg), 117042471524191278 (orig. 4d450ce5b5527a25.png) ; texte ajouté après coup sur 117031030534067487.
- EXIF des originaux : supprimés par Mastodon (le chunk eXIf des PNG ne contient que les dimensions).

#### Google Lens (lens.google.com/uploadbyurl)
- Alain 2026-09-03 (181089bcd9425e20.png et 6696efe451e5f1ba.png) → La Fignette, 5 rue de la Vignette, Strasbourg Petite France (auvent « LA… »).
- Alain 2026-07-18 « café en terrasse » (910a09ca09561933.png) → Café Brant, place de l'Université, Strasbourg.
- Sandrine 2026-09-01 18:35 (f155d50ce6003728.png) → terrasse flottante « Le Lavoir », sur l'Ill, Strasbourg. Le même soir à 20:37, Alain modifie la fiche OSM du Drunky Stork (Petite France).
- Sandrine 2026-07-31 « terrasse à midi » (4a78fde752b6b1ad.jpg) → correspondance faible : La Taverne du Quai (Petite France).

#### OSM : anciens noms des lieux modifiés par Alain
- node 1211141262 : Phanthong → Purattu (édité par apicard1 le 2026-08-08).
- node 6400364590 : Le Transsibérien → Les Opportunistes (renommé en 2026-01, apicard1 édite le 2026-07-17).

#### ufotopia.fr
- Commande `/join #private Th3yAr3Watch1ngUs` tapée dans le terminal → « command not found » (ce n'est pas une commande du terminal).
- Transparence des certificats (crt.sh, passif) : des dizaines de sous-domaines créés en masse le 2026-09-02 (agency, archive, operation, secrets, classified, matrix…), qui ressemblent à des leurres anti-énumération. 3 certificats à part le 2026-09-03 : www., underground., paste. → NON visités en attente de validation (risque d'être assimilé à du fuzzing).

### Mise à jour 3 (2026-12-02, ~11h20)
- underground.ufotopia.fr (trouvé via crt.sh) : page générique « UNREGISTERED NODE DETECTED… La transmission a été enregistrée ». Le nom d'hôte affiché est injecté par JS (window.location.hostname) → même page pour tous les sous-domaines = LEURRE qui enregistre les visiteurs. Exploration des sous-domaines stoppée.
- paste.ufotopia.fr : la page ne charge pas (navigation en échec).
- Recherche Mastodon (hashtags ufotopia/EclipseEnSolo/Mundolsheim, comptes « ufotopia », « Crayon Eclairé ») : rien de lié à l'enquête ; les comptes qui sortent sont de vraies personnes, non exploités.

### Mise à jour 4 (2026-12-02, ~12h)
#### Sherlock (venv local, --folderoutput evidence/sherlock)
- apicard1 : beaucoup de « trouvés », mais vérification faite ce sont des homonymes antérieurs à 2026. GitHub : Andrew Picard, San Diego, 2023. Chess.com : US, 2018. Duolingo : « andrew picard ». Docker Hub : 2024. Pastebin : spam. → FAUX POSITIFS. Seul OpenStreetMap est le bon.
- JeanBenoit / camille_martin_90 / chrlspicard / alain-picard : résultats non pertinents (nom commun, faux positifs du proxy : 7Cups, Bandcamp…).
- san-keller (2e pseudo annoncé dans la bio Mastodon de Sandrine) : 
  * Bluesky san-keller.bsky.social « Sandrine K », créé 2026-07-13 (même jour que Mastodon). Posts : localisation/travail ; 2026-08-05 image « Navigation » (canal, style Amsterdam) ; 2026-08-14 « #wheelsupagain » ; lien vers Pixelfed.
  * Pixelfed gram.social/sandrine-k « SandrineKeller », créé 2026-07-13, « Travel - Photo - Freelance », 8 posts (07-13 → 08-29) : kougelhopfs « fin de journée au centre » (07-18), dunes « duinen » + plage (07-28), musée (08-02), restaurant (08-19), galerie Barcelona/Paris (08-29).
  * Jenny17@gram.social (abonnée de s_keller sur Mastodon) : « JENNY Pisenlit », créé 2026-11-25, 0 post → probablement sans intérêt.
#### Wayback Machine (CDX)
- POST SUPPRIMÉ d'Alain : https://mastodon.social/@apicard1/117009002092709312 (capturé le 2026-07-30 13:39, API capturée aussi)
  Texte : « Ça fait du bien de déconnecter un peu du boulot. Mais qui est sur Mastodon fin juillet ? #vacances » + selfie miroir (alt « Selfie »), image sauvegardée dans evidence/alain_selfie_supprime_20260730.png
  Contexte : s_keller « ça te va bien, et mes photos tu as aimé ? 🤭 » → Alain « Merci. Oui. Elles sont très bien, ça m'a fait très plaisir ! » (la réponse est toujours en ligne, le post d'origine a été supprimé).
- Image v1 de l'éclipse de Camille (avec la C3) sauvegardée : evidence/camille_eclipse_v1_C3.png
#### Meetup
- Lien RSVP d'Alain (post 2026-09-01) : « Weekly Language Exchange », jeudi 3 sept. 2026 19h–21h, Chez les Lùschtig, 86 Grand'Rue, Strasbourg. Le même soir (20h45 locale), Alain poste deux photos de La Fignette (5 rue de la Vignette), à table face à une autre personne.
#### ufotopia.fr
- RDAP AFNIC : domaine enregistré le 2026-08-21, titulaire anonymisé (« Ano Nymous »), registrar Scaleway → rien de plus, pas creusé (risque « méta »).

### Mise à jour 5 (2026-12-02, ~12h30)
#### Wayback : comparaison des statuts archivés avec les statuts actuels
- annabelle_67, camille_martin_90, charles_pi, chloepicard, JeanBenoit, s_keller, rpicard5 : tous les statuts archivés existent encore → aucune autre suppression détectée. Seule suppression : le post d'Alain 117009002092709312.
- Limite : la plupart des captures datent du 16 au 30/11/2026. Les seules captures « d'époque » (2026-07-30) concernent Alain et s_keller.
- CV doyoubuzz de Charles : la page archivée (2026-11-16) et la page actuelle sont identiques (stage Sogeti janvier 2026). Le PDF est derrière un captcha anti-robot → non contourné.
  À noter : le CV ne mentionne pas le stage d'été annoncé sur Mastodon (17/07 « stage pour cet été », 19/07 « prêt à commencer demain »).
#### C3 Picasso
- Google Lens sur l'image v1 de l'éclipse : toutes les correspondances = Citroën C3 Picasso (modèle confirmé).
- Aucune autre photo de voiture chez Annabelle, Alain, Jean Benoit ou rpicard5 → lien C3 / Annabelle pas encore établi par une source.
- Géolocalisation du champ : coucher du soleil le 12/08 vers l'ouest-nord-ouest (azimut ≈ 293°), collines basses avec un mât à droite. Pas de point de repère identifiable → non concluant.
#### rpicard5 (compte créé le 2026-11-23, 5 posts le même jour)
- Avatar masculin, mais appelle Annabelle « ma cousine ».
- Lens : « ouverture du cinéma en juin » = Le Cosmos (ex-Odyssée), Strasbourg ; « au bar avec ma cousine » = La Mandragore, 1 rue de la Grange, Strasbourg.
- Le 23/11, répond au fil sur le carburant (Annabelle/Jean Benoit, sept.) avec un article France 3 sur un réseau de vols → oriente vers une piste EXTÉRIEURE. Compte tardif, qui détourne l'attention : suspect (complice ou fausse piste).

### Mise à jour 6 (2026-12-02, ~12h45)
#### Où se trouve le mot de passe
- Dernière ligne de https://ufotopia.fr/script.js (fichier chargé par la page d'accueil) : `// /join #private Th3yAr3Watch1ngUs`. Il n'est pas dans le HTML.
- www.ufotopia.fr = contenu identique (même etag, même script.js). Le serveur répond la même page d'accueil pour n'importe quel chemin (/f, /f/u/…) → pas de contenu caché derrière ces chemins.
- Recherches web sur « Th3yAr3Watch1ngUs » et « ufotopia » : rien d'utile. L'endroit où utiliser le /join reste inconnu.
#### LinkedIn de Camille (profil public)
- Profil : Mundolsheim. Partage d'il y a environ 2 mois avec ce commentaire : « Ca justifie les tentatives intempestives de connexion sur mes réseaux ! j'ai des demandes de reset de mot de passe toutes les semaines. »
#### rpicard5
- Sherlock : TikTok/Trello/YouTube/PyChess = faux positifs (404 ou pages génériques). Pas d'autre présence.
- L'article qu'il partage (FB France 3 : « cinq personnes âgées de 27 à 48 ans mises en examen après une série de v… ») correspond à l'affaire Gendarmerie 2026 « Haute-Savoie : interpellation d'une bande organisée spécialisée dans les vols de MÉTAUX » (tribunal de Bonneville).
  → Ce n'est ni du carburant, ni l'Alsace. « un vrai réseau qui tourne dans la région… le même genre d'affaire » est FAUX → désinformation qui détourne les soupçons vers l'extérieur.

### Mise à jour 7 (2026-12-02, ~13h30) — PERCÉE ufotopia
#### crt.sh, liste complète (70 hôtes) → une requête GET par hôte listé (aucun nom deviné)
- Leurres : environ 40 hôtes renvoient la page générique « UNREGISTERED NODE » (md5 918f4d49), environ 20 ne répondent pas.
- Différents : irc. (client IRC web gamja → wss://irc.ufotopia.fr/webirc, cert. du 2026-08-23), e1m1. (Doom, 2026-08-23), admin. (302 → page de connexion, 2026-08-24, NON exploré), blackbox. (PrivateBin), anomaly. (Jeu de la vie), index. (miroir textfiles) → ces trois derniers sont des leurres thématiques.
#### IRC irc.ufotopia.fr : `/join #private Th3yAr3Watch1ngUs` (clé trouvée en commentaire dans le script.js public). Lecture seule, aucun message envoyé.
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
#### GitHub Cam-Code-90 (trouvé via la liste des forks de darama22/Malware-Research-Hub, fork daté du 2026-09-09 20:13 UTC = 22:13 heure FR)
- Compte créé le 2026-07-22. Followers : driftptr, 3ll1maCipher, Dvurechensky ; following : driftptr.
- Repos : irc-ufotopia (perso, « IRC ufotopia.fr », serveur ergo), plus des forks d'outils offensifs (bbot, hexstrike-ai, deepdarkCTI, ergo, Malware-Research-Hub…).
- Commits de irc-ufotopia : auteur « epitech » <camlle.martin.90@gmail.com> (avec une faute de frappe : camlle au lieu de camille).
- Commit d62f0e2 « add temporary environment configuration » ajoute un .env : IRC_CHANNEL=#secret / IRC_CHANNEL_PASSWORD=T3llN0on3 ; supprimé ensuite par 7d0a7c4 « remove accidentally committed environment file ».
- La tentative de rejoindre #secret avec cette clé a été BLOQUÉE de mon côté (identifiant fuité dans un dépôt = accès non autorisé). Décision laissée à l'utilisateur et à la responsable (cas limite « espace privé »).

### Mise à jour 8 (2026-12-02, ~14h15) — #secret, aveux de Camille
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
#### OneDrive (lien envoyé par driftptr) : « retrait_permis.jpeg »
- Lettre 48SI, Ministère de l'Intérieur : « M. MARTIN Camille, né le 09/03/1990 ». Permis à 0 point depuis le 09/12/2019 → « vous n'avez plus le droit de conduire un véhicule ». Liste d'infractions : Strasbourg, Mulhouse, Colmar, Haguenau, Schiltigheim, Illkirch, Bischheim, Sélestat.
  → Le « Permis B » de son CV est un MENSONGE. Annabelle a raison sur le fond (« pas titulaire du permis »).
#### Identités
- driftptr = Charles Picard : github.com/driftptr/dev-tools/sync_paths.py contient « /Users/charles.picard/Documents/dev/freelance-july2026 » ; adresse de commit driftptr@proton.me ; SoundCloud driftptr = morceau « fldng » partagé par @charles_pi le 27/07.
  → Charles n'était donc pas en « stage » cet été mais en freelance (dossier « freelance-july2026 »), ce qui colle avec l'absence de stage d'été sur son CV.
- 3ll1maCipher (GitHub, créé le 2026-08-12, le JOUR de l'éclipse) : nom « PWN-KM1-404 », bio « Sometimes, the most dangerous lie is wearing a face that was never yours / ufotopia.fr » → c'est le LIEN dans l'histoire entre Camille et ufotopia.fr. Suit/est suivi par Cam-Code-90.
- Dvurechensky : vrai compte russe qui suit des centaines de milliers de comptes → bruit, ignoré.
- Pastebin pour 3ll1maCipher / Ell1maCipher / PWN-KM1-404 / Cam_Code_90 / driftptr : 404. Le « pastebin » de Camille est peut-être blackbox.ufotopia.fr (PrivateBin) → il faut un lien complet.

### Mise à jour 9 (2026-12-02, ~23h40) — vidéo du .onion et réarchivage
- Vidéo du .onion (fournie par l'enquêteur) comparée à l'original YouTube quyXS4a0JGQ (« 11B-X-1371 », Parker Warner Wright, 2015) :
  * mêmes caractéristiques (1920x1080, 25 i/s, 2991 images, 119,699 s, AAC 44,1 kHz)
  * audio décodé IDENTIQUE au bit près (md5 du PCM)
  * comparaison image par image en pleine résolution (seuil de 22/255, plus de 60 px) : 0 image différente
  * structure MP4 : aucune boîte en trop (ftyp/moov/udta « ©too »/free/mdat), pas de données après la fin
  * spectrogramme : « You are already dead » et « We are the antivirus », présents AUSSI dans l'original
  → Le « message vraiment bien caché » dont parle Camille = les messages du spectrogramme de l'original. Pas de modification propre à Camille dans le fichier.
- Réarchivage complet : voir INDEX.md. Les faux PDF (page captcha DoYouBuzz) sont renommés en BROKEN_*.html. Nouveaux PDF valides : CV de Camille (LinkedIn), CV de Charles (capture), lettre de retrait de permis.

### Mise à jour 10 (2026-12-02, ~23h55) — haunted hotel et Instagram
- « haunted hotel » = très probablement l'hôtel abandonné « hanté » de la RN83, 1 chemin de la Werb, 68590 Saint-Hippolyte (près de Sélestat, ville qui figure aussi dans la lettre 48SI de Camille). Fiche Google Maps « Hôtel abandonné » (Maison hantée).
- Photos publiques de la fiche : photo n°3 = « space invader » en pixel art noir sur fond rouge peint dans une fenêtre → correspond à « la ou j'ai taggé mon invader, ca se voit sur les photos référencées ». Fichiers : 12_haunted_hotel/. HYPOTHÈSE forte, auteur non prouvé.
- Instagram : seules les pages de profil publiques ont été consultées (sans compte).
  * camille_martin_90 : « Profile isn't available » ; cam_code_90, 3ll1macipher, ell1macipher, pwn_km1_404, camille.martin.90… : rien.
  * annabelle_67 (privé, 67 abonnés), chloepicard (561 abonnements), apicard1 (posts datés de 2012), cam_90 (privé) → homonymes / vrais comptes probables, NON exploités.
  → Le « post insta » de Camille n'a pas été trouvé.

### Mise à jour 11 (2026-12-02, ~23h55) — vidéo / pastebin, vérifications complémentaires
- Code source de la page .onion (fourni par l'enquêteur) : une simple balise <video src="/video.mp4"> + script lecture/pause. Pas de texte, pas de lien, pas de commentaire.
- Description YouTube de l'original : « Are you watching? » (Parker Wright, 30/09/2015).
- Spectrogrammes linéaires par tranches de 30 s (11_video_onion/spectro_lin_*.png) : seulement le contenu de l'original.
- Différence moyenne et maximale sur toutes les images (11_video_onion/diff_moyenne*.png, diff_max.png) : bruit de compression qui suit les contours de la scène, aucun texte ni filigrane (écart moyen ≈ 1/255, pic 112 sur un mouvement de main).
- Recherche de « blackbox », « privatebin » ou d'un lien ?id#clé dans toutes les preuves et dans tout l'historique git de irc-ufotopia : rien.
→ Conclusion : la vidéo du .onion = 11B-X-1371 réencodée (Lavf60.16.100), sans ajout. Le « message vraiment bien caché » = le spectrogramme de l'original (« You are already dead », « We are the antivirus »).
→ Le « pastebin » de Camille est sans doute blackbox.ufotopia.fr (PrivateBin), mais aucun lien de paste n'a été trouvé. Deviner un identifiant = brute-force, interdit → piste ouverte, à mettre dans « ce qui reste à éclaircir ».

### Mise à jour 12 (2026-12-03) — dump complet de l'IRC
- Client Python en lecture seule (websocket wss://irc.ufotopia.fr/webirc) : LIST, MODE, TOPIC, CHATHISTORY LATEST 1000 sur les 12 salons. Fichiers : 07_irc/irc_dump_brut_tous_salons.txt et irc_tous_salons_trie.txt.
- Serveur ergo-2.19.1, réseau « Ufotopia », créé le 2026-09-09 19:39:54 UTC.
- Modes : #private +k (Th3yAr3Watch1ngUs) ; #secret +kCmnst (T3llN0on3), +s = salon secret, absent de LIST. Aucun salon n'a de sujet (topic).
- Les historiques complets de #private (37 messages dans l'histoire) et #secret (104) confirment mot pour mot les transcriptions précédentes. Horodatage serveur en UTC : 21:19 UTC = 23:19 heure FR.
- Salons publics (#general, #osint, #cyber… : 25 messages) : uniquement d'autres enquêteurs à partir du 24/11 (Chronos, axelh, jason_wai…) → rien de lié à l'histoire.
→ Rien de nouveau sur le pastebin ni sur la vidéo dans l'IRC.

### Mise à jour 13 (2026-12-03) — essai « 11B X 1371 » comme identifiant pastebin.com
- Idée : un identifiant pastebin.com fait 8 caractères alphanumériques, comme 11BX1371. 10 variantes testées (11BX1371, 11bx1371, 11Bx1371, 11bX1371, 11B-X-1371, 11b-x-1371, 11B_X_1371, 11BX-1371, 11B-X1371, « 11B X 1371 ») sur /<id>, /raw/<id> et /u/<id> → toutes en 404.
- Contrôle : pastebin.com/u/apicard1 et /archive répondent bien → ce n'est pas un blocage.
- Pas testé sur blackbox.ufotopia.fr (fuzzing interdit sur ufotopia.fr ; un identifiant PrivateBin fait 16 caractères hexadécimaux, de toute façon incompatible).

### Mise à jour 14 (2026-12-03) — blog de Jean Benoit « Crayon Éclairé »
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

### Mise à jour 15 (2026-12-03) — historique ancien des salons publics de l'IRC (correction)
- Mon dump précédent (CHATHISTORY LATEST/BEFORE) ne renvoyait que la fin de l'historique des salons publics. Nouveau dump avec CHATHISTORY AFTER depuis le 01/08 → 07_irc/irc_dump_publics_depuis_aout.txt, et extrait propre 07_irc/irc_publics_avant_novembre.txt.
- #general, 2026-09-10 20:41:40 UTC (22:41 heure FR) : <Crayon_eclaire> « Rester éclairé : jeanbenoitlehmann.wixsite.com/crayoneclaire » (arrivée à 20:41:14, départ à 20:42) → c'est Jean Benoit (signature « Crayon Eclairé » sur Mastodon) qui donne lui-même son blog sur le serveur de Camille, le soir qui suit les aveux de #secret (nuit du 9 au 10/09). Chemin dans l'histoire VALIDE vers le blog.
- Seuls comptes enregistrés (NickServ) vus sur le serveur : Cam_Code_90 et Ell1maCipher → cohérent avec un seul propriétaire, Camille.
- #gaming 2026-09-09 19:38 UTC : <Ell1maCipher> « hey il y a des gamers dans le chan ? ».
- Autres messages de septembre dans les salons publics (#cyber, #osint « winston_smith : J'ai l'impression d'être sur écoute », #urbex « userg9osjb8 : Je suis du bas-rhin… spots a partager », #ufo, BobLazar…) : pseudos anonymes sans lien démontré avec les personnages → ambiance ou figurants, gardés pour mémoire.

### Mise à jour 16 (2026-12-03) — Sherlock sur les nouveaux pseudos
- jeanbenoitlehmann, crayoneclaire, Crayon_eclaire : YouTube 404, Houzz = page anti-bot (renvoie 200 même pour un pseudo inexistant), omg.lol 404, Pychess 429 → TOUS FAUX POSITIFS.
- Ell1maCipher : YouTube 404 → faux positif.
- sandrine-k : Duolingo « Sandrine » créé en 2014 ; SoundCloud « Sandrine-k » avec des reposts d'il y a 12 ans ; Substack → sandrinek (sans lien) → vraies personnes homonymes antérieures à 2026, NON exploitées.
- Pseudos anonymes des salons publics (winston_smith, userXXXX…) : non lancés (noms trop génériques, risque de cibler de vraies personnes).
→ Aucune nouvelle présence en ligne pour les personnages.

### Mise à jour 17 — 2026-12-06 : recherche du site d'Alain (en cours)
- Pistes vérifiées sans résultat : champs du profil Mastodon @apicard1 (aucun, y compris la capture Wayback du 30/07/2026 13:18), profil OSM (description vide), sites ajoutés dans ses éditions OSM (tous des commerces), Panoramax (images de l'Eurométropole, pas d'Alain), GitHub (apicard1, apicard, alainpicard… = homonymes réels antérieurs à 2026, non exploités), recherches web, Bluesky/Pixelfed de Sandrine.
- Billet Meetup du 21/07 (photo d'Alain) : nom de membre Meetup « apicard », groupe « FRENGLISH Paris France ». Liste des participants Meetup = connexion requise → non consultée.
- **pastebin.com/u/apicard1 réévalué** : le compte a été créé le lundi 03/08/2026 04:57 CDT (11:57 heure de Paris), donc pendant la période de l'affaire. La barre latérale « crypto » était la liste des pastes publics du site, pas ceux du compte. Aucun paste public, 116 vues. → probablement le compte d'Alain ; pastes éventuels non listés. Fichier : 10_divers/pastebin_u_apicard1_20261206.html
- Source exacte du CV de Camille (P-11) : https://www.linkedin.com/posts/camille-martin-08016b425_cv-camille-martin-ats-ugcPost-7493949519575973888-0s7K/ ; l'identifiant LinkedIn date le post du 14/08/2026 08:39:56 UTC (10:39 heure de Paris), 16 min avant l'offre Mastodon.
- Test de domaines évidents (sur accord de l'enquêteur ; vérification d'existence uniquement, via RDAP AFNIC / Verisign) : alainpicard.fr/.com, alain-picard.fr/.com, apicard.fr/.com, apicard1.fr/.com, picard-traduction.fr/.com, picardtraduction.fr/.com, traduction(s)-picard.fr, apicard-traduction.fr, alainpicard-traduction.fr, picard-translation(s).com, picard-localisation.fr, apicard-translation.com → inexistants, ou enregistrés avant 2026 (alainpicard.com 2009, apicard.com 2010, apicard.fr 2024) = tiers réels, non consultés.
- Plateformes d'hébergement (wixsite, wordpress.com, github.io, carrd, canalblog, over-blog, blogspot) pour alainpicard / apicard / apicard1 : rien de lié (apicard.carrd.co = illustratrice thaïlandaise).
- Sherlock « apicard » : Crowdin (Antoine Picard), about.me (Alexandra Picard), GitLab (Alexandre Picard, 2023), pastebin.com/u/apicard (créé en 2020) = homonymes ; Gitea « Apicard » créé le 30/11/2026, vide. Rien d'exploitable.
- Bilan : site d'Alain toujours introuvable par recherche passive.

### Mise à jour 18 — 2026-12-06 : approfondissement Chloé
- Voir evidence/14_chloe/NOTES_chloe.md.
- Lieux : Temple du Donon (28/07, Lens), FAV Colmar (03–05/08, stand « L'atelier du burger », badge TECHNIQUE/ROAD 04/08), défilé ORT Strasbourg (10/08, Lens), festival FARSE Strasbourg (27–30/08).
- FAV 2026 : 31/07–09/08, ouverte 11h–1h ; 04/08 = concert de Gims (JDS).
- Remplacements d'images (04/08, 05/08) = mêmes photos en meilleure qualité → pas un indice (correction de P-36).
- « ta soeur a emmené sa voiture au garage » : décrit la démarche de la cliente (conso, usure) → lapsus probable de Camille, n'implique pas Chloé.
- Sherlock chloepicard / chloe_picard : homonymes antérieurs à 2026 ou faux positifs.
- Bilan : aucun élément ne prouve que Chloé conduit ou a pris la voiture ; seuls indices de connaissance : boost « pas de permis » + 😎 (15/08).

### Mise à jour 19 — 2026-12-06 : Alain et la voiture
- Voir evidence/15_alain/NOTES_alain.md : 13 éditions OSM datées (dont 5 en soirée, jusqu'à 23:39) dans le centre de Strasbourg, une à Mundolsheim (pharmacie, 21/07) ; pause pendant les vacances (≈ 29/07–03/08).
- 26/08 : Alain partage une séance de ciné plein air à La Wantzenau (19h, film vers 21h).
- Hypothèse H4 renforcée (sorties du soir + épouse sous somnifère + récit du somnambulisme venant de lui), mais aucune preuve qu'il prend la voiture d'Annabelle.
- Correction (remarque de l'enquêteur) : le somnambulisme d'Annabelle n'est pas rapporté par Alain seul ; Camille parle aussi de « la nightwlaker » dans #secret (P-18). Rapport, mindmap et NOTES_alain corrigés.

### Mise à jour 20 — 2026-12-06 : Jean Benoit
- Blog inchangé (sitemap au 06/12 = 3 articles). Relecture : « quand la maison est VIDE », « je connais quelqu'un dans ma rue » qui poste ses photos juste après ses sorties.
- IRC : Crayon_eclaire rejoint les 10 salons publics le 10/09 à 22:41 (auto-join), poste son blog, part 53 s plus tard. Jamais présent dans #private/#secret (septembre : seulement Cam_Code_90, driftptr, Ell1maCipher).
- Masque d'hôte partagé avec des pseudos anonymes de figurants → non exploité pour l'identification.
- Conclusion : témoin probable (« au courant »), non établi. Voir 16_jean_benoit/NOTES_jean_benoit.md.

### Mise à jour 21 — 2026-12-06 : rpicard5 = profil fabriqué
- Lens « correspondances exactes » : la photo « Au bar avec ma cousine » est la photo promo de La Mandragore (en ligne depuis 2016) ; la photo du Cosmos vient d'un article Pokaa du 17/04/2023.
- Le Cosmos a été inauguré le 2 juin 2023 (strasbourg.eu) → « Présent à l'ouverture du cinéma en juin dernier » (posté en nov. 2026) est faux.
- Se dit cousin·e d'Annabelle (née Martin) avec le nom Picard (nom du mari) : incohérent.
- Conclusion : persona fabriqué qui oriente vers un « réseau » extérieur ; auteur inconnu (mode opératoire compatible avec les faux profils avoués par Camille, non prouvé). Voir 17_rpicard5/NOTES_rpicard5.md.

### Mise à jour 22 — 2026-12-06 : asta56
- API Mastodon (06/12) : compte créé le 16/11/2026, aucun nom, aucun avatar, 0 publication mais `last_status_at` = 2026-11-24 → une publication a existé puis a été supprimée. Suit JeanBenoit, apicard1, charles_pi, camille_martin_90, chloepicard (pas Annabelle). 0 abonné.
- Wayback : captures du profil seulement à partir du 25/11/2026 (après la suppression) ; contenu non récupérable (Internet Archive par intermittence hors ligne).
- Conclusion : compte observateur, créé pendant la période où l'affaire est déjà enquêtée ; rien ne le relie à un personnage → non exploité (classé dans les impasses).

### Mise à jour 23 — 2026-12-06 : point d'entrée vers ufotopia.fr documenté
- Chemin retenu : pseudo de Camille (« Cam_90 », nom affiché Mastodon) → GitHub Cam-Code-90 → dépôt irc-ufotopia, description « IRC ufotopia.fr » (06_github/Cam-Code-90/repos.json) → ufotopia.fr ; confirmé par la bio de 3ll1maCipher (« ufotopia.fr »). La liste des forks du dépôt cité dans #private sert de confirmation ultérieure (Cam_Code_90 = Cam-Code-90).
- Rapport finalisé (v1.0).
- Correction (remarque de l'enquêteur) : le compte GitHub de Camille a été obtenu via son CV LinkedIn. L'adresse du CV, camlle.martin.90@gmail.com (faute de frappe comprise), est exactement l'adresse d'auteur des commits de Cam-Code-90 → dépôt « IRC ufotopia.fr » → ufotopia.fr. P-11, P-16, chaîne des pivots et rapport corrigés.
- Précision (enquêteur) : chemin exact = post LinkedIn du CV → profil LinkedIn de Camille → rubrique « Coordonnées » → lien GitHub Cam-Code-90. L'e-mail du CV identique à l'auteur des commits sert de confirmation. Capture attendue : 04_cv_linkedin_doyoubuzz/camille_linkedin_coordonnees.png.

---

<a id="annexe-d"></a>
# Annexe D — Glossaire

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
