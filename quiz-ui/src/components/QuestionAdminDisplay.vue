<script setup>
// camarade B : détail d'une question, avec éditer et supprimer
import { ref } from 'vue';
import quizApiService from '@/services/QuizApiService';
import authStorageService from '@/services/AuthStorageService';

const props = defineProps({
  question: { type: Object, required: true },
});
const emit = defineEmits(['edit-clicked', 'question-deleted', 'back-clicked', 'unauthorized']);
const errorMessage = ref('');

async function removeQuestion() {
  // on demande confirmation avant de supprimer
  if (!window.confirm('Supprimer cette question ?')) {
    return;
  }

  errorMessage.value = '';
  const response = await quizApiService.deleteQuestion(
    props.question.id,
    authStorageService.getToken()
  );

  if (response.status === 204) {
    // la liste se recharge quand on revient dessus
    emit('question-deleted');
  } else if (response.status === 401) {
    emit('unauthorized');
  } else if (response.status === 0) {
    errorMessage.value = 'Serveur injoignable';
  } else {
    errorMessage.value = response.data?.error ?? 'Suppression impossible';
  }
}
</script>

<template>
  <div class="qs-card">
    <p class="qs-muted">Position {{ question.position }}</p>
    <h2 class="qs-title h4">{{ question.title }}</h2>
    <img v-if="question.image" :src="question.image" alt="" class="qs-image" />
    <p>{{ question.text }}</p>

    <ul class="list-group mb-3">
      <li
        v-for="answer in question.possibleAnswers"
        :key="answer.id"
        class="list-group-item"
        :class="{ 'list-group-item-success': answer.isCorrect }"
      >
        {{ answer.isCorrect ? '✅' : '▫️' }} {{ answer.text }}
      </li>
    </ul>

    <p v-if="errorMessage" class="qs-error">{{ errorMessage }}</p>

    <div class="d-flex flex-wrap gap-2">
      <button
        type="button"
        class="qs-btn qs-btn-primary"
        @click="emit('edit-clicked', question)"
      >
        Éditer
      </button>
      <button type="button" class="qs-btn qs-btn-danger" @click="removeQuestion">
        Supprimer
      </button>
      <button type="button" class="qs-btn qs-btn-secondary" @click="emit('back-clicked')">
        Retour
      </button>
    </div>
  </div>
</template>
