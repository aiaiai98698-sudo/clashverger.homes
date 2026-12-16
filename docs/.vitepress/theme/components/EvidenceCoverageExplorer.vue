<script setup lang="ts">
import { computed, ref } from 'vue';
import { brands, getPlansByBrand, getEvidenceByBrand, conflicts } from '../../../../data/site-data';

const filterState = ref<'all' | 'has_screenshot' | 'historical' | 'has_conflict'>('all');

const rows = computed(() => {
  return brands
    .map((b) => {
      const bPlans = getPlansByBrand(b.brandId);
      const ev = getEvidenceByBrand(b.brandId);
      const bConflicts = conflicts.filter((c) => c.brandId.includes(b.brandId));
      const knownFields = [
        Boolean(b.operatingYear),
        Boolean(b.affiliateUrl),
        bPlans.length > 0,
        Boolean(b.networkSummary && !b.networkSummary.includes('未知')),
        Boolean(b.clientSupportSummary && !b.clientSupportSummary.includes('未提供')),
        ev.length > 0,
      ].filter(Boolean).length;
      return {
        ...b,
        planCount: bPlans.length,
        screenshotCount: ev.length,
        hasTextSpeed: b.historicalTextSpeedtest.rows.length > 0,
        conflictCount: bConflicts.length,
        knownFields,
        totalCheckFields: 6,
      };
    })
    .filter((r) => {
      if (filterState.value === 'has_screenshot') return r.screenshotCount > 0;
      if (filterState.value === 'historical') return r.archiveStatus === 'historical';
      if (filterState.value === 'has_conflict') return r.conflictCount > 0;
      return true;
    });
});
</script>

<template>
  <section class="wb-card" aria-label="事实证据完整度查询">
    <div class="ec-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">全站事实证据完整度查询</h2>
        <p class="ec-sub">展示 34 家品牌的已知字段、原始测速截图、历史文字记录与冲突数量。注意：资料完整度不等于服务质量或速度评分。</p>
      </div>
      <select v-model="filterState" class="wb-select" aria-label="筛选证据状态">
        <option value="all">全部 34 家品牌</option>
        <option value="has_screenshot">含原始实测/解锁截图 ({{ brands.filter(b => getEvidenceByBrand(b.brandId).length > 0).length }}家)</option>
        <option value="historical">历史档案 (4家)</option>
        <option value="has_conflict">存在待核实冲突记录</option>
      </select>
    </div>

    <div class="wb-table-wrap">
      <table>
        <thead>
          <tr>
            <th>序</th>
            <th>品牌</th>
            <th>档案状态</th>
            <th>核验字段 (6项基准)</th>
            <th>套餐记录</th>
            <th>原始截图</th>
            <th>历史文字测速</th>
            <th>冲突登记</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.brandId">
            <td class="tabular-nums">{{ String(r.displayOrder).padStart(2, '0') }}</td>
            <td><a :href="r.canonicalUrl">{{ r.name }}</a></td>
            <td>
              <span class="wb-badge" :class="r.archiveStatus === 'historical' ? 'wb-badge-amber' : ''">
                {{ r.archiveStatus === 'historical' ? '历史档案' : '用户提供资料' }}
              </span>
            </td>
            <td class="tabular-nums">{{ r.knownFields }} / {{ r.totalCheckFields }}</td>
            <td class="tabular-nums">{{ r.planCount }} 条</td>
            <td class="tabular-nums">{{ r.screenshotCount > 0 ? `${r.screenshotCount} 张` : '暂无' }}</td>
            <td>{{ r.hasTextSpeed ? '有 (2026-10-19)' : '无' }}</td>
            <td class="tabular-nums">{{ r.conflictCount > 0 ? `${r.conflictCount} 项` : '无' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.ec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 10px;
  margin-bottom: 12px;
}
.ec-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
</style>
