<script setup lang="ts">
import { computed, ref } from 'vue';
import { clients } from '../../../../data/site-data';

const selectedPlatform = ref('all');
const selectedEcosystem = ref('all');
const selectedCore = ref('all');
const selectedPricing = ref('all');
const keyword = ref('');

const platformOptions = [
  { value: 'all', label: '全部平台 (6大系统)' },
  { value: 'windows', label: 'Windows' },
  { value: 'macos', label: 'macOS' },
  { value: 'android', label: 'Android' },
  { value: 'ios', label: 'iOS / iPadOS' },
  { value: 'linux', label: 'Linux' },
  { value: 'openwrt', label: 'OpenWrt / 路由器' },
];

const filteredClients = computed(() => {
  const q = keyword.value.trim().toLowerCase();
  return clients.filter((c) => {
    if (selectedPlatform.value !== 'all' && !c.platforms.includes(selectedPlatform.value)) {
      return false;
    }
    if (selectedEcosystem.value === 'clash' && !c.isClashEcosystem) return false;
    if (selectedEcosystem.value === 'non-clash' && c.isClashEcosystem) return false;
    if (selectedCore.value !== 'all') {
      const joined = c.cores.join(' ').toLowerCase();
      if (!joined.includes(selectedCore.value.toLowerCase())) return false;
    }
    if (selectedPricing.value === 'free' && !c.pricingModel.includes('免费') && !c.pricingModel.includes('开源')) {
      return false;
    }
    if (selectedPricing.value === 'paid' && !c.pricingModel.includes('付费') && !c.pricingModel.includes('授权') && !c.pricingModel.includes('订阅')) {
      return false;
    }
    if (q) {
      const hay = `${c.name} ${c.aliases.join(' ')} ${c.researchFocus} ${c.cores.join(' ')}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
});

function resetFilters() {
  selectedPlatform.value = 'all';
  selectedEcosystem.value = 'all';
  selectedCore.value = 'all';
  selectedPricing.value = 'all';
  keyword.value = '';
}
</script>

<template>
  <section class="wb-card" aria-label="客户端选型工作台">
    <div class="cs-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">客户端选型工作台（28款核验档案）</h2>
        <p class="cs-sub">按操作系统、内核、订阅生态与软件授权条件进行确定性筛选；不生成无实证的综合推荐分数。</p>
      </div>
      <span class="wb-badge wb-badge-primary tabular-nums">匹配 {{ filteredClients.length }} / {{ clients.length }} 款</span>
    </div>

    <div class="cs-filters">
      <div class="cs-field">
        <label for="cs-platform">目标平台</label>
        <select id="cs-platform" v-model="selectedPlatform" class="wb-select">
          <option v-for="opt in platformOptions" :key="opt.value" :value="opt.value">{{ opt.label }}</option>
        </select>
      </div>
      <div class="cs-field">
        <label for="cs-eco">配置生态</label>
        <select id="cs-eco" v-model="selectedEcosystem" class="wb-select">
          <option value="all">全部订阅格式</option>
          <option value="clash">Clash YAML / Mihomo 生态</option>
          <option value="non-clash">sing-box / Xray / 独立规则</option>
        </select>
      </div>
      <div class="cs-field">
        <label for="cs-core">网络内核</label>
        <select id="cs-core" v-model="selectedCore" class="wb-select">
          <option value="all">全部内核</option>
          <option value="Mihomo">Mihomo (Clash.Meta)</option>
          <option value="sing-box">sing-box</option>
          <option value="Xray">Xray / v2fly</option>
          <option value="Surge">Surge / 自研规则引擎</option>
        </select>
      </div>
      <div class="cs-field">
        <label for="cs-pricing">软件收费模式</label>
        <select id="cs-pricing" v-model="selectedPricing" class="wb-select">
          <option value="all">不限授权</option>
          <option value="free">开源免费 / 基础免费</option>
          <option value="paid">应用商店付费 / 商业授权</option>
        </select>
      </div>
      <div class="cs-field">
        <label for="cs-kw">关键词筛选</label>
        <input id="cs-kw" v-model="keyword" type="search" class="wb-input" placeholder="例如：Clash Verge、小火箭" />
      </div>
    </div>

    <div v-if="filteredClients.length === 0" class="cs-empty">
      <p>当前筛选条件下暂无匹配客户端。</p>
      <button type="button" class="wb-btn wb-btn-outline" @click="resetFilters">重置筛选条件</button>
    </div>

    <div v-else class="wb-grid-3 cs-grid">
      <article v-for="c in filteredClients" :key="c.clientId" class="cs-item">
        <div class="cs-item-top">
          <a :href="c.canonicalUrl" class="cs-item-title">{{ c.name }}</a>
          <span
            v-if="c.maintenanceStatus === 'archived_2026_11_21'"
            class="wb-badge wb-badge-red"
          >已归档 (2026-11-21)</span>
          <span
            v-else-if="c.maintenanceStatus === 'renamed_from_mihomo_party'"
            class="wb-badge wb-badge-amber"
          >已更名</span>
          <span v-else class="wb-badge wb-badge-primary">资料已核对</span>
        </div>
        <div class="cs-meta">
          <span><strong>平台：</strong>{{ c.platforms.join(', ') }}</span>
          <span><strong>内核：</strong>{{ c.cores.join(' / ') }}</span>
          <span><strong>配置：</strong>{{ c.configFormats.join(' / ') }}</span>
          <span><strong>授权：</strong>{{ c.pricingModel }}</span>
        </div>
        <div class="cs-item-foot">
          <a :href="c.canonicalUrl" class="wb-btn wb-btn-outline cs-btn-sm">查看完整档案</a>
          <a :href="c.officialUrl" target="_blank" rel="noopener noreferrer" class="cs-ext">官方入口</a>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.cs-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 10px;
  margin-bottom: 14px;
}
.cs-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.cs-filters {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 10px;
  margin-bottom: 16px;
}
@media (max-width: 1024px) {
  .cs-filters {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 560px) {
  .cs-filters {
    grid-template-columns: minmax(0, 1fr);
  }
}
.cs-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.cs-grid {
  margin-top: 8px;
}
.cs-item {
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  background: var(--bg-page);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
}
.cs-item-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  flex-wrap: wrap;
}
.cs-item-title {
  font-weight: 700;
  font-size: 15px;
  color: var(--text-primary);
}
.cs-meta {
  display: flex;
  flex-direction: column;
  gap: 3px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.cs-item-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding-top: 6px;
  border-top: 1px solid var(--border-color);
}
.cs-btn-sm {
  padding: 5px 10px;
  font-size: 12.5px;
}
.cs-ext {
  font-size: 12.5px;
}
.cs-empty {
  text-align: center;
  padding: 20px;
  border: 1px dashed var(--border-color);
  border-radius: 8px;
}
</style>
