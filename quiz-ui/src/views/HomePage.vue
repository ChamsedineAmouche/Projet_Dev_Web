<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from '@/services/QuizApiService';
import ScoreList from '@/components/ScoreList.vue';

const registeredScores = ref([]);
const totalQuestions = ref(0);
const isLoading = ref(true);
const hasError = ref(false);

onMounted(async () => {
  const response = await quizApiService.getQuizInfo();
  if (response.status === 200) {
    registeredScores.value = response.data.scores;
    totalQuestions.value = response.data.size;
  } else {
    hasError.value = true;
  }
  isLoading.value = false;
});
</script>

<template>
  <div class="qs-page">
    <section class="qs-card text-center">
      <h1 class="qs-title">Es-tu un vrai fan de sport ?</h1>

      <p v-if="isLoading" class="qs-muted">Chargement…</p>
      <p v-else-if="hasError" class="qs-error">
        Impossible de joindre le serveur. Réessaie dans quelques instants.
      </p>
      <p v-else-if="totalQuestions === 0" class="qs-muted">
        Le quiz est en cours de préparation, reviens bientôt.
      </p>
      <template v-else>
        <p>
          {{ totalQuestions }} question{{ totalQuestions > 1 ? 's' : '' }} sur le foot, la
          F1 et bien d'autres sports.
        </p>
        <router-link to="/new-quiz" class="qs-btn qs-btn-primary">
          Démarrer le quiz !
        </router-link>
      </template>
    </section>

    <section v-if="!isLoading && !hasError" class="qs-card">
      <h2 class="qs-title h4">🏆 Meilleurs scores</h2>
      <ScoreList :scores="registeredScores" />
    </section>
  </div>
</template>
