---
type: preuve
id: P-17
fiabilite: "Établi"
date_fait: "2026-09"
date_collecte: "2026-12-02"
tags: [preuve]
---
# P-17 · Commit d62f0e2 : la clé de #secret a fuité dans un .env


> [!quote] Ce que la source montre
> « add temporary environment configuration » ajoute IRC_CHANNEL=#secret et IRC_CHANNEL_PASSWORD=T3llN0on3 ; le commit suivant supprime le fichier, mais l'historique public le conserve.

| | |
|---|---|
| **Fiabilité** | Établi |
| **Date des faits** | 2026-09 |
| **Date de collecte** | 2026-12-02 |
| **Personnes** | [[Camille Martin]] |

## Source
- https://github.com/Cam-Code-90/irc-ufotopia/commit/d62f0e2
- https://github.com/Cam-Code-90/irc-ufotopia/commit/7d0a7c4

## Méthode / outil
Lecture de l'historique git public (git log -p).

## Fichiers archivés
- [[evidence/06_github/Cam-Code-90/commit_d62f0e2_env_fuite.txt]]
- [[evidence/06_github/Cam-Code-90/commit_7d0a7c4_env_supprime.txt]]

← [[00 Affaire Picard]] · [[Registre des preuves]]
