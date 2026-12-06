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
  }
  // TODO : sinon c'était la dernière question -> endQuiz()
}

// async function endQuiz() {
//   TODO : submitParticipation(getPlayerName(), selectedAnswers)
//          saveParticipationScore(response.data) puis router.push('/score')
// }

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
