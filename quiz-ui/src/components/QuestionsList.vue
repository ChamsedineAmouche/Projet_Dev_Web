<script setup>
// camarade B : liste de toutes les questions
import { ref, onMounted } from 'vue';
import quizApiService from '@/services/QuizApiService';

const emit = defineEmits(['question-selected', 'create-clicked']);
const questions = ref([]);
const errorMessage = ref('');

onMounted(async () => {
  // recupere la taille du quiz puis chaque question par position
  const info = await quizApiService.getQuizInfo();
  if (info.status !== 200) {
    errorMessage.value = 'Serveur injoignable';
    return;
  }

  const loaded = [];
  for (let position = 1; position <= info.data.size; position++) {
    const response = await quizApiService.getQuestion(position);
    if (response.status === 200) {
      loaded.push(response.data);
    }
  }
  // on trie par position au cas ou
  questions.value = loaded.sort((a, b) => a.position - b.position);
});
</script>

<template>
  <div class="qs-card">
    <h2 class="qs-title h4">Questions du quiz</h2>
    <button
      type="button"
      class="qs-btn qs-btn-primary mb-3"
      @click="emit('create-clicked')"
    >
      Créer une question
    </button>

    <p v-if="errorMessage" class="qs-error">{{ errorMessage }}</p>
    <p v-else-if="questions.length === 0" class="qs-muted">Aucune question à afficher.</p>
    <button
      v-for="question in questions"
      :key="question.id"
      type="button"
      class="qs-answer"
      @click="emit('question-selected', question)"
    >
      {{ question.position }}. {{ question.title }}
    </button>
  </div>
</template>
