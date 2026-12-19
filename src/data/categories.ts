export interface Category {
  slug: string
  name: string
  description: string
}

// 全站文章分类：页面导航、文章 frontmatter 与 /categories 共用这一份。
// 新增分类时同时更新：这里的数组、文章里的 category 字段。
export const categories: Category[] = [
  {
    slug: 'basics-tools',
    name: '基础与工具',
    description: 'ROS 2 通信与工具链、Launch、Linux / Git / Docker，以及工程协作中的基本功。'
  },
  {
    slug: 'modeling-simulation',
    name: '建模与仿真',
    description: 'URDF / Xacro 建模、Gazebo 与 ros2_control，先在仿真里把机器人搭起来、跑起来。'
  },
  {
    slug: 'perception-hardware',
    name: '感知与硬件',
    description: '控制板、舵机、IMU 等硬件，以及 OpenCV 图像处理与视觉算法。'
  },
  {
    slug: 'localization-navigation',
    name: '定位与导航',
    description: '坐标系与 TF、里程计、SLAM、Nav2 路径规划与避障。'
  },
  {
    slug: 'motion-control',
    name: '运动规划与控制',
    description: '正逆运动学、轨迹规划、MoveIt 2 与机械臂控制。'
  },
  {
    slug: 'embodied-ai',
    name: '具身智能',
    description: 'VLA、模仿学习、强化学习、多模态与世界模型。'
  }
]

export const categoryByName = new Map(categories.map((category) => [category.name, category]))
export const categoryBySlug = new Map(categories.map((category) => [category.slug, category]))
