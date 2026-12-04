<script setup>
// CAMARADE B : détail d'une question, avec Éditer et Supprimer.
const props = defineProps({
  question: { type: Object, required: true },
});
const emit = defineEmits(['edit-clicked', 'question-deleted', 'back-clicked']);

async function removeQuestion() {
  // TODO : demander confirmation (window.confirm),
  //  deleteQuestion(props.question.id, authStorageService.getToken())
  //  204 -> emit('question-deleted') ; sinon afficher une erreur
  console.log('TODO supprimer', props.question.id);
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
