<script setup>
import { RouterLink, RouterView } from 'vue-router';
</script>

<template>
  <header class="qs-header">
    <RouterLink to="/" class="qs-brand">⚽ Quiz Sport 🏎️</RouterLink>
    <nav>
      <RouterLink to="/">Accueil</RouterLink>
      <RouterLink to="/admin">Admin</RouterLink>
    </nav>
  </header>

  <main>
    <RouterView />
  </main>
</template>

<style scoped>
.qs-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  background: var(--qs-night);
  padding: 0.8rem 1.5rem;
  border-bottom: 4px solid var(--qs-grass);
}
.qs-header a {
  color: #fff;
  text-decoration: none;
}
.qs-brand {
  font-weight: 800;
  font-size: 1.2rem;
}
nav {
  display: flex;
  gap: 1.5rem;
}
nav a.router-link-exact-active {
  color: var(--qs-gold);
  font-weight: 700;
}
</style>
