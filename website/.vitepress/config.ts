import { defineConfig } from 'vitepress'
import markdownItKatex from '@traptitech/markdown-it-katex'
import catalog from '../catalog.json'

const repo = 'https://github.com/hccccc01333/tensor-geometry-cn'
const chapters = ['一', '二', '三', '四', '五', '六']

function chapterPath(volumeDir: string, chapterNumber: number, slug: string) {
  return `/${volumeDir}/${String(chapterNumber).padStart(2, '0')}-${slug}`
}

const volumeSidebar = catalog.volumes.map((volume) => ({
  text: `第${chapters[volume.number - 1]}卷 · ${volume.title}`,
  collapsed: volume.number !== 1,
  items: [
    { text: '卷首导读', link: `/${volume.dir}/` },
    ...volume.chapters.map((chapter) => ({
      text: `第 ${chapter.number} 章 ${chapter.title}${chapter.status === 'sample' ? ' · 样章' : ''}`,
      link: chapterPath(volume.dir, chapter.number, chapter.slug),
    })),
  ],
}))

export default defineConfig({
  title: '张量几何：从入门到前沿',
  titleTemplate: ':title · 张量几何中文教材',
  description:
    '面向 OpenAI 张量几何研究体系的中文交互式开源教材：VitePress + KaTeX + 交互实验 + Python + Lean 4。',
  lang: 'zh-CN',
  srcDir: '../textbook',
  base: '/tensor-geometry-cn/',
  cleanUrls: false,
  lastUpdated: true,
  ignoreDeadLinks: false,
  head: [
    ['meta', { name: 'theme-color', content: '#2457d6' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: '张量几何：从入门到前沿' }],
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/tensor-geometry-cn/logo.svg' }],
  ],
  markdown: {
    lineNumbers: true,
    config(md) {
      md.use(markdownItKatex, {
        throwOnError: false,
        errorColor: '#cc0000',
      })
    },
    container: {
      tipLabel: '提示',
      warningLabel: '注意',
      dangerLabel: '危险',
      infoLabel: '信息',
      detailsLabel: '展开查看',
    },
  },
  vite: {
    server: {
      fs: {
        allow: ['..'],
      },
    },
  },
  themeConfig: {
    logo: '/logo.svg',
    siteTitle: '张量几何 · 中文教材',
    nav: [
      { text: '首页', link: '/' },
      { text: '教材', link: '/00-introduction/', activeMatch: '^/(00-introduction|0[1-6]-)' },
      { text: '样章', link: '/01-tensor-spectrum/01-what-is-a-tensor' },
      { text: '实验', link: '/experiments/' },
      { text: '资料体系', link: '/sources/' },
      { text: '参与', link: '/contributing' },
    ],
    sidebar: [
      {
        text: '开始',
        items: [
          { text: '教材首页', link: '/' },
          { text: '使用说明', link: '/00-introduction/' },
          { text: '教材总目录', link: '/00-introduction/curriculum' },
          { text: '编写规范', link: '/00-introduction/writing-guide' },
          { text: '资料与许可', link: '/00-introduction/sources-and-licenses' },
        ],
      },
      ...volumeSidebar,
      {
        text: '配套',
        collapsed: false,
        items: [
          { text: '实验总览', link: '/experiments/' },
          { text: '资料体系', link: '/sources/' },
          { text: '术语库', link: '/glossary/' },
          { text: '习题', link: '/exercises/' },
          { text: '勘误', link: '/errata/' },
          { text: '参与贡献', link: '/contributing' },
        ],
      },
    ],
    outline: {
      level: [2, 3],
      label: '本页目录',
    },
    docFooter: {
      prev: '上一页',
      next: '下一页',
    },
    editLink: {
      pattern: `${repo}/edit/main/textbook/:path`,
      text: '在 GitHub 上编辑此页',
    },
    lastUpdated: {
      text: '最后更新',
      formatOptions: {
        dateStyle: 'medium',
        timeStyle: 'short',
      },
    },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '搜索教材',
            buttonAriaLabel: '搜索教材',
          },
          modal: {
            noResultsText: '没有找到相关内容',
            resetButtonTitle: '清空搜索',
            footer: {
              selectText: '选择',
              navigateText: '切换',
              closeText: '关闭',
            },
          },
        },
      },
    },
    socialLinks: [{ icon: 'github', link: repo }],
    footer: {
      message:
        '文字内容 CC BY 4.0 · 代码 MIT · 编写阶段：公开设计稿与样章，不构成对任何研究预印本结论的独立验证。',
      copyright: `Copyright © 2026 tensor-geometry-cn contributors`,
    },
    notFound: {
      title: '页面不存在',
      quote: '这一章还没有写入，或者链接需要更新。',
      linkText: '回到教材目录',
      link: '/00-introduction/curriculum',
    },
  },
})
