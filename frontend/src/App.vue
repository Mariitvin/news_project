<template>
  <div>
    <header style="padding:1rem; border-bottom:1px solid #ddd">
      <h1 style="display:inline">Новости</h1>
      <nav style="float:right">
        <router-link to="/">Список</router-link> |
        <router-link to="/create">Создать</router-link> |
        <router-link to="/login">Войти</router-link> |
        <router-link to="/register">Регистрация</router-link>
      </nav>
    </header>
    <main style="padding:1rem">
      <router-view />
    </main>
  </div>
</template>
