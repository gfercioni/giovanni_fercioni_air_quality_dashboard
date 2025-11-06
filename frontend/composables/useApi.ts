// export const useApi = () => {
//   const config = useRuntimeConfig()
//   const baseURL = config.public.apiBase

//   const getStations = async () => {
//     const { data, error } = await useFetch(`${baseURL}/stations`)
//     if (error.value) throw error.value
//     return data.value
//   }

//   const getStation = async (id: string) => {
//     const { data, error } = await useFetch(`${baseURL}/stations/${id}`)
//     if (error.value) throw error.value
//     return data.value
//   }

//   return {
//     getStations,
//     getStation
//   }
// }

export const useApi = () => {
  const config = useRuntimeConfig()
  const baseURL = config.public.apiBase

  const getStations = async () => {
    const { data, error } = await useFetch(`${baseURL}/stations`)
    if (error.value) throw error.value
    return data.value
  }

  const getStation = async (id: string) => {
    // recupera la lista
    const stations = await getStations()
    const stationInfo = stations.stations.find(s => s.id === id)
    
    // FETCH delle metriche
    const { data, error } = await useFetch(`${baseURL}/stations/${id}`)
    if (error.value) throw error.value
    
    // DATI
    return {
      ...data.value,
      name: stationInfo?.name || 'Stazione',
      site: stationInfo?.site,
      address: stationInfo?.address
    }
  }

  return {
    getStations,
    getStation
  }
}