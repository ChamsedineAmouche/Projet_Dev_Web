<script setup>
// CAMARADE B : liste de toutes les questions.
import { ref } from 'vue';

const emit = defineEmits(['question-selected', 'create-clicked']);
const questions = ref([]);

// TODO onMounted : l'API n'a pas de route "toutes les questions".
//  getQuizInfo() donne size, puis getQuestion(position) pour position = 1..size
//  et on range chaque response.data dans questions.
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

    <p v-if="questions.length === 0" class="qs-muted">Aucune question à afficher.</p>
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
