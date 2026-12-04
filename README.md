# Quiz App

Application de quiz en ligne : un front-office public pour répondre au quiz et un back-office d'administration pour gérer les questions.

**État actuel :** l'API Flask (`quiz-api`) est terminée. Côté front (`quiz-ui`), les fondations sont en place (accueil, saisie du pseudo, services) ; restent le parcours des questions, la page de score et l'administration : voir [`quiz-ui/TODO.md`](quiz-ui/TODO.md).

**Stack :** Python 3.13, Flask 3.1, Flask-CORS, SQLite, PyJWT 2.5.0, Docker + gunicorn · Vue 3, Vite, Vue Router, Axios, Bootstrap 5 (CDN), Nginx.

---

## 1. Prérequis

- Git
- Python 3.13
- Node.js 24 LTS (minimum 22.18) et npm
- Postman
- Docker Desktop (seulement pour le lancement conteneurisé)

## 2. Démarrage rapide (local)

Il faut deux terminaux : un pour l'API, un pour le front.

### API (terminal 1)

```bash
git clone https://github.com/ChamsedineAmouche/Projet_Dev_Web.git quiz-app
cd quiz-app/quiz-api

python3 -m venv venv
source venv/bin/activate          # Windows : venv\Scripts\activate
pip install -r requirements.txt

python db_setup.py                # crée quiz.db avec les tables vides
flask --app app run --debug --port 5001
```

L'API écoute sur http://127.0.0.1:5001. Vérification, dans un autre terminal :

```bash
curl http://127.0.0.1:5001/quiz-info
# {"scores":[],"size":0}
```

> **Port 5001** : sur macOS, le port 5000 est occupé par AirPlay.
>
> **VS Code** : ouvrir `quiz-api/quiz-api.code-workspace`, puis lancer la configuration « Python: Flask » (même port).

⚠️ `python db_setup.py` **efface toutes les données** d'une base existante.

### Front (terminal 2)

Depuis la racine `quiz-app` :

```bash
cd quiz-ui
npm install
npm run dev
```

L'application s'ouvre sur http://localhost:3000. L'adresse de l'API vient uniquement de la variable `VITE_API_URL` (`quiz-ui/.env.development`) : ne jamais l'écrire en dur. Avant de pousser, `npm run build` doit passer.

| Page | Route | État |
|------|-------|------|
| Accueil et meilleurs scores | `/` | fait |
| Saisie du pseudo | `/new-quiz` | fait |
| Questions | `/questions` | à faire |
| Score | `/score` | à faire |
| Administration | `/admin` | à faire |

## 3. Mot de passe administrateur

Le mot de passe n'est pas dans le dépôt : seul son hash l'est (`ADMIN_PASSWORD_HASH` dans `app.py`). Deux possibilités :

- demander le mot de passe à l'auteur (hors dépôt) ;
- en choisir un pour son poste, générer son hash (venv activé) et remplacer la valeur de `ADMIN_PASSWORD_HASH`, sans commiter ce changement :

```bash
python -c "from getpass import getpass; from werkzeug.security import generate_password_hash; print(generate_password_hash(getpass('Mot de passe : ')))"
```

## 4. Charger les questions et tester (Postman)

### Environnement

Créer un environnement **Local** avec ces variables, puis le sélectionner :

| Variable       | Valeur                    |
|----------------|---------------------------|
| `baseUrl`      | `http://127.0.0.1:5001`   |
| `pwd`          | le mot de passe admin     |
| `access_token` | vide (rempli au login)    |

### Collections (dossier `quiz-api/postman/`)

Les importer avec **Import**, puis les exécuter avec **Run collection**.

| Collection        | Rôle | Effet sur les données |
|-------------------|------|-----------------------|
| `Data generation` | Reconstruit la base et insère les 10 questions du quiz (thème sport) | Efface tout, puis remplit |
| `Quiz TDD`        | Tests de l'API | Efface tout, base vide à la fin |

Après avoir lancé `Quiz TDD`, relancer `Data generation` pour retrouver les questions.

## 5. Lancement avec Docker

