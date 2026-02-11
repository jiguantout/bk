<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import AuthLayout from './AuthLayout.vue'

const router = useRouter()
const username = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

const onSubmit = async () => {
  if (!username.value || !password.value) {
    error.value = '请输入用户名和密码'
    return
  }
  error.value = ''
  loading.value = true
  try {
    const form = new FormData()
    form.append('username', username.value)
    form.append('password', password.value)

    const { data } = await api.post('/auth/login', form)
    localStorage.setItem('token', data.access_token)
    router.push('/')
  } catch (e: any) {
    error.value = e?.response?.data?.detail || '登录失败'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <AuthLayout title="登录">
    <el-form
      class="auth-form"
      label-position="top"
      @submit.prevent="onSubmit"
    >
      <el-form-item label="用户名">
        <el-input
          v-model="username"
          autocomplete="username"
          placeholder="请输入用户名"
        />
      </el-form-item>

      <el-form-item label="密码">
        <el-input
          v-model="password"
          type="password"
          show-password
          autocomplete="current-password"
          placeholder="请输入密码"
        />
      </el-form-item>

      <el-form-item>
        <el-button
          type="primary"
          class="submit-btn"
          :loading="loading"
          native-type="submit"
          block
        >
          登录
        </el-button>
      </el-form-item>

      <el-form-item v-if="error">
        <el-alert
          :title="error"
          type="error"
          show-icon
          :closable="false"
        />
      </el-form-item>

      <div class="link-row">
        还没有账号？
        <router-link to="/register">去注册</router-link>
      </div>
    </el-form>
  </AuthLayout>
</template>

<style scoped>
.auth-form {
  margin-top: 4px;
}

.submit-btn {
  width: 100%;
}
</style>