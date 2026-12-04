<script setup>
// CAMARADE A : score du joueur, classement, meilleurs scores actualisés.
import { ref } from 'vue';
import ScoreList from '@/components/ScoreList.vue';

// Imports dont tu auras besoin :
//   import { onMounted } from 'vue';
//   import quizApiService from '@/services/QuizApiService';
//   import participationStorageService from '@/services/ParticipationStorageService';

const playerName = ref('');
const score = ref(0);
const totalQuestions = ref(0);
const rank = ref(0); // 1 = premier
const scores = ref([]);

// TODO onMounted :
//  1. result = getParticipationScore() ; si null -> rediriger vers '/'
//  2. playerName et score = result.playerName et result.score
//  3. getQuizInfo() -> scores et totalQuestions (data.size)
//  4. rank = index de la première ligne avec le même playerName et le même score, + 1
</script>

<template>
  <div class="qs-page">
    <section class="qs-card text-center">
      <h1 class="qs-title">Coup de sifflet final !</h1>
      <p class="display-5 fw-bold">{{ score }} / {{ totalQuestions }}</p>
      <p>
        {{ playerName }}, tu es classé <strong>n°{{ rank }}</strong> sur
        {{ scores.length }} participations.
      </p>
      <router-link to="/" class="qs-btn qs-btn-primary">Retour à l'accueil</router-link>
    </section>

    <section class="qs-card">
      <h2 class="qs-title h4">🏆 Meilleurs scores</h2>
      <ScoreList :scores="scores" :highlight-index="rank - 1" />
    </section>
  </div>
</template>
