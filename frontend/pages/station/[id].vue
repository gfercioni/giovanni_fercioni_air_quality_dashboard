<template>
  <div class="min-h-screen bg-gray-50 py-8">
    <div class="max-w-7xl mx-auto px-4">
      <!-- Back button -->
      <NuxtLink to="/" class="inline-flex items-center text-blue-600 hover:text-blue-800 mb-6">
        ← Torna alla lista
      </NuxtLink>

      <div v-if="pending" class="text-center py-12">
        <p class="text-gray-600">Caricamento...</p>
      </div>

      <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
        <p class="text-red-800">Errore nel caricamento dei dati</p>
      </div>

      <div v-else-if="station">
        <!-- Header -->
        <div class="mb-8">
          <h1 class="text-3xl font-bold text-gray-900 mb-2">{{ station.name }}</h1>
          <p class="text-gray-600">{{ station.site }}</p>
          <p class="text-sm text-gray-500">{{ station.address }}</p>
        </div>
        
        <!-- Metriche - Solo PM10, PM2.5, NO2 -->
        <div v-for="metric in pollutantMetrics" :key="metric.name" class="mt-8">
          <h2 class="text-2xl font-semibold text-gray-800 mb-4">
            {{ metric.name }} <span class="text-lg text-gray-600">({{ metric.unit_of_measurement }})</span>
          </h2>

          <!-- Medie ponderate -->
          <div v-if="metric.weighted_averages" class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
            <div class="bg-blue-50 border border-blue-200 rounded-lg p-4">
              <p class="text-sm text-blue-600 font-medium">Media Ponderata Min (7 giorni)</p>
              <p class="text-2xl font-bold text-blue-900">
                {{ metric.weighted_averages.weighted_min?.toFixed(2) || 'N/A' }}
              </p>
            </div>
            <div class="bg-green-50 border border-green-200 rounded-lg p-4">
              <p class="text-sm text-green-600 font-medium">Media Ponderata Average (7 giorni)</p>
              <p class="text-2xl font-bold text-green-900">
                {{ metric.weighted_averages.weighted_average?.toFixed(2) || 'N/A' }}
              </p>
            </div>
            <div class="bg-orange-50 border border-orange-200 rounded-lg p-4">
              <p class="text-sm text-orange-600 font-medium">Media Ponderata Max (7 giorni)</p>
              <p class="text-2xl font-bold text-orange-900">
                {{ metric.weighted_averages.weighted_max?.toFixed(2) || 'N/A' }}
              </p>
            </div>
          </div>

          <!-- Tabella ultimi 10 giorni -->
          <div class="bg-white rounded-lg shadow overflow-x-auto">
            <table class="min-w-full divide-y divide-gray-200">
              <thead class="bg-gray-100">
                <tr>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Data</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Min</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Average</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Max</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Sample Size</th>
                </tr>
              </thead>
              <tbody class="bg-white divide-y divide-gray-200">
                <tr v-for="day in metric.data_points" :key="day.date" class="hover:bg-gray-50">
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ day.date }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-600">{{ day.min.toFixed(2) }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{{ day.average.toFixed(2) }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-600">{{ day.max.toFixed(2) }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ day.sample_size }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const route = useRoute()
const { getStation } = useApi()

const { data: station, pending, error } = await useAsyncData(
  `station-${route.params.id}`,
  () => getStation(route.params.id)
)

// Mostra TUTTE le metriche (inquinanti + meteo)
const pollutantMetrics = computed(() => {
  return station.value?.metrics || []
})
</script>