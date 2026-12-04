<script setup>
// CAMARADE A : composant "smart", il charge les questions et enregistre le score.
import { ref } from 'vue';
import QuestionDisplay from '@/components/QuestionDisplay.vue';

// Imports dont tu auras besoin :
//   import { onMounted } from 'vue';
//   import { useRouter } from 'vue-router';
//   import quizApiService from '@/services/QuizApiService';
//   import participationStorageService from '@/services/ParticipationStorageService';

const currentQuestion = ref(null);
const currentQuestionPosition = ref(1);
const totalNumberOfQuestions = ref(0);
const selectedAnswers = []; // ex. [2, 1, 4, ...] (une position par question)

async function loadQuestionByPosition(position) {
  // TODO : getQuestion(position) puis ranger response.data dans currentQuestion
  console.log('TODO charger la question', position);
}

async function answerClickedHandler(answerPosition) {
  // TODO : ajouter answerPosition à selectedAnswers,
  //        puis question suivante, ou endQuiz() si c'était la dernière
  selectedAnswers.push(answerPosition);
}

// async function endQuiz() {
//   TODO : submitParticipation(getPlayerName(), selectedAnswers)
//          saveParticipationScore(response.data) puis router.push('/score')
// }

// TODO onMounted : si pas de pseudo -> router.replace('/new-quiz')
//                  sinon getQuizInfo() (size) puis loadQuestionByPosition(1)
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
    <div v-else class="qs-card text-center">
      <p>Page des questions : à développer (voir TODO.md).</p>
      <button
        type="button"
        class="qs-btn qs-btn-secondary"
        @click="loadQuestionByPosition(1)"
      >
        Test (log console)
      </button>
    </div>
  </div>
</template>
