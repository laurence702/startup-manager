<template>
  <div class="min-h-screen bg-gray-100">
    <nav class="bg-white shadow">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between h-16">
          <div class="flex">
            <div class="flex-shrink-0 flex items-center">
              <h1 class="text-xl font-bold text-gray-900">Startup Manager</h1>
            </div>
          </div>
          <div class="flex items-center">
            <button @click="handleLogout" class="ml-4 px-3 py-2 rounded-md text-sm font-medium text-gray-700 hover:text-gray-900 hover:bg-gray-50">
              Logout
            </button>
          </div>
        </div>
      </div>
    </nav>

    <div class="py-10">
      <header>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h1 class="text-3xl font-bold leading-tight text-gray-900">Dashboard</h1>
        </div>
      </header>
      <main>
        <div class="max-w-7xl mx-auto sm:px-6 lg:px-8">
          <div class="px-4 py-8 sm:px-0">
             <!-- Action Bar -->
             <div class="mb-6 flex justify-between items-center">
                <h2 class="text-2xl font-bold text-gray-800">Your Startups</h2>
                <button @click="showCreateModal = true" class="bg-primary text-white px-4 py-2 rounded-md hover:bg-blue-600 transition">
                   + New Idea
                </button>
             </div>

             <!-- Startups Grid -->
             <div v-if="ideaStore.loading" class="flex justify-center p-12">
                 <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
             </div>
             
             <div v-else-if="ideaStore.ideas.length === 0" class="border-4 border-dashed border-gray-200 rounded-lg h-96 flex flex-col items-center justify-center text-center">
                 <svg class="h-16 w-16 text-gray-400 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                 </svg>
                 <p class="text-gray-500 text-lg mb-4">No ideas yet. Start your journey!</p>
                 <button @click="showCreateModal = true" class="text-primary font-medium hover:underline">Create your first startup</button>
             </div>

             <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                <div v-for="idea in ideaStore.ideas" :key="idea.id" @click="goToIdea(idea.id)" class="bg-white rounded-lg shadow hover:shadow-lg transition cursor-pointer border border-gray-100 p-6 flex flex-col justify-between">
                   <div>
                       <div class="flex justify-between items-start mb-2">
                          <h3 class="text-xl font-bold text-gray-900 truncate">{{ idea.title }}</h3>
                          <span :class="statusClass(idea.status)" class="px-2 py-1 text-xs rounded-full uppercase font-semibold tracking-wide">{{ idea.status }}</span>
                       </div>
                       <p class="text-gray-500 line-clamp-3 text-sm mb-4">{{ idea.description || 'No description provided.' }}</p>
                   </div>
                   <div class="border-t pt-4 text-xs text-gray-400 flex justify-between items-center">
                      <span>Created: {{ new Date(idea.created_at).toLocaleDateString() }}</span>
                      <span class="text-primary font-medium">View Details &rarr;</span>
                   </div>
                </div>
             </div>
          </div>
        </div>
      </main>
    </div>

    <!-- Create Modal -->
    <div v-if="showCreateModal" class="relative z-10" aria-labelledby="modal-title" role="dialog" aria-modal="true">
      <div class="fixed inset-0 bg-gray-500/75 transition-opacity"></div>

      <div class="fixed inset-0 z-10 w-screen overflow-y-auto">
        <div class="flex min-h-full items-end justify-center p-4 text-center sm:items-center sm:p-0">
          <div class="relative transform overflow-hidden rounded-lg bg-white text-left shadow-xl transition-all sm:my-8 sm:w-full sm:max-w-lg">
            <div class="bg-white px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
               <h3 class="text-lg leading-6 font-medium text-gray-900 mb-4" id="modal-title">New Startup Idea</h3>
               <form @submit.prevent="handleCreate">
                  <div class="mb-4">
                     <label class="block text-sm font-medium text-gray-700 mb-1">Title</label>
                     <input v-model="newIdea.title" required class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary p-2 border" placeholder="e.g. Uber for Cats" />
                  </div>
                  <div class="mb-4">
                     <label class="block text-sm font-medium text-gray-700 mb-1">Description</label>
                     <textarea v-model="newIdea.description" rows="3" class="w-full border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary p-2 border" placeholder="Brief elevator pitch..."></textarea>
                  </div>
                  <div class="flex justify-end gap-3 mt-6">
                     <button type="button" @click="showCreateModal = false" class="px-4 py-2 border border-gray-300 rounded-md text-gray-700 hover:bg-gray-50">Cancel</button>
                     <button type="submit" class="px-4 py-2 bg-primary text-white rounded-md hover:bg-blue-600">Create Idea</button>
                  </div>
               </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import { useIdeaStore } from '../stores/ideas'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const ideaStore = useIdeaStore()
const router = useRouter()

const showCreateModal = ref(false)
const newIdea = ref({
    title: '',
    description: '',
    status: 'idea'
})

onMounted(() => {
    ideaStore.fetchIdeas()
})

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}

const handleCreate = async () => {
    await ideaStore.createIdea(newIdea.value)
    showCreateModal.value = false
    newIdea.value = { title: '', description: '', status: 'idea' }
}

const goToIdea = (id) => {
    router.push({ name: 'idea-detail', params: { id: id } })
}

const statusClass = (status) => {
    const map = {
        'idea': 'bg-blue-100 text-blue-800',
        'validation': 'bg-yellow-100 text-yellow-800',
        'mvp': 'bg-purple-100 text-purple-800',
        'completed': 'bg-green-100 text-green-800',
        'abandoned': 'bg-gray-100 text-gray-800'
    }
    return map[status] || 'bg-gray-100 text-gray-800'
}
</script>
