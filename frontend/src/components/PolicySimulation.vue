<template>
  <div class="policy-simulation">
    <h2>정책 시뮬레이션</h2>
    <form @submit.prevent="runSimulation">
      <label>
        정책 이름:
        <input v-model="policyName" required />
      </label>
      <label>
        예산 (만원):
        <input type="number" v-model.number="budget" required />
      </label>
      <label>
        대상 지역:
        <input v-model="region" required />
      </label>
      <button type="submit">시뮬레이션 실행</button>
    </form>
    <div v-if="loading">시뮬레이션 중…</div>
    <div v-else-if="result">
      <h3>시뮬레이션 결과</h3>
      <p>예상 농산물 생산량 증가: {{ result.productionIncrease }}%</p>
      <p>예상 수익 증가: {{ result.revenueIncrease }}%</p>
      <p>예상 환경 영향: {{ result.environmentImpact }}%</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { usePolicySimulation } from '../api/policySimulation'

const policyName = ref('')
const budget = ref(0)
const region = ref('')
const loading = ref(false)
const result = ref(null)

const runSimulation = async () => {
  loading.value = true
  result.value = null
  try {
    const res = await usePolicySimulation({
      name: policyName.value,
      budget: budget.value,
      region: region.value,
    })
    result.value = res
  } catch (e) {
    console.error(e)
    alert('시뮬레이션 실패')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.policy-simulation {
  margin-top: 20px;
}
.policy-simulation form {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.policy-simulation label {
  margin-bottom: 10px;
}
</style>