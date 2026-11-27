# reddit-helper

Un community manager Reddit qui tourne dans Claude Code. Il t'aide à faire vivre un compte Reddit personnel et honnête, et à trouver les premiers utilisateurs de tes projets, dans plusieurs niches à la fois.

C'est toujours toi qui postes. L'agent prépare les commentaires et les posts, te conseille, te prévient quand une idée est risquée, et garde l'historique pour toi : tu n'as rien à retenir.

## Installation

1. Installe [Claude Code](https://claude.com/claude-code).
2. Clone ce repo, puis installe le lecteur Reddit :
   ```bash
   ./scripts/install-reddit-reader.sh
   ```
   Il installe [reddit-reader](https://github.com/aebrer/reddit-reader) (licence MIT) dans `~/tools/reddit-reader`, à la version vérifiée. Il faut Python 3.10 ou plus.
3. Ouvre Claude Code dans ce dossier et écris : `init-reddit`.

## Au quotidien

Ouvre Claude Code dans ce dossier et écris **« reprenons »**. L'agent fait le point avec toi (karma, messages, nouvelles de tes projets), vérifie que ton compte va bien, puis te propose les réponses et les commentaires du jour, un par un.

## Tes données

Tout ce qui te concerne (compte, ton, projets, historique) est rangé dans le dossier `private/` du repo, **exclu de Git** par le `.gitignore`. Git l'ignore, donc rien de personnel n'est jamais commité ni partagé (sauf en forçant avec `git add -f`, à ne jamais faire sur ce dossier).

Ce qui est partagé entre nous : les skills, l'agent conseiller et la base des sous-forums (`knowledge/subreddits/`). Quand l'agent apprend les règles d'un sous-forum, il les ajoute à cette base : propose-les en commit pour que les autres en profitent.

## Les règles du jeu

- Tu postes toi-même. L'agent ne publie jamais rien.
- Rien d'inventé : l'agent n'écrit que ce que tu as vraiment fait ou pensé.
- **Jamais de votes entre nous** : s'upvoter entre amis, c'est de la manipulation de votes, et Reddit bannit les comptes pour ça.
- Pas de lien ni de nom de projet dans les commentaires, sauf si quelqu'un le demande ou si le sous-forum le permet.
