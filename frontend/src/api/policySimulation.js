export const usePolicySimulation = async (payload) => {
  const response = await this.$api.post('/policy-simulation', payload)
  return response.data
}
