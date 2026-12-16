<script setup lang="ts">
import { computed, ref } from 'vue';
import { shortDramaTools } from '../../../../data/site-data';

const selectedRole = ref('all');
const query = ref('');

const roles = computed(() => Array.from(new Set(shortDramaTools.map((t) => t.category))));

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase();
  return shortDramaTools.filter((t) => {
    if (selectedRole.value !== 'all' && t.category !== selectedRole.value) return false;
    if (q) {
      const hay = `${t.name} ${t.productType} ${t.category} ${t.corePositioning}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
});
</script>

<template>
  <section class="wb-card" aria-label="40款AI短剧与AI漫剧工具数据库">
    <div class="sdx-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">AI短剧与AI漫剧制作工具数据库（{{ shortDramaTools.length }}份去重映射）</h2>
        <p class="sdx-sub">覆盖 6 类制作工序；已与通用 AI 库复用 18 个主实体、与免费资源库复用 1 个主实体，严格区分创作平台与底层生成模型（如即梦AI vs Seedance、Google Flow vs Veo）。</p>
      </div>
      <span class="wb-badge wb-badge-primary tabular-nums">{{ filtered.length }} / {{ shortDramaTools.length }}</span>
    </div>

    <div class="sdx-controls">
      <select v-model="selectedRole" class="wb-select" aria-label="按制作环节筛选">
        <option value="all">全部 6 大制作环节</option>
        <option v-for="r in roles" :key="r" :value="r">{{ r }}</option>
      </select>
      <input v-model="query" type="search" class="wb-input" placeholder="搜索工具或模型（如：即梦、Seedance、Vidu、ComfyUI）" />
    </div>

    <div class="wb-grid-3">
      <article v-for="t in filtered" :key="t.toolId" class="sdx-card">
        <div class="sdx-top">
          <strong>{{ t.name }}</strong>
          <span class="wb-badge">{{ t.productType || t.category }}</span>
        </div>
        <div class="sdx-cat">
          环节：{{ t.category }}
          <span v-if="t.existingAiEntityId" class="wb-badge wb-badge-primary" style="margin-left: 4px;">复用AI主实体</span>
        </div>
        <p class="sdx-pos">{{ t.corePositioning }}</p>
        <div class="sdx-limit">限制：{{ t.limitations }}</div>
        <div class="sdx-foot">
          <a :href="t.officialUrl" target="_blank" rel="noopener noreferrer">官方/研究入口</a>
          <span>{{ t.testStatus === 'not_tested' ? '尚未独立实测' : t.testStatus }}</span>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.sdx-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 12px;
}
.sdx-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.sdx-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}
.sdx-card {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.sdx-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.sdx-cat, .sdx-limit {
  font-size: 12px;
  color: var(--text-secondary);
}
.sdx-pos {
  margin: 0;
  font-size: 13px;
}
.sdx-foot {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 6px;
  border-top: 1px solid var(--border-color);
  font-size: 12px;
  color: var(--text-secondary);
}
</style>
