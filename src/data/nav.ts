export type NavItem = { href: string; label: string }

// 全站导航：顶栏、页脚共用同一份数据
export const navItems: NavItem[] = [
  { href: '/', label: '首页' },
  { href: '/archive', label: '文章' },
  { href: '/projects', label: '项目' },
  { href: '/categories', label: '分类' },
  { href: '/about', label: '关于' }
]
