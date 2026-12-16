import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import HomeVolumes from './components/HomeVolumes.vue'
import TensorContractionLab from '../../../experiments/interactive/TensorContractionLab.vue'
import 'katex/dist/katex.min.css'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('HomeVolumes', HomeVolumes)
    app.component('TensorContractionLab', TensorContractionLab)
  },
} satisfies Theme
