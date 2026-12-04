const NAME_KEY = 'playerName';
const SCORE_KEY = 'participationScore';

export default {
  clear() {
    window.localStorage.removeItem(NAME_KEY);
    window.localStorage.removeItem(SCORE_KEY);
  },
  savePlayerName(playerName) {
    window.localStorage.setItem(NAME_KEY, playerName);
  },
  getPlayerName() {
    return window.localStorage.getItem(NAME_KEY);
  },
  // participationScore = la réponse complète de POST /participations
  saveParticipationScore(participationScore) {
    window.localStorage.setItem(SCORE_KEY, JSON.stringify(participationScore));
  },
  getParticipationScore() {
    try {
      return JSON.parse(window.localStorage.getItem(SCORE_KEY));
    } catch {
      return null;
    }
  },
};
