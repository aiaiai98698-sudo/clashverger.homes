<script setup lang="ts">
import { computed, ref } from 'vue';
import { plans, brands, cycleLabelZh, statusLabelZh } from '../../../../data/site-data';

const cycleFilter = ref<'all' | 'monthly' | 'yearly' | 'one_time'>('monthly');
const maxPrice = ref<number>(100);
const minTraffic = ref<number>(0);
const clashOnly = ref(false);
const excludeHistorical = ref(true);

const brandMap = Object.fromEntries(brands.map((b) => [b.brandId, b]));

const filteredPlans = computed(() => {
  const mp = Number(maxPrice.value);
  const mt = Number(minTraffic.value);
  return plans
    .filter((p) => {
      const b = brandMap[p.brandId];
      if (!b) return false;
      if (excludeHistorical.value && (p.dataStatus === 'historical' || b.archiveStatus === 'historical')) return false;
      if (p.brandId === 'guangsuyun' && p.inLatestSpecial === false) return false;
      if (cycleFilter.value !== 'all' && p.billingCycle !== cycleFilter.value) return false;
      if (!Number.isNaN(mp) && mp > 0 && p.priceCny > mp) return false;
      if (!Number.isNaN(mt) && mt > 0 && (p.trafficGb === null || p.trafficGb < mt)) return false;
      if (clashOnly.value && !b.clientSupportSummary.includes('Clash') && !b.clientSupportSummary.includes('第三方')) {
        return false;
      }
      return true;
    })
    .sort((a, b) => a.priceCny - b.priceCny);
});
</script>

<template>
  <section class="wb-card" aria-label="套餐预算筛选器">
    <div class="pf-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">套餐预算与流量筛选器</h2>
        <p class="pf-sub">按实际支付总价、付款周期与流量筛选（非智能推荐；固定商业展示位不受本筛选器改变）。</p>
      </div>
      <span class="wb-badge wb-badge-primary tabular-nums">匹配 {{ filteredPlans.length }} 档套餐</span>
    </div>

    <div class="pf-controls">
      <label class="pf-field">
        <span>付款周期</span>
        <select v-model="cycleFilter" class="wb-select">
          <option value="all">全部周期</option>
          <option value="monthly">月付 (实际月付)</option>
          <option value="yearly">年付 (全年总价)</option>
          <option value="one_time">一次性流量 (不限时/总量)</option>
        </select>
      </label>
      <label class="pf-field">
        <span>最高实付预算 (元)</span>
        <input v-model.number="maxPrice" type="number" min="0" step="5" class="wb-input" />
      </label>
      <label class="pf-field">
        <span>最低流量 (GB)</span>
        <input v-model.number="minTraffic" type="number" min="0" step="10" class="wb-input" />
      </label>
      <label class="pf-check">
        <input v-model="clashOnly" type="checkbox" />
        <span>仅限支持第三方/Clash订阅</span>
      </label>
      <label class="pf-check">
        <input v-model="excludeHistorical" type="checkbox" />
        <span>排除历史档案与待核实旧档</span>
      </label>
    </div>

    <div v-if="filteredPlans.length === 0" class="pf-empty">
      当前预算或流量条件下暂无匹配套餐，请适当放宽筛选范围。
    </div>

    <div v-else class="wb-table-wrap">
      <table>
        <thead>
          <tr>
            <th>品牌</th>
            <th>套餐名称</th>
            <th>周期</th>
            <th>实付价格</th>
            <th>年付折合/月</th>
            <th>流量口径</th>
            <th>名义单价</th>
            <th>资料状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in filteredPlans.slice(0, 60)" :key="p.planId">
            <td><a :href="brandMap[p.brandId]?.canonicalUrl">{{ p.brandName }}</a></td>
            <td>{{ p.name }}</td>
            <td>{{ cycleLabelZh[p.billingCycle] || p.billingCycleRaw }}</td>
            <td class="tabular-nums"><strong>¥{{ p.priceCny }}</strong></td>
            <td class="tabular-nums">{{ p.monthlyEquivalentCny ? `¥${p.monthlyEquivalentCny}/月` : '—' }}</td>
            <td class="tabular-nums">{{ p.trafficRaw || '未知' }} ({{ p.resetCycleRaw }})</td>
            <td class="tabular-nums">{{ p.nominalCostPerGb ? `¥${p.nominalCostPerGb}/GB` : '未知' }}</td>
            <td>{{ statusLabelZh[p.dataStatus] || p.dataStatus }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.pf-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 12px;
}
.pf-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.pf-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: flex-end;
  margin-bottom: 12px;
}
.pf-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.pf-check {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--text-secondary);
  padding-bottom: 6px;
}
.pf-empty {
  padding: 20px;
  text-align: center;
  border: 1px dashed var(--border-color);
  border-radius: 8px;
}
</style>
