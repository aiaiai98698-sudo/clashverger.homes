<script setup lang="ts">
import { computed } from 'vue';
import { evidence, statusLabelZh } from '../../../../data/site-data';

const props = defineProps<{
  brandId?: string;
  limit?: number;
}>();

const items = computed(() => {
  const list = props.brandId ? evidence.filter((e) => e.brandId === props.brandId) : evidence;
  return props.limit ? list.slice(0, props.limit) : list;
});
</script>

<template>
  <section class="ev-wrap" aria-label="原始测试截图证据展示">
    <div v-if="items.length === 0" class="wb-card">
      <p style="margin: 0; color: var(--text-secondary);">该品牌当前暂无原始测速或解锁截图文件（已记录为未实测，不生成模拟测速图）。</p>
    </div>
    <div v-else class="wb-grid-2">
      <figure v-for="item in items" :key="item.evidenceId" class="wb-card ev-card">
        <div class="ev-head">
          <strong>{{ item.brandName }}</strong>
          <span class="wb-badge wb-badge-primary">{{ statusLabelZh[item.dataStatus] || item.dataStatus }}</span>
        </div>
        <div class="ev-meta tabular-nums">
          <span>采集日期：{{ item.dateDisplay }}</span>
          <span>协议：{{ item.protocolDisplayed }}</span>
          <span>工具：{{ item.toolFamily }}</span>
        </div>
        <div class="ev-img-box">
          <img
            :src="item.publicPath"
            :alt="item.alt"
            :width="item.width"
            :height="item.height"
            loading="lazy"
            decoding="async"
          />
        </div>
        <figcaption class="ev-cap">{{ item.caption }}</figcaption>
        <p v-if="item.reviewNote" class="ev-review-note">复核备注：{{ item.reviewNote }}</p>
      </figure>
    </div>
  </section>
</template>

<style scoped>
.ev-card {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.ev-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.ev-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  font-size: 12px;
  color: var(--text-secondary);
}
.ev-img-box {
  border: 1px solid var(--border-color);
  border-radius: 6px;
  overflow: hidden;
  background: #F8FAFC;
}
.ev-img-box img {
  display: block;
  width: 100%;
  height: auto;
}
.ev-cap {
  font-size: 12.5px;
  color: var(--text-secondary);
  line-height: 1.5;
}
.ev-review-note {
  margin: 0;
  font-size: 12px;
  color: var(--accent-amber);
}
</style>
