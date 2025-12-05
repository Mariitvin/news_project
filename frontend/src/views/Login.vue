<template>
  <div>
    <h2>Вход</h2>
    <form @submit.prevent="submit">
      <p><input v-model="username" placeholder="username" required /></p>
      <p><input type="password" v-model="password" placeholder="password" required /></p>
      <p><button type="submit">Войти</button></p>
    </form>
  </div>
</template>

<script>
import { login } from '../api'
export default {
  data(){ return { username:'', password:'' } },
  methods:{
    async submit(){
      try{
        await login({ username: this.username, password: this.password })
        alert('Успешно')
        this.$router.push('/')
      }catch(e){
        alert('Ошибка входа')
      }
    }
  }
}
</script>
