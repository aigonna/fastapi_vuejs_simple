<script setup lang="ts">
import {ref, watch} from 'vue'
import {createHero, updateHero} from '../api'

const props = defineProps<{
    hero: {id?: number; name: string; age?: number; secret_name: string} | null
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'saved', hero: { id: number; name: string; age?: number; secret_name: string }): void
}>()

const name = ref('')
const age = ref('')
const secretName = ref('')

watch(
    () => props.hero, //监听源：返回要观察的值
    (h) => {
        if (h) {
            name.value = h.name
            age.value = h.age?.toString() || ''
            secretName.value = h.secret_name
        } else {
            name.value = ''
            age.value = ''
            secretName.value = ''
        }
    },
    { immediate: true }, //选项组件挂载时立刻跑一次回调
)

const save = async () => {
    const payload = {
        name: name.value,
        age: age.value ? parseInt(age.value) : undefined,
        secret_name: secretName.value,
    }
    try {
      const result = props.hero?.id
        ? await updateHero(props.hero.id, payload)
        : await createHero(payload)
      emit('saved', result)
    } catch (e) {
      alert('Error: ' + (e as Error).message)
    }
}

</script>




<template>
  <div class="overlay">
    <div class="modal">
      <h3>{{ hero?.id ? 'Edit Hero' : 'Add Hero' }}</h3>

      <div class="field">
        <label class="label">Name</label>
        <input v-model="name" type="text" class="input" placeholder="Name"/>
      </div>
      <div class="field">
        <label class="label">Age (optional)</label>
        <input v-model="age" type="number" class="input" placeholder="Age"/>
      </div>
      <div class="field">
        <label class="label">Secret Name</label>
        <input v-model="secretName" type="text" class="input" placeholder="Secret Name"/>
      </div>

      <div class="modal-actions">
        <button class="btn" @click="emit('close')">Cancel</button>
        <button class="btn btn-primary" @click="save">{{ hero?.id ? 'Update' : 'Create' }}</button>
      </div>
    </div>
  </div>
</template>
