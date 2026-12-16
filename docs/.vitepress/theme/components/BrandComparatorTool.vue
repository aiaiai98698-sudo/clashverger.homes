<script setup lang="ts">
import { computed, ref } from 'vue';
import { brands, getPlansByBrand, getEvidenceByBrand, statusLabelZh } from '../../../../data/site-data';

const selectedIds = ref<string[]>(['guangsuyun', 'twilight', 'flycat']);

function toggleBrand(id: string) {
  if (selectedIds.value.includes(id)) {
    if (selectedIds.value.length > 1) {
      selectedIds.value = selectedIds.value.filter((x) => x !== id);
    }
  } else if (selectedIds.value.length < 4) {
    selectedIds.value = [...selectedIds.value, id];
  }
}

const comparedBrands = computed(() =>
  selectedIds.value
    .map((id) => brands.find((b) => b.brandId === id))
    .filter((b): b is NonNullable<typeof b> => Boolean(b))
    .map((b) => {
      const bPlans = getPlansByBrand(b.brandId);
      const ev = getEvidenceByBrand(b.brandId);
      const monthly = bPlans.filter((p) => p.billingCycle === 'monthly');
      const yearly = bPlans.filter((p) => p.billingCycle === 'yearly');
      const onetime = bPlans.filter((p) => p.isOneTimeTotal);
      return {
        ...b,
        monthlySummary: monthly.length ? monthly.slice(0, 3).map((p) => `${p.priceRaw}/${p.trafficRaw || '未知'}`).join('；') : '无记录',
        yearlySummary: yearly.length ? yearly.slice(0, 2).map((p) => `${p.priceRaw} (${p.trafficRaw || '未知'})`).join('；') : '无记录',
        onetimeSummary: onetime.length ? onetime.slice(0, 2).map((p) => `${p.priceRaw}/${p.trafficRaw}`).join('；') : '无记录',
        evidenceSummary: ev.length ? `${ev.length} 张原始截图` : (b.historicalTextSpeedtest.rows.length ? '仅历史文字记录' : '暂无测速证据'),
      };
    })
);
</script>

<template>
  <section class="wb-card" aria-label="机场品牌横向比较器">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">多品牌横向比较器（最多同时对比 4 家）</h2>
    <p class="bc-sub">严格区分月付实付、年付总价与一次性流量包，未核实字段直接显示状态，不做无证据综合打分。</p>

    <div class="bc-picker">
      <button
        v-for="b in brands"
        :key="b.brandId"
        type="button"
        class="bc-chip"
        :class="{ active: selectedIds.includes(b.brandId) }"
        @click="toggleBrand(b.brandId)"
      >
        {{ b.name }}
      </button>
    </div>

    <div class="wb-table-wrap">
      <table>
        <thead>
          <tr>
            <th>对比维度</th>
            <th v-for="b in comparedBrands" :key="b.brandId">
              <a :href="b.canonicalUrl">{{ b.name }}</a>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th>档案与商业位置</th>
            <td v-for="b in comparedBrands" :key="b.brandId">
              {{ b.archiveStatus === 'historical' ? '历史档案' : b.tierLabel }} (第{{ b.displayOrder }}位)
            </td>
          </tr>
          <tr>
            <th>开业时间（资料）</th>
            <td v-for="b in comparedBrands" :key="b.brandId">{{ b.operatingYear ? `${b.operatingYear}年` : '待核实' }}</td>
          </tr>
          <tr>
            <th>月付套餐示例</th>
            <td v-for="b in comparedBrands" :key="b.brandId" class="tabular-nums">{{ b.monthlySummary }}</td>
          </tr>
          <tr>
            <th>年付套餐示例</th>
            <td v-for="b in comparedBrands" :key="b.brandId" class="tabular-nums">{{ b.yearlySummary }}</td>
          </tr>
          <tr>
            <th>一次性流量包</th>
            <td v-for="b in comparedBrands" :key="b.brandId" class="tabular-nums">{{ b.onetimeSummary }}</td>
          </tr>
          <tr>
            <th>客户端与订阅条件</th>
            <td v-for="b in comparedBrands" :key="b.brandId">{{ b.clientSupportSummary || '待核实' }}</td>
          </tr>
          <tr>
            <th>线路与协议资料</th>
            <td v-for="b in comparedBrands" :key="b.brandId">{{ b.networkSummary || '待核实' }}</td>
          </tr>
          <tr>
            <th>测速证据状态</th>
            <td v-for="b in comparedBrands" :key="b.brandId">{{ b.evidenceSummary }}</td>
          </tr>
          <tr>
            <th>重要限制与风险</th>
            <td v-for="b in comparedBrands" :key="b.brandId">{{ b.limitationsSummary || statusLabelZh[b.archiveStatus] }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.bc-sub {
  margin: 0 0 10px;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.bc-picker {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 12px;
}
.bc-chip {
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid var(--border-color);
  background: var(--bg-page);
  font-size: 12.5px;
  cursor: pointer;
  color: var(--text-primary);
}
.bc-chip.active {
  background: var(--brand-primary);
  border-color: var(--brand-primary);
  color: #FFFFFF;
  font-weight: 600;
}
</style>
