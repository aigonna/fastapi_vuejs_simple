<script setup lang="ts">
import { ref, onMounted } from 'vue'
import HeroModal from './components/HeroModal.vue'
import HeroCard from './components/HeroCard.vue'
import type { Hero } from './api'
import { listHeroes, removeHero } from './api'

const heroes = ref<Hero[]>([])
const loading = ref(false)
const error = ref('')
const showModal = ref(false)
const selectedHero = ref<Hero | null>(null)

const fetchHeroes = async () => {
  loading.value = true
  try {
    heroes.value = await listHeroes()
  } catch (err: any) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}

const deleteHero = async (id: number) => {
  try {
    await removeHero(id)
    heroes.value = heroes.value.filter((h) => h.id !== id)
  } catch {
    error.value = 'Failed to delete hero'
  }
}

const handleSave = (hero: Hero) => {
  if (selectedHero.value) {
    const i = heroes.value.findIndex((h) => h.id === hero.id)
    if (i !== -1) heroes.value[i] = hero
  } else {
    heroes.value.push(hero)
  }
  showModal.value = false
  selectedHero.value = null
}

onMounted(fetchHeroes)
</script>

<template>
  <div class="container">
    <header class="header">
      <h1 class="title">🦸 Heroes CRUD</h1>
      <button class="btn btn-primary" @click="() => { selectedHero = null; showModal = true }">+ Add Hero</button>
    </header>

    <div v-if="loading">Loading...</div>
    <div v-if="error" style="color:#dc2626">{{ error }}</div>
    <div v-if="!loading && heroes.length === 0" class="card">暂无数据，点击右上角 “+ Add Hero” 新增。</div>

    <div class="grid">
      <HeroCard
        v-for="hero in heroes"
        :key="hero.id"
        :hero="hero"
        @edit="(h) => { selectedHero = h; showModal = true }"
        @delete="deleteHero"
      />
    </div>

    <HeroModal
      v-if="showModal"
      :hero="selectedHero"
      @close="() => { showModal = false; selectedHero = null }"
      @saved="handleSave"
    />
  </div>
</template>
