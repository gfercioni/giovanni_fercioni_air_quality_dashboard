<template>
  <div class="min-h-screen bg-gray-50 py-8">
    <div class="max-w-7xl mx-auto px-4">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">Stazioni di Monitoraggio</h1>
      
      <div v-if="pending" class="text-center py-12">
        <p class="text-gray-600">Caricamento...</p>
      </div>
      
      <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
        <p class="text-red-800">Errore: {{ error }}</p>
      </div>
      
      <div v-else-if="stations && stations.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <NuxtLink
          v-for="station in stations"
          :key="station.id"
          :to="`/station/${station.id}`"
          class="bg-white rounded-lg shadow hover:shadow-lg transition-shadow p-6 border border-gray-200"
        >
          <h2 class="text-xl font-semibold text-gray-900 mb-2">{{ station.name }}</h2>
          <p class="text-sm text-gray-600 mb-1">{{ station.site }}</p>
          <p class="text-sm text-gray-500">{{ station.address }}</p>
        </NuxtLink>
      </div>
      
      <div v-else class="text-center py-12">
        <p class="text-gray-600">Nessuna stazione trovata</p>
      </div>
    </div>
  </div>
</template>

<script setup>
const { getStations } = useApi()

const { data, pending, error } = await useAsyncData('stations', async () => {
  const result = await getStations()
  return result.stations
})

const stations = computed(() => data.value || [])
</script>