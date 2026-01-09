import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '@/views/Dashboard.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Dashboard
  },
  {
    path: '/stats',
    name: 'Stats',
    component: () => import('@/views/Stats.vue')
  },
  {
    path: '/share',
    name: 'Share',
    component: () => import('@/views/Share.vue')
  },
  {
    path: '/goals',
    name: 'Goals',
    component: () => import('@/views/Goals.vue')
  },
  {
    path: '/todo',
    name: 'Todo',
    component: () => import('@/views/Todo.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router

