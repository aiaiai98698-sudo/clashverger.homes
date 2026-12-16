<script setup lang="ts">
import { computed, ref } from 'vue';
import { brands, clients, getCompatibility, statusLabelZh } from '../../../../data/site-data';

const selectedBrandId = ref('guangsuyun');
const selectedClientId = ref('clash-verge-rev');

const brand = computed(() => brands.find((b) => b.brandId === selectedBrandId.value));
const client = computed(() => clients.find((c) => c.clientId === selectedClientId.value));
const record = computed(() => getCompatibility(selectedBrandId.value, selectedClientId.value));

const statusClass = computed(() => {
  const s = record.value?.status;
  if (s === 'verified_supported' || s === 'vendor_reported') return 'wb-badge-primary';
  if (s === 'conditional' || s === 'conflict') return 'wb-badge-amber';
  if (s === 'not_supported') return 'wb-badge-red';
  return '';
});
</script>

<template>
  <section class="wb-card" aria-label="订阅兼容性查询工具">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">订阅兼容性查询（无需提供订阅链接或凭据）</h2>
    <p class="sc-note">选择服务品牌与目标客户端后，显示已知兼容性结论、限制条件与证据来源；未知状态不代表不支持，亦不代表必然兼容。</p>

    <div class="wb-grid-2 sc-controls">
      <div class="sc-field">
        <label for="sc-brand">选择机场品牌 (34家)</label>
        <select id="sc-brand" v-model="selectedBrandId" class="wb-select">
          <option v-for="b in brands" :key="b.brandId" :value="b.brandId">
            {{ String(b.displayOrder).padStart(2, '0') }}. {{ b.name }} ({{ b.tierLabel }})
          </option>
        </select>
      </div>
      <div class="sc-field">
        <label for="sc-client">选择代理客户端 (28款)</label>
        <select id="sc-client" v-model="selectedClientId" class="wb-select">
          <option v-for="c in clients" :key="c.clientId" :value="c.clientId">
            {{ c.name }} ({{ c.platforms.join('/') }})
          </option>
        </select>
      </div>
    </div>

    <div v-if="brand && client && record" class="sc-result">
      <div class="sc-result-head">
        <strong>{{ brand.name }} × {{ client.name }}</strong>
        <span class="wb-badge" :class="statusClass">
          {{ statusLabelZh[record.status] || record.status }}
        </span>
      </div>
      <p class="sc-detail">{{ record.note }}</p>
      <div class="wb-grid-2 sc-subgrid">
        <div class="sc-box">
          <div class="sc-box-title">品牌客户端资料说明</div>
          <p>{{ brand.clientSupportSummary || '资料未提供完整说明' }}</p>
          <a :href="brand.canonicalUrl">查看 {{ brand.name }} 品牌档案 →</a>
        </div>
        <div class="sc-box">
          <div class="sc-box-title">客户端核心与格式支持</div>
          <p>支持平台：{{ client.platforms.join('、') }}；内核：{{ client.cores.join('、') }}；配置格式：{{ client.configFormats.join('、') }}</p>
          <a :href="client.canonicalUrl">查看 {{ client.name }} 软件档案 →</a>
        </div>
      </div>
      <p class="sc-privacy">安全提示：本站不要求输入任何订阅 URL、Token 或节点密码；请勿向陌生在线转换器提交个人订阅地址。</p>
    </div>
  </section>
</template>

<style scoped>
.sc-note {
  margin: 0 0 12px;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.sc-controls {
  margin-bottom: 14px;
}
.sc-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 13px;
  color: var(--text-secondary);
}
.sc-result {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 14px;
}
.sc-result-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 8px;
}
.sc-detail {
  margin: 0 0 12px;
  font-size: 14.5px;
}
.sc-box {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  padding: 10px 12px;
  font-size: 13px;
}
.sc-box p {
  margin: 4px 0 6px;
  font-size: 13px;
  color: var(--text-secondary);
}
.sc-box-title {
  font-weight: 700;
  color: var(--text-primary);
}
.sc-privacy {
  margin: 10px 0 0;
  font-size: 12.5px;
  color: var(--text-secondary);
}
</style>
