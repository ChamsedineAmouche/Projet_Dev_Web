<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import participationStorageService from '@/services/ParticipationStorageService';

const router = useRouter();
const username = ref('');

function launchNewQuiz() {
  const playerName = username.value.trim();
  if (!playerName) {
    return;
  }
  participationStorageService.clear();
  participationStorageService.savePlayerName(playerName);
  router.push('/questions');
}
</script>

<template>
  <div class="qs-page">
    <form class="qs-card text-center" @submit.prevent="launchNewQuiz">
      <h1 class="qs-title">Prêt pour le coup d'envoi ?</h1>
      <label for="username" class="form-label">Saisis ton pseudo</label>
      <input
        id="username"
        v-model="username"
        type="text"
        class="form-control form-control-lg text-center mb-3"
        maxlength="30"
        autocomplete="off"
        autofocus
      />
      <button type="submit" class="qs-btn qs-btn-primary" :disabled="!username.trim()">
        C'est parti !
      </button>
      <p class="qs-muted mt-3 mb-0">
        Ton pseudo et ton score seront visibles par tous dans le classement. N'indique pas
        ton vrai nom si tu ne le souhaites pas.
      </p>
    </form>
  </div>
</template>