### API

Arrêter d'abord le Flask local (même port 5001). Depuis `quiz-api/` :

```bash
docker build -t quiz-local-api .
docker container run -it --rm -p 5001:5000 --name quiz-local-api quiz-local-api
```

La base du conteneur est **vide, sans tables** : lancer ensuite la collection `Data generation` (ou appeler `POST /rebuild-db`).

- Arrêt : `Ctrl+C`, ou `docker stop quiz-local-api` depuis un autre terminal.
- Avec `--rm`, les données sont perdues à l'arrêt du conteneur.
- Après une modification du code, refaire le `docker build`.

### Front

Dans un second terminal, depuis `quiz-ui/` (l'API tourne dans le premier) :

```bash
docker image build -t quiz-local-ui .
docker container run -it --rm -p 3000:80 --name quiz-local-ui quiz-local-ui
```

Ouvrir http://localhost:3000. Rafraîchir une sous-page (`/admin`, `/new-quiz`) donne une 404 : c'est le comportement du Nginx par défaut, et le TP demande de ne pas ajouter de configuration.

### Images de production

`quiz-ui/Dockerfile.prod` appelle l'API sur le chemin relatif `/api` (redirection assurée par le serveur de l'école). Ces images ne sont pas encore publiées. Sur un Mac Apple Silicon, les construire pour `linux/amd64` :

```bash
# depuis quiz-api/
docker build --platform linux/amd64 -t <compte-dockerhub>/quiz-prod-api .
# depuis quiz-ui/
docker build --platform linux/amd64 -f Dockerfile.prod -t <compte-dockerhub>/quiz-prod-ui .
```

Avant de les publier, voir la section « Limites connues ».

## 6. API

Les routes **admin** exigent l'en-tête `Authorization: Bearer <token>`. Le token est obtenu via `/login` et expire au bout d'une heure.

| Méthode | Route                     | Accès  | Description | Succès | Erreurs |
|---------|---------------------------|--------|-------------|--------|---------|
| POST    | `/login`                  | public | Retourne un token | 200 | 401 |
| GET     | `/quiz-info`              | public | Nombre de questions et classement | 200 | |
| GET     | `/questions/<id>`         | public | Question par identifiant | 200 | 404 |
| GET     | `/questions?position=<n>` | public | Question par position | 200 | 400, 404 |
| POST    | `/questions`              | admin  | Crée une question | 200 `{"id"}` | 400, 401 |
| PUT     | `/questions/<id>`         | admin  | Remplace ou déplace une question | 204 | 400, 401, 404 |
| DELETE  | `/questions/<id>`         | admin  | Supprime une question | 204 | 401, 404 |
| DELETE  | `/questions/all`          | admin  | Supprime toutes les questions | 204 | 401 |
| POST    | `/participations`         | public | Envoie les réponses, retourne le score | 200 | 400 |
| DELETE  | `/participations/all`     | admin  | Efface les scores | 204 | 401 |
| POST    | `/rebuild-db`             | admin  | Recrée les tables (efface tout) | 200 `Ok` | 401 |

### Exemples

Connexion :

```bash
curl -X POST http://127.0.0.1:5001/login \
  -H "Content-Type: application/json" \
  -d '{"password": "MOT_DE_PASSE"}'
```

Corps de `POST /questions` et `PUT /questions/<id>` :

```json
{
  "position": 1,
  "title": "Mondial 1998",
  "text": "Qui a remporté la Coupe du monde de football 1998 ?",
  "image": "data:image/png;base64,...",
  "possibleAnswers": [
    { "text": "Brésil", "isCorrect": false },
    { "text": "France", "isCorrect": true }
  ]
}
```

