<template>
  <div class="min-h-screen bg-gray-50 pb-12">
    <!-- Loading State -->
    <div v-if="ideaStore.loading" class="flex justify-center items-center h-screen">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
    </div>

    <div v-else-if="idea" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- Header -->
      <div class="mb-8 flex flex-col sm:flex-row sm:items-center sm:justify-between">
        <div class="flex-1">
          <div class="flex items-center gap-4 mb-2">
             <button @click="$router.push('/')" class="text-gray-500 hover:text-gray-700">&larr; Back</button>
             <span class="text-gray-300">|</span>
             <h1 class="text-3xl font-bold text-gray-900">{{ idea.title }}</h1>
          </div>
          <div class="flex items-center gap-4">
             <select v-model="idea.status" @change="updateStatus" class="border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary text-sm font-semibold uppercase tracking-wide">
                <option value="idea">Idea Stage</option>
                <option value="validation">Validation</option>
                <option value="mvp">MVP Building</option>
                <option value="completed">Completed</option>
                <option value="abandoned">Abandoned</option>
             </select>
             <span class="text-sm text-gray-500">Created {{ new Date(idea.created_at).toLocaleDateString() }}</span>
          </div>
        </div>
        <div class="mt-4 sm:mt-0">
          <button @click="deleteIdea" class="text-red-600 hover:text-red-800 text-sm font-medium">Delete Idea</button>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Main Content: Lean Canvas & Description -->
        <div class="lg:col-span-2 space-y-8">
           <!-- Description -->
           <div class="bg-white shadow rounded-lg p-6">
              <h3 class="text-lg font-medium text-gray-900 mb-4">Description</h3>
              <textarea v-model="idea.description" @blur="saveIdea" rows="3" class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary border p-2" placeholder="Describe your idea..."></textarea>
           </div>

           <!-- Lean Canvas -->
           <div class="bg-white shadow rounded-lg p-6">
              <h3 class="text-lg font-medium text-gray-900 mb-6 border-b pb-2">Lean Canvas</h3>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                 <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Problem</label>
                    <textarea v-model="idea.problem" @blur="saveIdea" rows="4" class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary border p-2 text-sm" placeholder="Top 3 problems..."></textarea>
                 </div>
                 <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Solution</label>
                    <textarea v-model="idea.solution" @blur="saveIdea" rows="4" class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary border p-2 text-sm" placeholder="Top 3 features..."></textarea>
                 </div>
                 <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Unique Value Prop</label>
                    <textarea v-model="idea.unique_value_prop" @blur="saveIdea" rows="4" class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary border p-2 text-sm" placeholder="Why are you different?"></textarea>
                 </div>
                 <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Revenue Streams</label>
                    <textarea v-model="idea.revenue_streams" @blur="saveIdea" rows="4" class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary border p-2 text-sm" placeholder="How will you make money?"></textarea>
                 </div>
              </div>
           </div>
        </div>

        <!-- Sidebar: Milestones -->
        <div class="lg:col-span-1">
           <div class="bg-white shadow rounded-lg p-6 sticky top-6">
              <h3 class="text-lg font-medium text-gray-900 mb-4">Milestones</h3>
              
              <!-- Completion Progress -->
              <div class="mb-6">
                 <div class="flex justify-between text-sm text-gray-600 mb-1">
                    <span>Progress</span>
                    <span>{{ progress }}%</span>
                 </div>
                 <div class="w-full bg-gray-200 rounded-full h-2.5">
                    <div class="bg-primary h-2.5 rounded-full" :style="{ width: progress + '%' }"></div>
                 </div>
              </div>

              <!-- Add Milestone -->
              <form @submit.prevent="addMilestone" class="mb-6 flex gap-2">
                 <input v-model="newMilestone" placeholder="New milestone..." class="flex-1 border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary border px-3 py-1 text-sm" required />
                 <button type="submit" class="bg-primary text-white px-3 py-1 rounded-md text-sm hover:bg-blue-600">+</button>
              </form>

              <!-- List -->
              <div class="space-y-3">
                 <div v-for="milestone in idea.milestones" :key="milestone.id" class="flex items-start gap-3 group">
                    <input type="checkbox" :checked="milestone.completed" @change="toggleMilestone(milestone)" class="mt-1 h-4 w-4 text-primary focus:ring-primary border-gray-300 rounded cursor-pointer" />
                    <div class="flex-1">
                       <span :class="{ 'line-through text-gray-400': milestone.completed, 'text-gray-700': !milestone.completed }" class="text-sm block">{{ milestone.title }}</span>
                    </div>
                    <button @click="removeMilestone(milestone.id)" class="text-gray-400 hover:text-red-500 opacity-0 group-hover:opacity-100 transition text-xs">&times;</button>
                 </div>
                 <p v-if="!idea.milestones || idea.milestones.length === 0" class="text-gray-400 text-sm text-center italic py-2">No milestones yet.</p>
              </div>
           </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useIdeaStore } from '../stores/ideas'
import { storeToRefs } from 'pinia'

const route = useRoute()
const router = useRouter()
const ideaStore = useIdeaStore()
const { currentIdea: idea } = storeToRefs(ideaStore)

const newMilestone = ref('')

onMounted(async () => {
   if (route.params.id) {
       await ideaStore.fetchIdea(parseInt(route.params.id))
   }
})

const progress = computed(() => {
    if (!idea.value || !idea.value.milestones || idea.value.milestones.length === 0) return 0
    const completed = idea.value.milestones.filter(m => m.completed).length
    return Math.round((completed / idea.value.milestones.length) * 100)
})

const saveIdea = async () => {
    if (idea.value) {
        await ideaStore.updateIdea(idea.value.id, {
            description: idea.value.description,
            problem: idea.value.problem,
            solution: idea.value.solution,
            unique_value_prop: idea.value.unique_value_prop,
            revenue_streams: idea.value.revenue_streams
        })
    }
}

const updateStatus = async () => {
     if (idea.value) {
        await ideaStore.updateIdea(idea.value.id, { status: idea.value.status })
    }
}

const deleteIdea = async () => {
    if (confirm('Are you sure you want to delete this startup idea? This cannot be undone.')) {
        await ideaStore.deleteIdea(idea.value.id)
        router.push('/')
    }
}

const addMilestone = async () => {
    if (!newMilestone.value.trim()) return
    await ideaStore.addMilestone(idea.value.id, { title: newMilestone.value })
    newMilestone.value = ''
}

const toggleMilestone = async (milestone) => {
    await ideaStore.updateMilestone(idea.value.id, milestone.id, { completed: !milestone.completed })
}

const removeMilestone = async (milestoneId) => {
    await ideaStore.deleteMilestone(idea.value.id, milestoneId)
}
</script>
