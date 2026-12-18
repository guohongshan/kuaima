<script setup lang="ts">
import { ref } from 'vue'
import zhCn from 'element-plus/es/locale/lang/zh-cn'

const pingResult = ref('尚未请求')

const fetchPing = async () => {
  pingResult.value = '请求中...'
  try {
    const res = await fetch('/api/admin/ping')
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const data = await res.json()
    pingResult.value = JSON.stringify(data)
  } catch (err) {
    pingResult.value = `请求失败：${err instanceof Error ? err.message : String(err)}`
  }
}
</script>

<template>
  <el-config-provider :locale="zhCn">
    <el-card class="welcome-card" header="快马打车撮合系统 · kuaima 中台">
      <p>Vite + Vue 3 + TypeScript + Element Plus</p>
      <p>后端 /ping：{{ pingResult }}</p>
      <el-button type="primary" @click="fetchPing">请求一次</el-button>
    </el-card>
  </el-config-provider>
</template>

<style scoped>
.welcome-card {
  max-width: 420px;
  margin: 80px auto;
}
</style>
