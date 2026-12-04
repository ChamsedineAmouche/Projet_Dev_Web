<script setup>
// CAMARADE B : login, déconnexion et aiguillage entre les écrans admin.
import { ref } from 'vue';
import authStorageService from '@/services/AuthStorageService';
import QuestionsList from '@/components/QuestionsList.vue';
import QuestionAdminDisplay from '@/components/QuestionAdminDisplay.vue';
import QuestionEdition from '@/components/QuestionEdition.vue';
// Il te faudra : import quizApiService from '@/services/QuizApiService';

const token = ref(authStorageService.getToken());
const password = ref('');
const errorMessage = ref('');

const adminMode = ref('list'); // 'list' | 'detail' | 'edit'
const selectedQuestion = ref(null); // null en mode 'edit' = création

async function connect() {
  // TODO : login(password.value)
  //  200 -> authStorageService.saveToken(response.data.token) ; token.value = ...
  //  401 -> errorMessage.value = 'Mauvais mot de passe'
  //  autre -> 'Serveur injoignable'
}

function disconnect() {
  // TODO : authStorageService.clear(), vider token, revenir au mode 'list'
}

function showList() {
  selectedQuestion.value = null;
  adminMode.value = 'list';
}
function showDetail(question) {
  selectedQuestion.value = question;
  adminMode.value = 'detail';
}
function showEdition(question = null) {
  selectedQuestion.value = question;
  adminMode.value = 'edit';
}
// Si un appel renvoie 401 dans un sous-composant : le token a expiré (1 h),
// émettre un évènement et appeler disconnect().
</script>

<template>
  <div class="qs-page">
    <form v-if="!token" class="qs-card text-center" @submit.prevent="connect">
      <h1 class="qs-title">Administration</h1>
      <input
        v-model="password"
        type="password"
        class="form-control mb-3"
        placeholder="Mot de passe"
        aria-label="Mot de passe"
      />
      <p v-if="errorMessage" class="qs-error">{{ errorMessage }}</p>
      <button type="submit" class="qs-btn qs-btn-primary">Connexion</button>
    </form>

    <template v-else>
      <div class="text-end mb-3">
        <button type="button" class="qs-btn qs-btn-secondary" @click="disconnect">
          Déconnexion
        </button>
      </div>

      <QuestionsList
        v-if="adminMode === 'list'"
        @question-selected="showDetail"
        @create-clicked="showEdition()"
      />
      <QuestionAdminDisplay
        v-else-if="adminMode === 'detail'"
        :question="selectedQuestion"
        @edit-clicked="showEdition"
        @question-deleted="showList"
        @back-clicked="showList"
      />
      <QuestionEdition
        v-else
        :question="selectedQuestion"
        @saved="showList"
        @cancelled="showList"
      />
    </template>
  </div>
</template>
