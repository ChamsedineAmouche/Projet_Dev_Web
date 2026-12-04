import axios from 'axios';

// L'URL de l'API vient UNIQUEMENT de VITE_API_URL (.env.development ou Dockerfile)
const instance = axios.create({
  baseURL: `${import.meta.env.VITE_API_URL}`,
});

export default {
  // Renvoie toujours { status, data }, même en cas d'erreur.
  // status = 0 si l'API est injoignable.
  async call(method, resource, data = null, token = null) {
    const headers = { 'Content-Type': 'application/json' };
    if (token != null) {
      headers.authorization = 'Bearer ' + token;
    }

    try {
      const response = await instance({ method, headers, url: resource, data });
      return { status: response.status, data: response.data };
    } catch (error) {
      console.error(error);
      return {
        status: error.response?.status ?? 0,
        data: error.response?.data ?? null,
      };
    }
  },

  // ---- Partie publique ----
  getQuizInfo() {
    return this.call('get', 'quiz-info');
  },
  getQuestion(position) {
    return this.call('get', `questions?position=${position}`);
  },
  submitParticipation(playerName, answers) {
    return this.call('post', 'participations', { playerName, answers });
  },

  // ---- Administration ----
  login(password) {
    return this.call('post', 'login', { password });
  },
  getQuestionById(id) {
    return this.call('get', `questions/${id}`);
  },
  createQuestion(question, token) {
    return this.call('post', 'questions', question, token);
  },
  updateQuestion(id, question, token) {
    return this.call('put', `questions/${id}`, question, token);
  },
  deleteQuestion(id, token) {
    return this.call('delete', `questions/${id}`, null, token);
  },
};
