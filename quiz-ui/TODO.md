# Front Quiz Sport : ce qu'il reste à faire

Les fondations sont prêtes : thème, header, routes, appels API, stockage local,
accueil, saisie du pseudo, tableau des scores, Docker.
**Il ne reste qu'à remplir les `TODO` dans des fichiers qui existent déjà.**
Le HTML est déjà écrit ; vous codez surtout le JavaScript.

**Date limite du rendu : 22 décembre 2026, 23h59.** Visez une pull request quelques jours avant.

## 1. Lancer le projet

Back (voir le `README.md` à la racine) : il doit tourner sur http://127.0.0.1:5001.
Remplissez la base avec la collection Postman « Data generation ».

```bash
cd quiz-app/quiz-ui
npm install
npm run dev          # http://localhost:3000
```

## 2. Git : une branche chacun

```bash
git checkout main && git pull
git checkout -b front-quiz     # camarade A
git checkout -b front-admin    # camarade B
# ... commits ...
git push -u origin <votre-branche>   # puis pull request sur GitHub
```

Ne modifiez que vos fichiers. Besoin de toucher à un fichier commun
(`App.vue`, `router`, `services`, `main.css`) ? Prévenez d'abord.

## 3. Camarade A : le parcours du joueur

Fichiers : `views/QuestionsManager.vue`, `views/ScorePage.vue`,
`components/QuestionDisplay.vue` (déjà fonctionnel).

- [ ] Charger la question 1 à l'arrivée, avec le nombre total de questions
- [ ] Un clic sur une réponse passe à la question suivante
- [ ] Après la dernière : envoyer la participation, enregistrer le résultat, aller sur `/score`
- [ ] Sans pseudo, `/questions` renvoie vers `/new-quiz`
- [ ] Page de score : score, classement, meilleurs scores actualisés, bouton accueil
- [ ] Sans résultat enregistré, `/score` renvoie vers `/`
- [ ] Message clair si l'API ne répond pas ; pas de double envoi sur un double clic

Terminé quand : un joueur fait un quiz complet et se retrouve surligné dans le classement.

## 4. Camarade B : l'administration

Fichiers : `views/AdminPage.vue`, `components/QuestionsList.vue`,
`components/QuestionAdminDisplay.vue`, `components/QuestionEdition.vue`
(`ImageUpload.vue` est prêt).

- [ ] Connexion, message « Mauvais mot de passe », déconnexion
- [ ] Liste de toutes les questions, cliquables
- [ ] Détail d'une question, suppression avec confirmation
- [ ] Création et modification (position, titre, intitulé, image, 4 réponses)
- [ ] Annuler revient à la liste sans rien enregistrer
- [ ] Token expiré (réponse 401, après 1 h) : retour à la connexion
- [ ] Message affiché en cas d'erreur 400

Terminé quand : on peut créer, modifier, déplacer et supprimer une question depuis le navigateur.

Choix d'ergonomie à savoir justifier : on supprime depuis le **détail** (on voit ce qu'on supprime).

## 5. L'API en un coup d'œil

Tout passe par `services/QuizApiService.js`. Chaque méthode renvoie `{ status, data }`
et ne lève jamais d'exception ; `status = 0` si l'API est injoignable.

| Méthode | Succès | `data` |
|---|---|---|
| `getQuizInfo()` | 200 | `{ size, scores: [{ playerName, score, date }] }` (déjà trié) |
| `getQuestion(position)` | 200 | `{ id, position, title, text, image, possibleAnswers: [{ id, text, isCorrect }] }` |
| `getQuestionById(id)` | 200 | idem |
| `submitParticipation(playerName, answers)` | 200 | `{ playerName, score, answersSummaries }` |
| `login(password)` | 200 | `{ token }` (401 si mauvais) |
| `createQuestion(question, token)` | 200 | `{ id }` |
| `updateQuestion(id, question, token)` | 204 | vide |
| `deleteQuestion(id, token)` | 204 | vide |

`answers` = la position (1 à 4) de la réponse choisie, une par question, dans l'ordre.
Exemple : `[2, 1, 4]`.

Erreurs de l'API : 400 `{ error }`, 401, 404.

## 6. Règles communes

- Composition API (`<script setup>`), variables réactives avec `ref`
- Style : les classes `qs-*` de `assets/main.css`, plus Bootstrap
- Navigation : `<router-link>` ou `router.push`, jamais `<a href>` vers une page de l'app
- L'URL de l'API ne s'écrit jamais en dur
- Pas de nouvelle bibliothèque sans raison (critère d'éco-conception du sujet)
- Avant de pousser : `npm run build` doit passer

## 7. Quelle annexe du cours lire

| Pour | Annexe | Exemple dans notre code |
|---|---|---|
| A et B | données réactives (`ref`, ne pas oublier `.value` dans le script) | `views/HomePage.vue` |
| A et B | code asynchrone et promesses (`async` / `await`) | `views/HomePage.vue` |
| A et B | passage de props | `components/ScoreList.vue` |
| A et B | gestionnaire d'évènement et emit | `views/QuestionsManager.vue` + `components/QuestionDisplay.vue` |
| A | local storage | `services/ParticipationStorageService.js` |
| B | local storage (token) | `services/AuthStorageService.js` |
| Au besoin | propriétés computed | `components/ScoreList.vue` |
| Au besoin | modules, export, import | dossier `services/` |
