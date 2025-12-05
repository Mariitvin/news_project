import { createRouter, createWebHistory } from 'vue-router'
import List from './views/List.vue'
import Detail from './views/Detail.vue'
import Form from './views/Form.vue'
import Login from './views/Login.vue'
import Register from './views/Register.vue'

const routes = [
  { path: '/', component: List },
  { path: '/news/:id', component: Detail },
  { path: '/create', component: Form },
  { path: '/edit/:id', component: Form, props: true },
  { path: '/login', component: Login },
  { path: '/register', component: Register },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
