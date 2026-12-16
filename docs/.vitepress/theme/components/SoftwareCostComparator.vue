<script setup lang="ts">
import { computed, ref } from 'vue';

const appType = ref<'free_oss' | 'ios_onetime' | 'subscription_app'>('free_oss');
const appPriceCny = ref(0);
const appBillingMonths = ref(12);
const serviceMonthlyCny = ref(25);
const horizonMonths = ref(12);

const presets = [
  { label: 'Clash Verge Rev / v2rayN / FlClash (开源免费)', type: 'free_oss' as const, price: 0, months: 12 },
  { label: 'Shadowrocket 小火箭 (App Store 一次性约$2.99≈22元，按商店地区为准)', type: 'ios_onetime' as const, price: 22, months: 12 },
  { label: 'Stash / Quantumult X (App Store 付费应用估算参考)', type: 'ios_onetime' as const, price: 36, months: 12 },
  { label: '商业订阅制客户端示例 (按年授权估算)', type: 'subscription_app' as const, price: 120, months: 12 },
];

function applyPreset(p: typeof presets[number]) {
  appType.value = p.type;
  appPriceCny.value = p.price;
  appBillingMonths.value = p.months;
}

const validHorizon = computed(() => Math.max(1, Math.min(60, Number(horizonMonths.value) || 12)));
const validAppPrice = computed(() => Math.max(0, Number(appPriceCny.value) || 0));
const validServicePrice = computed(() => Math.max(0, Number(serviceMonthlyCny.value) || 0));

const totalSoftwareCost = computed(() => {
  if (appType.value === 'free_oss') return 0;
  if (appType.value === 'ios_onetime') return validAppPrice.value;
  const cycles = Math.ceil(validHorizon.value / Math.max(1, Number(appBillingMonths.value) || 12));
  return validAppPrice.value * cycles;
});

const totalServiceCost = computed(() => validServicePrice.value * validHorizon.value);
const grandTotal = computed(() => totalSoftwareCost.value + totalServiceCost.value);
</script>

<template>
  <section class="wb-card" aria-label="软件费用与服务费比较器">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">软件费用 vs 机场订阅服务费比较器</h2>
    <p class="sfc-sub">明确拆分“客户端软件本身授权费”与“第三方机场订阅流量费”。购买 iOS/Mac 付费客户端后仍需另备合规节点或订阅服务。</p>

    <div class="sfc-presets">
      <button v-for="p in presets" :key="p.label" type="button" class="sfc-preset-btn" @click="applyPreset(p)">
        {{ p.label }}
      </button>
    </div>

    <div class="wb-grid-4 sfc-inputs">
      <label class="sfc-field">
        <span>软件收费类型</span>
        <select v-model="appType" class="wb-select">
          <option value="free_oss">开源免费客户端</option>
          <option value="ios_onetime">一次性买断软件</option>
          <option value="subscription_app">周期订阅软件</option>
        </select>
      </label>
      <label class="sfc-field">
        <span>软件单次费用 (元，估算)</span>
        <input v-model.number="appPriceCny" type="number" min="0" step="1" class="wb-input" :disabled="appType === 'free_oss'" />
      </label>
      <label class="sfc-field">
        <span>机场服务月均支出 (元)</span>
        <input v-model.number="serviceMonthlyCny" type="number" min="0" step="1" class="wb-input" />
      </label>
      <label class="sfc-field">
        <span>计算周期 (月)</span>
        <input v-model.number="horizonMonths" type="number" min="1" max="60" step="1" class="wb-input" />
      </label>
    </div>

    <div class="wb-grid-3 sfc-results">
      <div class="sfc-stat">
        <div class="sfc-stat-label">软件授权总支出</div>
        <div class="sfc-stat-val tabular-nums">¥{{ totalSoftwareCost.toFixed(2) }}</div>
      </div>
      <div class="sfc-stat">
        <div class="sfc-stat-label">订阅服务总支出 ({{ validHorizon }}个月)</div>
        <div class="sfc-stat-val tabular-nums">¥{{ totalServiceCost.toFixed(2) }}</div>
      </div>
      <div class="sfc-stat sfc-stat-total">
        <div class="sfc-stat-label">合计总预算</div>
        <div class="sfc-stat-val tabular-nums">¥{{ grandTotal.toFixed(2) }}</div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.sfc-sub {
  margin: 0 0 10px;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.sfc-presets {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}
.sfc-preset-btn {
  font-size: 12.5px;
  padding: 4px 10px;
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  cursor: pointer;
  color: var(--text-primary);
}
.sfc-preset-btn:hover {
  border-color: var(--brand-primary);
  color: var(--brand-primary);
}
.sfc-inputs {
  margin-bottom: 14px;
}
.sfc-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.sfc-stat {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
}
.sfc-stat-total {
  background: var(--brand-primary-soft);
  border-color: #B4DBD6;
}
.sfc-stat-label {
  font-size: 12.5px;
  color: var(--text-secondary);
}
.sfc-stat-val {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-primary);
  margin-top: 2px;
}
</style>
