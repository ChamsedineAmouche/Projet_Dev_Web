<script setup>
// CAMARADE A : composant "smart", il charge les questions et enregistre le score.
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import QuestionDisplay from '@/components/QuestionDisplay.vue';
import quizApiService from '@/services/QuizApiService';
import participationStorageService from '@/services/ParticipationStorageService';

const router = useRouter();

const currentQuestion = ref(null);
const currentQuestionPosition = ref(1);
const totalNumberOfQuestions = ref(0);
const selectedAnswers = []; // ex. [2, 1, 4, ...] (une position par question)

const isLoading = ref(true); // premier chargement du quiz
const isBusy = ref(false); // un appel à l'API est en cours après un clic
const errorMessage = ref('');

function apiErrorMessage(status) {
  if (status === 0) {
    return 'Impossible de joindre le serveur. Réessaie dans quelques instants.';
  }
  return `Le serveur a renvoyé une erreur (code ${status}). Réessaie dans quelques instants.`;
}

async function loadQuestionByPosition(position) {
  const response = await quizApiService.getQuestion(position);
  if (response.status !== 200) {
    errorMessage.value = apiErrorMessage(response.status);
    return false;
  }
  currentQuestion.value = response.data;
  currentQuestionPosition.value = position;
  return true;
}

async function answerClickedHandler(answerPosition) {
  if (isBusy.value) return; // double clic : on ignore le deuxième
  isBusy.value = true;
  errorMessage.value = '';

  // Rangée à sa place (et pas ajoutée à la fin) : si on réessaie
  // après une erreur, la réponse n'est pas comptée deux fois
  selectedAnswers[currentQuestionPosition.value - 1] = answerPosition;

  if (currentQuestionPosition.value < totalNumberOfQuestions.value) {
    await loadQuestionByPosition(currentQuestionPosition.value + 1);
  } else {
    await endQuiz();
  }
  isBusy.value = false;
}

// Dernière question répondue : on envoie toutes les réponses à l'API
async function endQuiz() {
  const playerName = participationStorageService.getPlayerName();
  const response = await quizApiService.submitParticipation(playerName, selectedAnswers);
  if (response.status !== 200) {
    errorMessage.value =
      "Ta participation n'a pas pu être enregistrée. Réessaie en cliquant sur une réponse.";
    return;
  }
  participationStorageService.saveParticipationScore(response.data);
  router.push('/score');
}

async function startQuiz() {
  isLoading.value = true;
  errorMessage.value = '';

  const response = await quizApiService.getQuizInfo();
  if (response.status !== 200) {
    errorMessage.value = apiErrorMessage(response.status);
  } else if (response.data.size === 0) {
    errorMessage.value = 'Le quiz est en cours de préparation, reviens bientôt.';
  } else {
    totalNumberOfQuestions.value = response.data.size;
    await loadQuestionByPosition(1);
  }
  isLoading.value = false;
}

onMounted(() => {
  // Sans pseudo, le joueur n'est pas passé par /new-quiz
  if (!participationStorageService.getPlayerName()) {
    router.replace('/new-quiz');
    return;
  }
  startQuiz();
});
</script>

<template>
  <div class="qs-page">
    <p v-if="isLoading" class="qs-card text-center qs-muted">Chargement…</p>

    <!-- Le quiz n'a pas pu démarrer -->
    <section v-else-if="!currentQuestion" class="qs-card text-center">
      <p class="qs-error">{{ errorMessage }}</p>
      <button type="button" class="qs-btn qs-btn-primary" @click="startQuiz">Réessayer</button>
    </section>

    <template v-else>
      <p class="fw-bold">
        Question {{ currentQuestionPosition }} / {{ totalNumberOfQuestions }}
      </p>
      <p v-if="errorMessage" class="qs-error">{{ errorMessage }}</p>
      <QuestionDisplay
        :question="currentQuestion"
        :disabled="isBusy"
        @answer-clicked="answerClickedHandler"
      />
    </template>
  </div>
</template>
