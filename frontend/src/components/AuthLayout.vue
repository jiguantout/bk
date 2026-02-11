<script setup lang="ts">
defineProps<{
  title: string
}>()
</script>

<template>
  <div class="auth-page">
    <div class="auth-bg" />
    <div class="auth-content">
      <el-card class="auth-card" shadow="always">
        <div class="auth-header">
          <h1 class="auth-title">{{ title }}</h1>
          <p class="auth-subtitle">欢迎来到博客系统</p>
        </div>
        <div class="auth-body">
          <slot />
        </div>
      </el-card>
    </div>
  </div>
</template>

<style scoped>
.auth-layout {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f5f5;
  padding: 16px;
}

.auth-card {
  width: 100%;
  max-width: 400px;
  background: #ffffff;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
}

label {
  display: block;
  margin-bottom: 4px;
  font-size: 14px;
  color: #555;
}

input {
  width: 100%;
  padding: 8px 10px;
  border-radius: 6px;
  border: 1px solid #ddd;
  margin-bottom: 12px;
  font-size: 14px;
}

button {
  width: 100%;
  padding: 10px 0;
  border-radius: 6px;
  border: none;
  background: #42b883;
  color: #fff;
  font-size: 15px;
  cursor: pointer;
}

button:hover {
  background: #35986a;
}

.link-row {
  margin-top: 12px;
  font-size: 14px;
  text-align: center;
}

.link-row a {
  color: #42b883;
}

.error {
  color: #e03131;
  font-size: 13px;
  margin-top: 4px;
}

.success {
  color: #2b8a3e;
  font-size: 13px;
  margin-top: 4px;
}
</style>

