<script setup lang="ts">
import { computed, ref } from 'vue';
import { aiTools } from '../../../../data/site-data';

const selectedCat = ref('all');
const query = ref('');

const categories = computed(() => Array.from(new Set(aiTools.map((t) => t.category))));

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase();
  return aiTools.filter((t) => {
    if (selectedCat.value !== 'all' && t.category !== selectedCat.value) return false;
    if (q) {
      const hay = `${t.name} ${t.provider} ${t.category} ${t.answerFirst}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
});
</script>

<template>
  <section class="wb-card" aria-label="45款AI工具档案库">
    <div class="ai-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">AI 工具应用与使用条件档案库（{{ aiTools.length }}款）</h2>
        <p class="ai-sub">区分对话订阅、编程代理、图像与视频模型及本地工具；所有平台账户与地区资格须按官方条款核对，不与机场购买强制绑定。</p>
      </div>
      <span class="wb-badge wb-badge-primary tabular-nums">{{ filtered.length }} / {{ aiTools.length }}</span>
    </div>
    <div class="ai-controls">
      <select v-model="selectedCat" class="wb-select" aria-label="按AI分类筛选">
        <option value="all">全部分类 (8类)</option>
        <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
      </select>
      <input v-model="query" type="search" class="wb-input" placeholder="搜索工具名称或提供方（如：ChatGPT、Claude、Ollama）" />
    </div>
    <div class="wb-grid-3">
      <article v-for="t in filtered" :key="t.toolId" class="ai-card">
        <div class="ai-card-top">
          <strong>{{ t.name }}</strong>
          <span class="wb-badge" :class="t.sourceStatus === 'historical' ? 'wb-badge-amber' : ''">{{ t.category }}</span>
        </div>
        <div class="ai-provider">提供方：{{ t.provider }} · {{ t.statusRaw }}</div>
        <p class="ai-desc">{{ t.answerFirst }}</p>
        <div class="ai-limit">限制：{{ t.limitations }}</div>
        <div class="ai-foot">
          <a :href="t.officialUrl" target="_blank" rel="noopener noreferrer">官方入口</a>
          <span v-if="t.compareWith" class="ai-cmp">对比：{{ t.compareWith }}</span>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.ai-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 12px;
}
.ai-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.ai-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}
.ai-card {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.ai-card-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.ai-provider, .ai-limit, .ai-cmp {
  font-size: 12px;
  color: var(--text-secondary);
}
.ai-desc {
  margin: 0;
  font-size: 13px;
}
.ai-foot {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
  padding-top: 6px;
  border-top: 1px solid var(--border-color);
  font-size: 12.5px;
}
</style>
