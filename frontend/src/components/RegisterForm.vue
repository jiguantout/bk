<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import AuthLayout from './AuthLayout.vue'

const router = useRouter()
const username = ref('')
const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('') // 通用错误
const usernameError = ref('')
const emailError = ref('')
const message = ref('')

// 密码规则：至少 6 位，只能包含数字或字母
const passwordPattern = /^[A-Za-z0-9]{6,}$/

const onSubmit = async () => {
  if (!username.value || !email.value || !password.value) {
    error.value = '请完整填写用户名、邮箱和密码'
    return
  }

  if (!passwordPattern.test(password.value)) {
    error.value = '密码需至少 6 位且仅包含数字或字母'
    return
  }
  error.value = ''
  usernameError.value = ''
  emailError.value = ''
  message.value = ''
  loading.value = true
  try {
    await api.post('/auth/register', {
      username: username.value,
      email: email.value,
      password: password.value,
    })
    message.value = '注册成功，正在跳转到登录页...'
    setTimeout(() => router.push('/login'), 800)
  } catch (e: any) {
    const detail = e?.response?.data?.detail
    if (detail === '用户名已存在') {
      usernameError.value = detail
    } else if (detail === '邮箱已注册') {
      emailError.value = detail
    } else if (typeof detail === 'string') {
      error.value = detail
    } else {
      error.value = '注册失败'
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <AuthLayout title="注册">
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
        <p v-if="usernameError" class="error">{{ usernameError }}</p>
      </el-form-item>

      <el-form-item label="邮箱">
        <el-input
          v-model="email"
          type="email"
          autocomplete="email"
          placeholder="请输入邮箱"
        />
        <p v-if="emailError" class="error">{{ emailError }}</p>
      </el-form-item>

      <el-form-item label="密码">
        <el-input
          v-model="password"
          type="password"
          show-password
          autocomplete="new-password"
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
          注册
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

      <el-form-item v-if="message">
        <el-alert
          :title="message"
          type="success"
          show-icon
          :closable="false"
        />
      </el-form-item>

      <div class="link-row">
        已有账号？
        <router-link to="/login">去登录</router-link>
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

.error {
  color: #e03131;
  font-size: 13px;
  margin: 4px 0 0;
}
</style>