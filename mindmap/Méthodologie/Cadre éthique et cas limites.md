# Cadre éthique et cas limites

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
