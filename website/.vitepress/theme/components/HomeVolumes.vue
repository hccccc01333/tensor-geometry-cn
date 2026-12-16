<script setup lang="ts">
import { computed } from 'vue'
import { withBase } from 'vitepress'
import catalog from '../../../catalog.json'

const volumes = computed(() => catalog.volumes)
const sampleCount = computed(() =>
  volumes.value.reduce(
    (sum, volume) => sum + volume.chapters.filter((chapter) => chapter.status === 'sample').length,
    0,
  ),
)
const draftCount = computed(() =>
  volumes.value.reduce(
    (sum, volume) => sum + volume.chapters.filter((chapter) => chapter.status === 'draft').length,
    0,
  ),
)
const chapterCount = computed(() =>
  volumes.value.reduce((sum, volume) => sum + volume.chapters.length, 0),
)

function volumeDrafts(chapters: { status: string }[]) {
  return chapters.filter((chapter) => chapter.status === 'draft').length
}
</script>

<template>
  <section class="home-volumes" aria-labelledby="volumes-title">
    <div class="home-volumes__head">
      <p class="home-volumes__kicker">Curriculum · 六卷主线</p>
      <h2 id="volumes-title">一套教材，六个相互咬合的层次</h2>
      <p>
        从张量代数出发，经过欧氏张量几何、算术张量几何、阿代尔比较与同时比较，
        最后抵达复杂性、丢番图几何与解析数论的应用。当前共规划 {{ volumes.length }} 卷
        {{ chapterCount }} 章：{{ sampleCount }} 章样章，{{ draftCount }} 章初稿。
      </p>
    </div>

    <div class="home-volumes__grid">
      <a
        v-for="volume in volumes"
        :key="volume.number"
        class="volume-card"
        :href="withBase(`/${volume.dir}/`)"
      >
        <div class="volume-card__top">
          <span class="volume-card__number">Vol. {{ volume.number }}</span>
          <span class="volume-card__count">{{ volume.chapters.length }} 章</span>
        </div>
        <h3>{{ volume.title }}</h3>
        <p class="volume-card__english">{{ volume.english }}</p>
        <p class="volume-card__goal">{{ volume.goal }}</p>
        <div class="volume-card__samples">
          <span
            v-for="chapter in volume.chapters.filter((item) => item.status === 'sample')"
            :key="chapter.slug"
            class="sample-chip"
          >
            样章 · {{ chapter.title }}
          </span>
          <span v-if="volumeDrafts(volume.chapters) > 0" class="planned-chip">
            {{ volumeDrafts(volume.chapters) }} 章初稿
          </span>
        </div>
        <span class="volume-card__link">进入第 {{ volume.number }} 卷 <span aria-hidden="true">→</span></span>
      </a>
    </div>
  </section>
</template>

<style scoped>
.home-volumes {
  max-width: 1152px;
  margin: 0 auto;
  padding: 2rem 24px 4rem;
}

.home-volumes__head {
  max-width: 760px;
  margin-bottom: 1.75rem;
}

.home-volumes__kicker {
  margin: 0 0 0.5rem;
  color: var(--vp-c-brand-1);
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

.home-volumes__head h2 {
  margin: 0;
  border: 0;
  font-size: clamp(1.5rem, 2.8vw, 2rem);
  line-height: 1.3;
}

.home-volumes__head p:last-child {
  margin: 0.75rem 0 0;
  color: var(--vp-c-text-2);
  line-height: 1.8;
}

.home-volumes__grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
}

.volume-card {
  display: flex;
  flex-direction: column;
  min-height: 17rem;
  padding: 1.15rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 0.8rem;
  background:
    linear-gradient(145deg, color-mix(in srgb, var(--vp-c-brand-1) 5%, transparent), transparent 55%),
    var(--vp-c-bg-soft);
  color: inherit;
  text-decoration: none;
  transition:
    transform 0.18s ease,
    border-color 0.18s ease,
    box-shadow 0.18s ease;
}

.volume-card:hover {
  border-color: color-mix(in srgb, var(--vp-c-brand-1) 55%, var(--vp-c-divider));
  box-shadow: 0 0.75rem 1.8rem rgb(15 23 42 / 0.1);
  transform: translateY(-2px);
}

.volume-card__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: var(--vp-c-text-3);
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}

.volume-card__number {
  color: var(--vp-c-brand-1);
}

.volume-card h3 {
  margin: 0.7rem 0 0.2rem;
  font-size: 1.25rem;
  line-height: 1.35;
}

.volume-card__english {
  margin: 0;
  color: var(--vp-c-text-3);
  font-size: 0.76rem;
  line-height: 1.5;
}

.volume-card__goal {
  flex: 1;
  margin: 0.7rem 0 0.8rem;
  color: var(--vp-c-text-2);
  font-size: 0.84rem;
  line-height: 1.72;
}

.volume-card__samples {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  margin-bottom: 0.85rem;
}

.sample-chip,
.planned-chip {
  padding: 0.15rem 0.45rem;
  border-radius: 999px;
  font-size: 0.68rem;
  line-height: 1.5;
}

.sample-chip {
  background: color-mix(in srgb, #10b981 15%, transparent);
  color: #059669;
}

.planned-chip {
  background: var(--vp-c-default-soft);
  color: var(--vp-c-text-3);
}

.dark .sample-chip {
  color: #6ee7b7;
}

.volume-card__link {
  color: var(--vp-c-brand-1);
  font-size: 0.8rem;
  font-weight: 650;
}

@media (max-width: 960px) {
  .home-volumes__grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 640px) {
  .home-volumes {
    padding-inline: 20px;
  }

  .home-volumes__grid {
    grid-template-columns: 1fr;
  }
}
</style>