Corps de `POST /participations` (un numéro de réponse par question, dans l'ordre du quiz, à partir de 1) :

```json
{ "playerName": "Alex", "answers": [2, 1, 1, 3, 2, 3, 1, 4, 2, 3] }
```

Réponse :

```json
{
  "playerName": "Alex",
  "score": 10,
  "answersSummaries": [ { "correctAnswerPosition": 2, "wasCorrect": true } ]
}
```

(`answersSummaries` contient une entrée par question.)

### Règles métier

- Les positions vont de 1 à N, sans trou. Insérer, déplacer ou supprimer une question décale les autres.
- En création, la position maximale est N + 1 ; en modification, N.
- Une question a exactement une bonne réponse, et pas deux réponses identiques.
- Une participation doit contenir exactement N réponses.
- Le classement est trié par score décroissant, puis par ordre d'arrivée. Dates au format `jj/mm/aaaa hh:mm:ss`.
- Les tests utilisent `playerName` (et non `player_name`) : l'API suit les tests.

## 7. Base de données

SQLite, fichier `quiz-api/quiz.db`, **non versionné**. Le schéma est défini dans `db_setup.py`.

| Table           | Colonnes |
|-----------------|----------|
| `Question`      | `id`, `position`, `title`, `text`, `image` |
| `Answer`        | `id`, `question_id` → `Question.id`, `position`, `text`, `is_correct` |
| `Participation` | `id`, `player_name`, `score`, `date` |

Diagramme : [`docs/Schema_base_de_donnees.png`](docs/Schema_base_de_donnees.png)

La clé étrangère n'est pas imposée par SQLite par défaut : le code supprime lui-même les réponses avec leur question.

## 8. Structure du code

```
quiz-app/
├── README.md
├── docs/
│   └── Schema_base_de_donnees.png
├── quiz-ui/
│   ├── src/
│   │   ├── views/           # pages (une par route)
│   │   ├── components/      # composants réutilisables
│   │   ├── services/        # appels API et localStorage
│   │   ├── router/          # routes
│   │   └── assets/main.css  # thème commun (classes qs-*)
│   ├── .env.development     # adresse de l'API en développement
│   ├── Dockerfile           # image locale
│   ├── Dockerfile.prod      # image de production
│   └── TODO.md              # tâches restantes
└── quiz-api/
    ├── app.py               # routes Flask et contrôle d'accès
    ├── jwt_utils.py         # création et vérification des tokens (fourni par l'école)
    ├── question.py          # classes Question / Answer, validation, JSON
    ├── question_db.py       # accès SQLite pour les questions, transactions
    ├── participation_db.py  # participations, score, classement
    ├── db_setup.py          # (re)création des tables
    ├── postman/             # collections Postman
    ├── requirements.txt
    ├── Dockerfile
    └── .dockerignore
```

## 9. Dépannage

| Symptôme | Cause probable | Solution |
|----------|----------------|----------|
| Port 5001 déjà utilisé, timeout ou connexion coupée | Flask et Docker lancés en même temps | N'en garder qu'un, puis relancer Postman si besoin |
| `container name already in use` | Conteneur déjà lancé | `docker stop quiz-local-api` |
| 404 sur une route qui existe dans le code | Serveur non redémarré | Relancer Flask, ou reconstruire l'image |
| 500 `no such table` | Base non initialisée | `python db_setup.py` ou `POST /rebuild-db` |
| 500 `database is locked` | Modifications non enregistrées dans DB Browser | Faire « Write Changes » ou fermer la base |
| 401 sur une route admin | Token absent ou expiré | Refaire `/login` |
| « Impossible de joindre le serveur » sur le front | API arrêtée ou sur un autre port | Lancer l'API sur le port 5001 |
| `Port 3000 is already in use` | Front ou conteneur déjà lancé | Arrêter l'autre |
| `Could not read package.json` | Commande npm lancée hors de `quiz-ui` | `cd quiz-ui` |

## 10. Limites connues (avant toute mise en production)

- Le secret JWT est écrit dans `jwt_utils.py` et le hash du mot de passe dans `app.py`. Les images Docker Hub demandées au rendu sont publiques : utiliser un secret long et dédié, et aucun mot de passe personnel.
- CORS accepte toutes les origines.
- `isCorrect` est visible sur les routes publiques de lecture (le contrat d'API l'impose).
- Le pseudo des joueurs apparaît dans le classement public : la page de saisie du pseudo le leur indique.
