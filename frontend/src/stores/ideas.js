import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../api'

export const useIdeaStore = defineStore('ideas', () => {
  const ideas = ref([])
  const currentIdea = ref(null)
  const loading = ref(false)

  async function fetchIdeas() {
    loading.value = true
    try {
      const response = await api.get('/ideas/')
      ideas.value = response.data
    } finally {
      loading.value = false
    }
  }

  async function createIdea(idea) {
    const response = await api.post('/ideas/', idea)
    ideas.value.push(response.data)
  }

  async function deleteIdea(id) {
    await api.delete(`/ideas/${id}`)
    ideas.value = ideas.value.filter(i => i.id !== id)
  }

  async function fetchIdea(id) {
    loading.value = true
    try {
      const response = await api.get(`/ideas/${id}`)
      currentIdea.value = response.data
      await fetchMilestones(id)
    } finally {
      loading.value = false
    }
  }

  async function updateIdea(id, data) {
    const response = await api.put(`/ideas/${id}`, data)
    currentIdea.value = { ...currentIdea.value, ...response.data }
    // Update list too
    const index = ideas.value.findIndex(i => i.id === id)
    if (index !== -1) ideas.value[index] = response.data
  }

  // Milestones
  async function fetchMilestones(ideaId) {
    const response = await api.get(`/ideas/${ideaId}/milestones/`)
    if (currentIdea.value && currentIdea.value.id === ideaId) {
        currentIdea.value.milestones = response.data
    }
  }

  async function addMilestone(ideaId, milestone) {
    const response = await api.post(`/ideas/${ideaId}/milestones/`, milestone)
    if (currentIdea.value && currentIdea.value.id === ideaId) {
      if (!currentIdea.value.milestones) currentIdea.value.milestones = []
      currentIdea.value.milestones.push(response.data)
    }
  }

  async function updateMilestone(ideaId, milestoneId, data) {
    const response = await api.put(`/ideas/${ideaId}/milestones/${milestoneId}`, data)
    if (currentIdea.value && currentIdea.value.id === ideaId) {
       const index = currentIdea.value.milestones.findIndex(m => m.id === milestoneId)
       if (index !== -1) currentIdea.value.milestones[index] = response.data
    }
  }

  async function deleteMilestone(ideaId, milestoneId) {
    await api.delete(`/ideas/${ideaId}/milestones/${milestoneId}`)
     if (currentIdea.value && currentIdea.value.id === ideaId) {
       currentIdea.value.milestones = currentIdea.value.milestones.filter(m => m.id !== milestoneId)
    }
  }

  return { 
    ideas, 
    currentIdea, 
    loading, 
    fetchIdeas, 
    createIdea, 
    deleteIdea, 
    fetchIdea, 
    updateIdea,
    addMilestone,
    updateMilestone,
    deleteMilestone
  }
})
