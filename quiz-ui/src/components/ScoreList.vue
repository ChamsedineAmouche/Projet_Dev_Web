<script setup>
import { computed } from 'vue';

// Tableau des scores partagé par l'accueil et la page de score.
const props = defineProps({
  // tableau "scores" de GET /quiz-info (déjà trié par l'API)
  scores: { type: Array, required: true },
  limit: { type: Number, default: 10 },
  // index (à partir de 0) de la ligne à mettre en évidence, -1 = aucune
  highlightIndex: { type: Number, default: -1 },
});

const visibleScores = computed(() => props.scores.slice(0, props.limit));
const medals = ['🥇', '🥈', '🥉'];
</script>

<template>
  <p v-if="scores.length === 0" class="qs-muted">
    Aucune participation pour le moment. Sois le premier !
  </p>
  <table v-else class="table align-middle mb-0">
    <thead>
      <tr>
        <th>Rang</th>
        <th>Joueur</th>
        <th class="text-end">Score</th>
      </tr>
    </thead>
    <tbody>
      <tr
        v-for="(entry, index) in visibleScores"
        :key="index"
        :class="{ 'table-warning': index === highlightIndex }"
      >
        <td>{{ medals[index] ?? index + 1 }}</td>
        <td>{{ entry.playerName }}</td>
        <td class="text-end fw-bold">{{ entry.score }}</td>
      </tr>
    </tbody>
  </table>
</template>
