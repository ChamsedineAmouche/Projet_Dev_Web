const TOKEN_KEY = 'adminToken';

export default {
  saveToken(token) {
    window.localStorage.setItem(TOKEN_KEY, token);
  },
  getToken() {
    return window.localStorage.getItem(TOKEN_KEY);
  },
  clear() {
    window.localStorage.removeItem(TOKEN_KEY);
  },
};
