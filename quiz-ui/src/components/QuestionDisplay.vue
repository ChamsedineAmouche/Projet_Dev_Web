<script setup>
// CAMARADE A : composant "dumb", il affiche et émet, rien d'autre.
defineProps({
  // objet renvoyé par GET /questions?position=n
  question: { type: Object, required: true },
  // true pendant un envoi : empêche le double clic
  disabled: { type: Boolean, default: false },
});

// position de la réponse choisie : 1, 2, 3 ou 4
const emit = defineEmits(['answer-clicked']);
</script>

<template>
  <div class="qs-card">
    <h2 class="qs-title h4">{{ question.title }}</h2>
    <img v-if="question.image" :src="question.image" alt="" class="qs-image" />
    <p class="lead">{{ question.text }}</p>

    <!-- Ne jamais afficher answer.isCorrect ici -->
    <button
      v-for="(answer, index) in question.possibleAnswers"
      :key="answer.id"
      type="button"
      class="qs-answer"
      :disabled="disabled"
      @click="emit('answer-clicked', index + 1)"
    >
      {{ answer.text }}
    </button>
  </div>
</template>
