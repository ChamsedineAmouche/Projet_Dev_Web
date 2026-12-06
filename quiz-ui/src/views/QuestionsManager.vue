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

async function loadQuestionByPosition(position) {
  const response = await quizApiService.getQuestion(position);
  if (response.status === 200) {
    currentQuestion.value = response.data;
    currentQuestionPosition.value = position;
  }
}

async function answerClickedHandler(answerPosition) {
  selectedAnswers.push(answerPosition);

  if (currentQuestionPosition.value < totalNumberOfQuestions.value) {
    await loadQuestionByPosition(currentQuestionPosition.value + 1);
  } else {
    await endQuiz();
  }
}

// Dernière question répondue : on envoie toutes les réponses à l'API
async function endQuiz() {
  const playerName = participationStorageService.getPlayerName();
  const response = await quizApiService.submitParticipation(playerName, selectedAnswers);
  if (response.status === 200) {
    participationStorageService.saveParticipationScore(response.data);
    router.push('/score');
  }
}

onMounted(async () => {
  // Sans pseudo, le joueur n'est pas passé par /new-quiz
  if (!participationStorageService.getPlayerName()) {
    router.replace('/new-quiz');
    return;
  }

  const response = await quizApiService.getQuizInfo();
  if (response.status === 200) {
    totalNumberOfQuestions.value = response.data.size;
    await loadQuestionByPosition(1);
  }
});

// TODO : gérer les erreurs (status différent de 200) avec un message qs-error
</script>

<template>
  <div class="qs-page">
    <template v-if="currentQuestion">
      <p class="fw-bold">
        Question {{ currentQuestionPosition }} / {{ totalNumberOfQuestions }}
      </p>
      <QuestionDisplay
        :question="currentQuestion"
        @answer-clicked="answerClickedHandler"
      />
    </template>
    <p v-else class="qs-card text-center qs-muted">Chargement…</p>
  </div>
</template>
