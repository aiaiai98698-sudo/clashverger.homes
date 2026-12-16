<script setup lang="ts">
import { computed, ref } from 'vue';
import { freeResources } from '../../../../data/site-data';

const selectedCat = ref('all');
const query = ref('');

const categories = computed(() => Array.from(new Set(freeResources.map((r) => r.category))));

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase();
  return freeResources.filter((r) => {
    if (selectedCat.value !== 'all' && r.category !== selectedCat.value) return false;
    if (q) {
      const hay = `${r.name} ${r.provider} ${r.category} ${r.answerFirst}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
});
</script>

<template>
  <section class="wb-card" aria-label="48份免费资源分享目录">
    <div class="fr-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">合法免费资源与开源软件目录（{{ freeResources.length }}份）</h2>
        <p class="fr-sub">严禁盗版、破解或来历不明免费节点；明确区分开源许可、免费公共服务与免费基础额度边界。</p>
      </div>
      <span class="wb-badge wb-badge-primary tabular-nums">{{ filtered.length }} / {{ freeResources.length }}</span>
    </div>
    <div class="fr-controls">
      <select v-model="selectedCat" class="wb-select" aria-label="按资源分类筛选">
        <option value="all">全部 8 大分类</option>
        <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
      </select>
      <input v-model="query" type="search" class="wb-input" placeholder="搜索资源名称（如：Cloudflare、VitePress、7-Zip）" />
    </div>
    <div class="wb-grid-3">
      <article v-for="r in filtered" :key="r.resourceId" class="fr-card">
        <div class="fr-top">
          <strong>{{ r.name }}</strong>
          <span class="wb-badge">{{ r.freeType }}</span>
        </div>
        <div class="fr-meta">{{ r.category }} · {{ r.provider }} · {{ r.platform }}</div>
        <p class="fr-desc">{{ r.answerFirst }}</p>
        <div class="fr-limit">使用限制：{{ r.limitations }}</div>
        <div class="fr-foot">
          <a :href="r.officialUrl" target="_blank" rel="noopener noreferrer">官方合法入口</a>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.fr-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 12px;
}
.fr-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.fr-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}
.fr-card {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.fr-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.fr-meta, .fr-limit {
  font-size: 12px;
  color: var(--text-secondary);
}
.fr-desc {
  margin: 0;
  font-size: 13px;
}
.fr-foot {
  padding-top: 6px;
  border-top: 1px solid var(--border-color);
  font-size: 12.5px;
}
</style>
