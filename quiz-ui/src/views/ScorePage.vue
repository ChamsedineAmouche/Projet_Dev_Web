<script setup>
// CAMARADE A : score du joueur, classement, meilleurs scores actualisés.
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import ScoreList from '@/components/ScoreList.vue';
import quizApiService from '@/services/QuizApiService';
import participationStorageService from '@/services/ParticipationStorageService';

const router = useRouter();

const playerName = ref('');
const score = ref(0);
const totalQuestions = ref(0);
const rank = ref(0); // 1 = premier
const scores = ref([]);

const isLoading = ref(true);
const hasError = ref(false);

// Classement actualisé (il contient déjà la participation du joueur)
async function loadScores() {
  isLoading.value = true;
  hasError.value = false;

  const response = await quizApiService.getQuizInfo();
  if (response.status !== 200) {
    hasError.value = true;
  } else {
    scores.value = response.data.scores;
    // À score égal, l'API classe les plus anciens d'abord :
    // la participation du joueur est donc la dernière qui correspond
    const index = scores.value.findLastIndex(
      (entry) => entry.playerName === playerName.value && entry.score === score.value,
    );
    rank.value = index + 1;
  }
  isLoading.value = false;
}

onMounted(() => {
  // Sans résultat enregistré, le joueur n'a pas fini de quiz
  const result = participationStorageService.getParticipationScore();
  if (!result) {
    router.replace('/');
    return;
  }

  playerName.value = result.playerName;
  score.value = result.score;
  totalQuestions.value = result.answersSummaries.length;
  loadScores();
});
</script>

<template>
  <div class="qs-page">
    <section class="qs-card text-center">
      <h1 class="qs-title">Coup de sifflet final !</h1>
      <p class="display-5 fw-bold">{{ score }} / {{ totalQuestions }}</p>

      <p v-if="isLoading" class="qs-muted">Chargement du classement…</p>
      <template v-else-if="hasError">
        <p class="qs-error">Impossible de charger le classement. Réessaie dans quelques instants.</p>
        <button type="button" class="qs-btn qs-btn-secondary mb-3" @click="loadScores">
          Réessayer
        </button>
      </template>
      <p v-else>
        {{ playerName }}, tu es classé <strong>n°{{ rank }}</strong> sur
        {{ scores.length }} {{ scores.length > 1 ? 'participations' : 'participation' }}.
      </p>

      <div>
        <router-link to="/" class="qs-btn qs-btn-primary">Retour à l'accueil</router-link>
      </div>
    </section>

    <section v-if="!isLoading && !hasError" class="qs-card">
      <h2 class="qs-title h4">🏆 Meilleurs scores</h2>
      <ScoreList :scores="scores" :highlight-index="rank - 1" />
    </section>
  </div>
</template>
