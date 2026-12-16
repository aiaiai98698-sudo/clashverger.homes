<script setup lang="ts">
import { computed, ref } from 'vue';

const totalGb = ref(247);
const priceCny = ref(147);
const monthlyUsageGb = ref(18);
const nodeMultiplier = ref(1);

const validTotal = computed(() => Math.max(0, Number(totalGb.value) || 0));
const validPrice = computed(() => Math.max(0, Number(priceCny.value) || 0));
const validMonthly = computed(() => Number(monthlyUsageGb.value) || 0);
const validMult = computed(() => Math.max(0.5, Number(nodeMultiplier.value) || 1));

const effectiveMonthlyBurn = computed(() => validMonthly.value * validMult.value);
const estimatedMonths = computed(() => {
  if (validTotal.value <= 0 || effectiveMonthlyBurn.value <= 0) return null;
  return validTotal.value / effectiveMonthlyBurn.value;
});
const perGbCost = computed(() => (validTotal.value > 0 ? validPrice.value / validTotal.value : null));

function applyPreset(total: number, price: number) {
  totalGb.value = total;
  priceCny.value = price;
}
</script>

<template>
  <section class="wb-card" aria-label="一次性流量套餐使用周期计算器">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">一次性流量套餐使用周期计算器</h2>
    <p class="oc-sub">通过剩余总流量与每月估计消耗计算可使用月份；结果仅反映额度数学关系，不构成服务商永久运营保证。</p>

    <div class="oc-presets">
      <button type="button" class="oc-btn" @click="applyPreset(247, 147)">光速云·致敬斯诺克147 (247GB / ¥147)</button>
      <button type="button" class="oc-btn" @click="applyPreset(100, 108)">无忧链接 100G 一次性 (100GB / ¥108)</button>
      <button type="button" class="oc-btn" @click="applyPreset(100, 100)">Firefly 不限时 (100GB / ¥100)</button>
    </div>

    <div class="wb-grid-4 oc-inputs">
      <label class="oc-field">
        <span>套餐总流量 / 剩余流量 (GB)</span>
        <input v-model.number="totalGb" type="number" min="0" step="1" class="wb-input" />
      </label>
      <label class="oc-field">
        <span>一次性购买金额 (元)</span>
        <input v-model.number="priceCny" type="number" min="0" step="1" class="wb-input" />
      </label>
      <label class="oc-field">
        <span>每月预计实际消耗 (GB)</span>
        <input v-model.number="monthlyUsageGb" type="number" min="0" step="1" class="wb-input" />
      </label>
      <label class="oc-field">
        <span>节点倍率</span>
        <input v-model.number="nodeMultiplier" type="number" min="0.5" step="0.5" class="wb-input" />
      </label>
    </div>

    <div class="wb-grid-3 oc-results">
      <div class="oc-stat">
        <span>名义每 GB 成本</span>
        <strong class="tabular-nums">{{ perGbCost !== null ? `¥${perGbCost.toFixed(3)} / GB` : '无法计算（总流量须大于 0）' }}</strong>
      </div>
      <div class="oc-stat">
        <span>折算每月扣减额度</span>
        <strong class="tabular-nums">{{ effectiveMonthlyBurn.toFixed(1) }} GB/月</strong>
      </div>
      <div class="oc-stat oc-stat-main">
        <span>预计可用月数</span>
        <strong class="tabular-nums">
          {{ estimatedMonths !== null ? `${estimatedMonths.toFixed(1)} 个月` : '请输入大于 0 的流量与月消耗' }}
        </strong>
      </div>
    </div>
    <p class="oc-warn">重要说明：资料中“不过期/不限时”仅指套餐流量不按月清零重置，不等于对服务商长期运营年限或未来服务条款的保证。</p>
  </section>
</template>

<style scoped>
.oc-sub, .oc-warn {
  font-size: 13px;
  color: var(--text-secondary);
  margin: 0 0 10px;
}
.oc-warn {
  margin: 10px 0 0;
  color: var(--risk-red);
}
.oc-presets {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 12px;
}
.oc-btn {
  padding: 4px 10px;
  font-size: 12.5px;
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  cursor: pointer;
}
.oc-btn:hover {
  border-color: var(--brand-primary);
  color: var(--brand-primary);
}
.oc-inputs {
  margin-bottom: 12px;
}
.oc-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.oc-stat {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.oc-stat strong {
  font-size: 18px;
  color: var(--text-primary);
}
.oc-stat-main {
  background: var(--brand-primary-soft);
  border-color: #B4DBD6;
}
</style>
