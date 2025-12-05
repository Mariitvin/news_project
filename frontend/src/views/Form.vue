<template>
  <div>
    <h2>{{ isEdit ? 'Редактировать' : 'Создать' }} новость</h2>
    <form @submit.prevent="submit">
      <p><label>Заголовок<br><input v-model="title" required /></label></p>
      <p><label>Категория<br>
        <select v-model="category" required>
          <option value="politics">Политика</option>
          <option value="tech">Технологии</option>
          <option value="life">Жизнь</option>
        </select>
      </label></p>
      <p><label>Текст<br><textarea v-model="text" rows="8"></textarea></label></p>
      <p><button type="submit">Сохранить</button></p>
    </form>
  </div>
</template>

<script>
import { createNews, updateNews, getNewsItem } from '../api'
export default {
  props: ['id'],
  data(){ return { title:'', text:'', category:'tech', loading:false } },
  computed: { isEdit(){ return !!this.$route.params.id } },
  async created(){
    if(this.isEdit){
      const id = this.$route.params.id
      const item = await getNewsItem(id)
      this.title = item.title; this.text = item.text; this.category = item.category
    }
  },
  methods:{
    async submit(){
      const payload = { title:this.title, text:this.text, category:this.category }
      try{
        if(this.isEdit){
          await updateNews(this.$route.params.id, payload)
          this.$router.push('/news/'+this.$route.params.id)
        } else {
          await createNews(payload)
          this.$router.push('/')
        }
      }catch(e){
        alert('Ошибка: ' + e.status)
      }
    }
  }
}
</script>
