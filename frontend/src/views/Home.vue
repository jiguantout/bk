<template>
  <el-container class="home-page">
    <el-header class="home-header" height="72px">
      <div class="header-left">
        <span class="logo-dot" />
        <span class="logo-text">博客系统</span>
      </div>
      <div class="header-right">
        <router-link to="/login">
          <el-button text>登录</el-button>
        </router-link>
        <router-link to="/register">
          <el-button type="primary">注册</el-button>
        </router-link>
      </div>
    </el-header>

    <el-main class="home-main">
      <div class="hero">
        <h1 class="hero-title">简洁优雅的个人博客</h1>
        <p class="hero-subtitle">
          使用 Vue 3 + Element Plus 搭建的现代博客系统，后面这里会显示你的文章列表。
        </p>

        <div class="hero-actions">
          <router-link to="/register">
            <el-button type="primary" size="large">开始使用</el-button>
          </router-link>
          <router-link to="/login">
            <el-button size="large">已有账号，去登录</el-button>
          </router-link>
        </div>
      </div>
    </el-main>
  </el-container>
</template>

<style scoped>
.home-page {
  min-height: 100vh;
  background: radial-gradient(circle at top left, #42b88322, transparent 55%),
    radial-gradient(circle at bottom right, #409eff22, transparent 55%),
    #f5f7fa;
}

.home-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 40px;
  backdrop-filter: blur(18px);
  background-color: #ffffffdd;
  box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo-dot {
  width: 24px;
  height: 24px;
  border-radius: 999px;
  background: linear-gradient(135deg, #42b883, #409eff);
  box-shadow: 0 0 18px rgba(64, 158, 255, 0.6);
}

.logo-text {
  font-size: 18px;
  font-weight: 600;
  color: #111827;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.home-main {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px 24px;
}

.hero {
  max-width: 720px;
  text-align: center;
}

.hero-title {
  font-size: 36px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 14px;
}

.hero-subtitle {
  font-size: 16px;
  color: #6b7280;
  line-height: 1.6;
  margin-bottom: 28px;
}

.hero-actions {
  display: flex;
  justify-content: center;
  gap: 16px;
  flex-wrap: wrap;
}
</style>