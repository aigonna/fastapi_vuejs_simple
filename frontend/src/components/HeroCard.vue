<script setup lang="ts">
const props = defineProps<{hero: 
        {id: number; name: string; age?:number; secret_name:string}}>()
const emit = defineEmits<{
    (e: 'edit', hero: typeof props.hero): void 
    (e: 'delete', id:number): void
}>()
</script>


<template>
  <div class="card">
    <div><b>{{ props.hero.name }}</b> <span class="meta">({{ props.hero.age ?? 'N/A' }})</span></div>
    <div class="meta">Secret: {{ props.hero.secret_name }}</div>
    <div class="actions">
      <button class="btn" @click="emit('edit', props.hero)">Edit</button>
      <button class="btn btn-danger" @click="emit('delete', props.hero.id)">Delete</button>
    </div>
  </div>
</template>
