<template>
  <div>
    <h2>Список новостей</h2>
    <div v-if="loading">Загрузка...</div>
    <ul v-else>
      <li v-for="n in news" :key="n.id">
        <router-link :to="'/news/'+n.id">{{ n.title }}</router-link>
        — {{ n.category }} — {{ formatDate(n.published_at) }}
      </li>
    </ul>
  </div>
</template>

<script>
import { getNews } from '../api'
export default {
  data(){ return { news: [], loading: true } },
  async created(){
    try{
      this.news = await getNews()
    }catch(e){
      console.error(e)
    }finally{
      this.loading = false
    }
  },
  methods:{
    formatDate(s){ return new Date(s).toLocaleString() }
  }
}
</script>
