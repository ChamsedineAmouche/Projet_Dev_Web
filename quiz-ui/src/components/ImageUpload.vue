<script setup>
// Composant fourni par le TP (page 8), avec 2 ajouts :
// limite de taille (aucune requête > 1 Mo) et prop lue dès le montage.
import { ref, onMounted, watch } from 'vue';

// 700 Ko : environ 935 Ko une fois en base 64
const MAX_FILE_SIZE = 700 * 1024;

const emit = defineEmits(['file-change']);
const props = defineProps(['fileDataUrl']);
const isSaving = ref(false);
const fileReader = new FileReader();
const fileInput = ref(null);
const file = ref(null);
const previewUrl = ref('');
const errorMessage = ref('');

watch(
  () => props.fileDataUrl,
  (newValue) => {
    previewUrl.value = newValue;
  },
  { immediate: true }
);

onMounted(() => {
  fileReader.addEventListener(
    'load',
    () => {
      // fileReader holds a b64 string of the image
      previewUrl.value = fileReader.result;
      isSaving.value = false;
      emit('file-change', previewUrl.value);
    },
    false
  );
});

function fileChange(event) {
  const input = event.target;
  // pick the first file uploaded
  file.value = input.files[0];
  errorMessage.value = '';
  if (!file.value) {
    return;
  }
  if (file.value.size > MAX_FILE_SIZE) {
    errorMessage.value = 'Image trop lourde (700 Ko maximum).';
    input.value = '';
    return;
  }
  isSaving.value = true;
  // set the file into the file reader
  // (next step is in the load eventListener defined in onMounted)
  fileReader.readAsDataURL(file.value);
}

function clickRemoveImageHandler() {
  file.value = null;
  emit('file-change', '');
  if (fileInput.value) {
    fileInput.value.value = '';
  }
}
</script>

<template>
  <input
    ref="fileInput"
    tabindex="-1"
    type="file"
    name="uploadInput"
    :disabled="isSaving"
    accept="image/jpeg, image/png, image/gif"
    class="input-file"
    @change="fileChange"
  />
  <p v-if="errorMessage" class="qs-error">{{ errorMessage }}</p>
  <a
    v-if="previewUrl"
    class="remove-link"
    href="#"
    @click.prevent="clickRemoveImageHandler"
    >Supprimer l'image</a
  >
</template>

<style scoped>
.remove-link {
  display: block;
}
</style>
