<script setup>
// camarade B : création (question = null) ou édition d'une question
import { ref, onMounted } from 'vue';
import ImageUpload from '@/components/ImageUpload.vue';
import quizApiService from '@/services/QuizApiService';
import authStorageService from '@/services/AuthStorageService';

const props = defineProps({
  question: { type: Object, default: null },
});
const emit = defineEmits(['saved', 'cancelled', 'unauthorized']);

// Copie locale : les props sont en lecture seule
const position = ref(props.question?.position ?? 1);
const title = ref(props.question?.title ?? '');
const text = ref(props.question?.text ?? '');
const image = ref(props.question?.image ?? '');
const answers = ref(
  props.question
    ? props.question.possibleAnswers.map((a) => ({
        text: a.text,
        isCorrect: a.isCorrect,
      }))
    : [1, 2, 3, 4].map((n) => ({ text: '', isCorrect: n === 1 }))
);
const errorMessage = ref('');

// Une seule bonne réponse : cocher une case décoche les autres
function setCorrectAnswer(index, event) {
  answers.value.forEach((answer, i) => (answer.isCorrect = i === index));
  // sans cela, décocher l'unique case cochée la laisse vide à l'écran
  event.target.checked = true;
}

async function save() {
  errorMessage.value = '';
  const body = {
    position: position.value,
    title: title.value,
    text: text.value,
    image: image.value,
    possibleAnswers: answers.value,
  };
  const token = authStorageService.getToken();

  // modif si on a une question sinon creation
  const response = props.question
    ? await quizApiService.updateQuestion(props.question.id, body, token)
    : await quizApiService.createQuestion(body, token);

  if (response.status === 200 || response.status === 204) {
    emit('saved');
  } else if (response.status === 401) {
    emit('unauthorized');
  } else if (response.status === 400) {
    // ya une erreur 400 on affiche le msg
    errorMessage.value = response.data?.error ?? 'Question invalide';
  } else if (response.status === 0) {
    errorMessage.value = 'Serveur injoignable';
  } else {
    errorMessage.value = response.data?.error ?? 'Enregistrement impossible';
  }
}

onMounted(async () => {
  // en creation la position par defaut c'est size + 1
  if (!props.question) {
    const info = await quizApiService.getQuizInfo();
    if (info.status === 200) {
      position.value = info.data.size + 1;
    }
  }
});
</script>

<template>
  <form class="qs-card" @submit.prevent="save">
    <h2 class="qs-title h4">
      {{ props.question ? 'Modifier la question' : 'Nouvelle question' }}
    </h2>

    <label class="form-label" for="position">Position</label>
    <input
      id="position"
      v-model.number="position"
      type="number"
      min="1"
      class="form-control mb-2"
      required
    />

    <label class="form-label" for="title">Titre</label>
    <input id="title" v-model="title" class="form-control mb-2" required />

    <label class="form-label" for="text">Intitulé</label>
    <textarea id="text" v-model="text" class="form-control mb-2" required></textarea>

    <p class="form-label">Image</p>
    <img v-if="image" :src="image" alt="Aperçu" class="qs-image" />
    <ImageUpload :file-data-url="image" @file-change="(value) => (image = value)" />

    <p class="form-label mt-3">Réponses (coche la bonne)</p>
    <div v-for="(answer, index) in answers" :key="index" class="input-group mb-2">
      <div class="input-group-text">
        <input
          type="checkbox"
          :checked="answer.isCorrect"
          :aria-label="`Réponse ${index + 1} correcte`"
          @change="setCorrectAnswer(index, $event)"
        />
      </div>
      <input
        v-model="answer.text"
        class="form-control"
        :placeholder="`Réponse ${index + 1}`"
        required
      />
    </div>

    <p v-if="errorMessage" class="qs-error">{{ errorMessage }}</p>

    <div class="d-flex gap-2 mt-3">
      <button type="submit" class="qs-btn qs-btn-primary">Enregistrer</button>
      <button type="button" class="qs-btn qs-btn-secondary" @click="emit('cancelled')">
        Annuler
      </button>
    </div>
  </form>
</template>
