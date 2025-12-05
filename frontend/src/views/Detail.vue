<template>
  <div>
    <button @click="$router.back()">Назад</button>
    <h2 v-if="item">{{ item.title }}</h2>
    <p v-if="item"><strong>Категория:</strong> {{ item.category }}</p>
    <p v-if="item"><strong>Дата:</strong> {{ formatDate(item.published_at) }}</p>
    <div v-if="item">{{ item.text }}</div>
  </div>
</template>

<script>
import { getNewsItem } from '../api'
export default {
  data(){ return { item: null } },
  async created(){
    const id = this.$route.params.id
    this.item = await getNewsItem(id)
  },
  methods:{ formatDate(s){ return new Date(s).toLocaleString() } }
}
</script>
