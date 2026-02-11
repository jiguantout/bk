/**
 * 多页示例：用 localStorage 模拟用户与登录状态（仅前端演示）
 */
const STORAGE_USERS = 'mpa_demo_users';
const STORAGE_CURRENT = 'mpa_demo_current_user';

function getUsers() {
  try {
    const raw = localStorage.getItem(STORAGE_USERS);
    return raw ? JSON.parse(raw) : [];
  } catch {
    return [];
  }
}

function saveUsers(users) {
  localStorage.setItem(STORAGE_USERS, JSON.stringify(users));
}

function getCurrentUser() {
  try {
    const raw = localStorage.getItem(STORAGE_CURRENT);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

function setCurrentUser(user) {
  if (user) {
    localStorage.setItem(STORAGE_CURRENT, JSON.stringify(user));
  } else {
    localStorage.removeItem(STORAGE_CURRENT);
  }
}

/** 注册：用户名与邮箱不能重复 */
function register(username, email, password) {
  const users = getUsers();
  if (users.some(u => u.username === username)) {
    return { ok: false, message: '用户名已存在' };
  }
  if (users.some(u => u.email === email)) {
    return { ok: false, message: '邮箱已注册' };
  }
  users.push({ username, email, password });
  saveUsers(users);
  return { ok: true };
}

/** 登录：校验用户名和密码 */
function login(username, password) {
  const users = getUsers();
  const user = users.find(u => u.username === username && u.password === password);
  if (!user) {
    return { ok: false, message: '用户名或密码错误' };
  }
  setCurrentUser({ username: user.username, email: user.email });
  return { ok: true, user: { username: user.username, email: user.email } };
}

/** 退出登录 */
function logout() {
  setCurrentUser(null);
}

/** 是否已登录 */
function isLoggedIn() {
  return !!getCurrentUser();
}
