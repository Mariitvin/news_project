<template>
  <div>
    <h2>Регистрация</h2>
    <form @submit.prevent="submit">
      <p><input v-model="username" placeholder="username" required /></p>
      <p><input type="password" v-model="password" placeholder="password" required /></p>
      <p><button type="submit">Зарегистрироваться</button></p>
    </form>
  </div>
</template>

<script>
import { register } from '../api'
export default {
  data(){ return { username:'', password:'' } },
  methods:{
    async submit(){
      try{
        await register({ username: this.username, password: this.password })
        alert('Зарегистрирован')
        this.$router.push('/login')
      }catch(e){
        alert('Ошибка регистрации')
      }
    }
  }
}
</script>
