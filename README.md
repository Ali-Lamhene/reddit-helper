# reddit-helper

Un community manager Reddit qui tourne dans Claude Code. Il t'aide à faire vivre un compte Reddit personnel et honnête, et à trouver les premiers utilisateurs de tes projets, dans plusieurs niches à la fois.

C'est toujours toi qui postes. L'agent prépare les commentaires et les posts, te conseille, te prévient quand une idée est risquée, et garde l'historique pour toi : tu n'as rien à retenir.

Ce n'est pas un projet de code : rien à compiler ni à déployer. Tout se passe en parlant à Claude Code dans ce dossier.

## Installation

1. Installe [Claude Code](https://claude.com/claude-code).
2. Clone ce repo.
3. Ouvre Claude Code dans ce dossier et tape : `/init-reddit` (avec la barre oblique au début).

C'est tout. La première étape de `/init-reddit` vérifie le lecteur Reddit, [reddit-reader](https://github.com/aebrer/reddit-reader) (licence MIT). S'il est déjà là, l'agent te le dit et passe à la suite. Sinon, il t'explique ce qu'il va installer et **te demande la permission** : l'outil dans `~/tools/reddit-reader`, à la version vérifiée pour ce repo, adapté à ton système (Linux, macOS ou Windows). S'il manque quelque chose (Git, Python 3.10 ou plus), il te propose la commande d'installation pour ton système, toujours avec ta permission.

Tu peux aussi l'installer toi-même : `./scripts/install-reddit-reader.sh` (sous Windows, dans Git Bash).

## Lancer un skill

Un skill est une tâche toute prête (la configuration, la session du jour, la veille…). Pour en lancer un, tape **une barre oblique `/` suivie de son nom**, puis Entrée : par exemple `/reprenons`. Dès que tu tapes `/`, Claude Code affiche la liste des skills disponibles ; tu peux continuer à taper pour filtrer, ou choisir avec les flèches.

Tu peux aussi le demander avec tes mots (« reprenons », « je veux poster », « nouveau projet ») : l'agent reconnaît la plupart des demandes. La barre oblique reste le moyen le plus sûr.

## Le parcours

### 1. La configuration (une fois)

`/init-reddit` te pose une question à la fois :

- **le lecteur Reddit** : vérifié, ou installé avec ta permission ;
- **ton compte** : existant ou nouveau, karma, et la liste des communautés que tu suis déjà (pour ne jamais te les proposer comme nouvelles) ;
- **tes projets** : pour chacun, ce qu'il fait et pour qui, son stade, ce qu'on peut en dire honnêtement, et surtout **les données réelles** que tu as ou peux mesurer (sur Reddit, répondre à une vraie question avec de vrais chiffres marche bien mieux qu'une présentation) ;
- **tes centres d'intérêt** hors projets : ils font ton karma et montrent qu'il y a une vraie personne derrière le compte ;
- **tes limites** : ce qui ne doit jamais être dit (où tu vis, ton nom, ton employeur…) ;
- **ton rythme** : commentaires par jour, jours, budget de promotion.

Ensuite viennent, dans cet ordre :

- **l'exploration de chaque niche** (`/niche`) : qui sont tes futurs utilisateurs (avec l'aide de `marketing-advisor`), où ils posent leurs questions, avec quels mots, qui écouter, quels concurrents, quelles précautions, et **comment on écrit dans ces communautés** (les commentaires les plus votés, la façon d'écrire des concurrents) ;
- **la fiche de voix** (`/voice`) : une voix de base qui ne change jamais, et des **registres** selon le sujet (humour, loisirs, tech, données de la niche, questions générales). L'agent lit tes anciens commentaires, ou explore un ton avec toi si le compte est neuf, et te propose les tons observés dans ta niche comme inspiration, jamais comme copie.

### 2. Tous les jours

Tape **`/reprenons`** (ou écris simplement « reprenons », « on reprend », « let's resume »). L'agent mène la session :

1. il fait le point (dernière session, ce qui était prévu) ;
2. il te demande les nouvelles : karma, messages, posts supprimés, communautés rejointes, nouvelles de tes projets ;
3. il vérifie que ton compte n'est pas filtré ;
4. il trie les réponses que tu as reçues et prépare les tiennes ;
5. il surveille ta niche et te propose des fils récents où tes données répondent à une vraie question ;
6. il te propose des commentaires « karma » dans tes centres d'intérêt, jusqu'à ton objectif du jour ;
7. il te rappelle ce qui est prévu, puis met à jour ton journal et ton état.

### 3. La veille pendant la journée (facultatif)

```
/loop 30m /veille
```

`/loop` est une commande de Claude Code qui relance une tâche à intervalle régulier : ici le skill `/veille` toutes les 30 minutes.

Toutes les 30 minutes (ou au rythme que tu choisis), l'agent lit quelques communautés : les rapides en tri « rising », les lentes à tour de rôle, et ta niche à chaque passage. Il garde seulement les fils récents, peu commentés, où tu as quelque chose de vrai à dire, les note dans `private/watch.md` et te prévient. Il ne rédige rien sans toi. La veille tourne tant que la session Claude Code reste ouverte ; arrête-la quand tu veux.

## Les skills

À taper avec la barre oblique devant.

| Skill | Quand | Ce qu'il fait |
| --- | --- | --- |
| `/init-reddit` | Première fois | Configure ton compte, tes projets, tes intérêts, tes limites et ton rythme |
| `/new-project` | « nouveau projet » | Ajoute un projet (faits, données réelles, limites, nom de niche), puis lance `niche` |
| `/voice` | Après la niche, quand un brouillon ne sonne pas comme toi, ou pour changer de ton sur un post | Construit ta voix de base et tes registres par sujet ; note le ton d'une communauté avant ton premier commentaire ; apprend de chaque brouillon modifié ou refusé |
| `/niche` | Pour chaque projet, puis environ une fois par mois | Personas, phrases du problème, communautés, questions qui reviennent, comptes à suivre, concurrents, précautions |
| `/reprenons` | Tous les jours | La session quotidienne complète |
| `/veille` | Pendant la journée, avec `/loop` | Repère les fils frais à commenter |
| `/reddit-comments` | Quand tu colles ta boîte de réception ou un fil | Trie les réponses et prépare tes commentaires |
| `/reddit-post` | Quand tu veux poster | Vérifie que le sujet est permis, choisit la communauté et le moment, prépare titre, texte et image |
| `/account-health` | À chaque session (léger), chaque semaine (complet) | Vérifie que ton compte n'est pas filtré ou en shadowban |

## Les agents conseillers

- **`reddit-advisor`** connaît les codes de Reddit et les règles de chaque communauté. Pose-lui tes questions (« je peux poster ça dans r/X ? », « pourquoi mon commentaire a été supprimé ? »). L'agent principal le consulte de lui-même avant chaque post, chaque mention d'un projet et chaque premier commentaire dans une communauté nouvelle pour toi.
- **`marketing-advisor`** porte un regard neuf sur un projet : des personas du plus direct au plus indirect, où les trouver sur Reddit, et quels chiffres réels intéresseraient chacun. Il est appelé pendant l'exploration d'une niche, ou quand tu demandes « où trouver d'autres utilisateurs ? ». Il reçoit le projet, jamais tes données personnelles, et ses propositions sont vérifiées sur Reddit avant d'être gardées.

## La stratégie

- **La plupart de ton activité ne sert aucun projet** : participation sincère dans tes centres d'intérêt et les grandes communautés générales. C'est ce qui rend ton profil crédible.
- **Jamais de promotion directe.** Dans chaque communauté, tu apportes des chiffres ou des infos qui intéressent ce public pour eux-mêmes, assez rares pour qu'on te demande d'où ils viennent. Alors seulement, tu dis franchement que c'est ton outil.
- **Les chemins indirects comptent** : tes futurs utilisateurs se retrouvent aussi autour des outils qu'ils utilisent, de leur région, de leur loisir. L'agent vérifie le ton de chaque communauté avant d'y aller : certaines rejettent le sujet, même si leur public est le bon.
- **Pas de message privé à froid.** Un message privé seulement à quelqu'un qui l'a proposé sur ce sujet, ou qui demande d'où viennent tes chiffres.

## Lire Reddit

L'agent lit les fils, les communautés et les recherches publiques avec `reddit-reader`. Cet outil utilise une API Reddit non officielle, donc :

- pas de rafale : au moins 2 secondes entre deux appels, au plus 10 à la suite ;
- au premier signe de blocage, tout s'arrête pendant au moins une heure ;
- il ne voit rien de lié à ton compte (profil, boîte de réception, abonnements).

Pour ces pages-là, ou si l'outil échoue, l'agent te donne un lien **old.reddit** à ouvrir : Ctrl+A, Ctrl+C, puis colle le texte dans Claude Code.

## Tes données

Tout ce qui te concerne est rangé dans le dossier `private/` du repo, **exclu de Git** par le `.gitignore`. Rien de personnel n'est jamais commité ni partagé (sauf en forçant avec `git add -f`, à ne jamais faire sur ce dossier).

| Fichier | Contenu |
| --- | --- |
| `profile.md` | Compte, communautés suivies, projets, intérêts, limites, rythme |
| `voice.md` | Ta fiche de voix |
| `niches/<niche>.md` | Une fiche par niche de projet |
| `state.md` | Où tu en es (réécrit à la fin de chaque session) |
| `journal.md` | Chaque commentaire et post, avec son résultat (jamais réécrit) |
| `watch.md` | Les propositions de la veille |
| `subreddits/<sub>.md` | Une fiche par communauté : ses règles et ce qui s'y passe |
| `self-promotion-slots.md` | Les communautés qui permettent de parler d'un projet à un endroit dédié |

Ce qui est partagé entre nous : les skills (`.claude/skills/`), les agents (`.claude/agents/`), les modèles de fichiers (`templates/`), et les codes généraux de Reddit (`knowledge/reddit-codes.md`). Les fiches des communautés restent privées : chacun a ses propres niches, et ces fiches décrivent aussi ton activité.

## Les règles du jeu

Elles s'appliquent partout et personne ne peut les désactiver :

1. **Tu postes toi-même.** L'agent ne publie, ne vote, n'envoie de message et ne se connecte jamais sur Reddit.
2. **Rien d'inventé** : seulement ce que tu as vraiment fait, pensé ou mesuré. Sur un sujet personnel, l'agent te demande ton avis avant d'écrire.
3. **Pas de faux client** : jamais parler de ton projet comme si tu l'avais découvert.
4. **Affiliation déclarée** quand un projet est mentionné, et jamais cachée si on te la demande.
5. **Jamais de votes ni de commentaires entre nous** : s'upvoter entre amis, c'est de la manipulation de votes, et Reddit bannit les comptes pour ça.
6. **Pas de lien ni de nom de projet** dans les commentaires, sauf si quelqu'un le demande ou si la communauté le permet.
7. **Répondre à ceux qui ont demandé**, jamais de message à froid.
8. **Budget de promotion** : avant chaque mention d'un projet, l'agent compte les mentions des 7 derniers jours et te prévient si ton profil commence à ressembler à une campagne.
9. **Avertissement avant tout risque** (règle enfreinte, comportement spammy, sujet sensible) : l'agent dit pourquoi, et c'est toi qui décides.
