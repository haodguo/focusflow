export default defineNuxtRouteMiddleware((to, _from) => {
  const token = localStorage.getItem('token')

  // 不需要认证的页面
  const publicPages = ['/', '/login', '/register']
  const isPublicPage = publicPages.includes(to.path)

  if (!token && !isPublicPage) {
    // 未登录且访问受保护页面，跳转到登录页
    return navigateTo('/login')
  }

  if (token && (to.path === '/login' || to.path === '/register')) {
    // 已登录但访问登录/注册页，跳转到仪表盘
    return navigateTo('/dashboard')
  }
})
