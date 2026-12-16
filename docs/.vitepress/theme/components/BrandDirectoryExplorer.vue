<script setup lang="ts">
import { computed, ref } from 'vue';
import { brands, getPlansByBrand, getEvidenceByBrand } from '../../../../data/site-data';

const tierFilter = ref('all');
const clientFilter = ref('all');
const includeHistorical = ref(true);
const sortBy = ref<'commercial' | 'minMonthly' | 'evidence'>('commercial');
const query = ref('');

function getBrandMinMonthly(brandId: string): number | null {
  const bPlans = getPlansByBrand(brandId).filter((p) => p.billingCycle === 'monthly' && p.dataStatus !== 'historical');
  if (bPlans.length === 0) return null;
  return Math.min(...bPlans.map((p) => p.priceCny));
}

const enriched = computed(() => {
  return brands.map((b) => {
    const bPlans = getPlansByBrand(b.brandId);
    const evCount = getEvidenceByBrand(b.brandId).length;
    const minMonthly = getBrandMinMonthly(b.brandId);
    return {
      ...b,
      planCount: bPlans.length,
      evCount,
      minMonthly,
    };
  });
});

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase();
  let list = enriched.value.filter((b) => {
    if (!includeHistorical.value && b.archiveStatus === 'historical') return false;
    if (tierFilter.value === 'featured' && b.displayOrder > 15) return false;
    if (tierFilter.value === 'historical' && b.archiveStatus !== 'historical') return false;
    if (clientFilter.value === 'clash' && !b.clientSupportSummary.includes('Clash') && !b.clientSupportSummary.includes('第三方')) {
      return false;
    }
    if (clientFilter.value === 'proprietary' && !b.clientPolicy.includes('proprietary')) {
      return false;
    }
    if (q) {
      const hay = `${b.name} ${b.researchFocus} ${b.networkSummary}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  if (sortBy.value === 'minMonthly') {
    list = [...list].sort((a, b) => {
      if (a.minMonthly === null && b.minMonthly === null) return a.displayOrder - b.displayOrder;
      if (a.minMonthly === null) return 1;
      if (b.minMonthly === null) return -1;
      return a.minMonthly - b.minMonthly;
    });
  } else if (sortBy.value === 'evidence') {
    list = [...list].sort((a, b) => b.evCount - a.evCount || a.displayOrder - b.displayOrder);
  } else {
    list = [...list].sort((a, b) => a.displayOrder - b.displayOrder);
  }
  return list;
});
</script>

<template>
  <section class="wb-card" aria-label="机场品牌数据库探索">
    <div class="bd-head">
      <div>
        <h2 class="wb-widget-h2" style="margin: 0 0 4px;">机场品牌数据库（34家实体档案）</h2>
        <p class="bd-sub">默认展示顺序遵循项目商业推荐位次；您可切换为按实付月付价格或原始测速图覆盖排序。4家历史档案已单独标识，不参与现行价格排序。</p>
      </div>
      <span class="wb-badge wb-badge-primary tabular-nums">显示 {{ filtered.length }} / {{ brands.length }} 家</span>
    </div>

    <div class="bd-controls">
      <input v-model="query" type="search" class="wb-input" placeholder="搜索品牌名、线路或研究方向（如：光速云、IPLC、VLESS）" />
      <select v-model="tierFilter" class="wb-select" aria-label="按收录层级筛选">
        <option value="all">全部收录 (34家)</option>
        <option value="featured">第一主推与重点推荐 (15家)</option>
        <option value="historical">仅查看历史档案 (4家)</option>
      </select>
      <select v-model="clientFilter" class="wb-select" aria-label="按客户端策略筛选">
        <option value="all">全部客户端策略</option>
        <option value="clash">资料记载支持 Clash / 第三方订阅</option>
        <option value="proprietary">主打或包含专属客户端</option>
      </select>
      <select v-model="sortBy" class="wb-select" aria-label="主动排序方式">
        <option value="commercial">默认商业推荐顺序</option>
        <option value="minMonthly">按已知最低月付实付升序</option>
        <option value="evidence">按实测证据图数量降序</option>
      </select>
      <label class="bd-check">
        <input v-model="includeHistorical" type="checkbox" />
        <span>包含4家历史档案</span>
      </label>
    </div>

    <div v-if="filtered.length === 0" class="bd-empty">
      未找到符合条件的品牌记录，请放宽筛选条件。
    </div>

    <div v-else class="wb-grid-3 bd-grid">
      <article v-for="b in filtered" :key="b.brandId" class="bd-card" :class="{ 'bd-card-primary': b.displayOrder === 1 }">
        <div class="bd-card-top">
          <div class="bd-name-row">
            <span class="bd-order tabular-nums">{{ String(b.displayOrder).padStart(2, '0') }}</span>
            <a :href="b.canonicalUrl" class="bd-name">{{ b.name }}</a>
          </div>
          <span
            class="wb-badge"
            :class="b.archiveStatus === 'historical' ? 'wb-badge-amber' : (b.displayOrder === 1 ? 'wb-badge-primary' : '')"
          >
            {{ b.archiveStatus === 'historical' ? '历史档案' : b.tierLabel }}
          </span>
        </div>
        <p class="bd-focus">{{ b.researchFocus }}</p>
        <div class="bd-facts">
          <span><strong>月付实付：</strong>{{ b.minMonthly !== null ? `¥${b.minMonthly}/月起` : '无现行月付或待核实' }}</span>
          <span><strong>记录套餐：</strong>{{ b.planCount }} 条</span>
          <span><strong>截图证据：</strong>{{ b.evCount > 0 ? `${b.evCount} 张实测图` : '暂无原始截图' }}</span>
        </div>
        <div class="bd-foot">
          <a :href="b.canonicalUrl" class="wb-btn wb-btn-outline bd-btn-sm">查看研究档案</a>
          <a
            v-if="b.affiliateUrl && b.archiveStatus !== 'historical'"
            :href="b.affiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="bd-aff"
          >访问注册入口</a>
          <span v-else class="bd-hist-note">历史归档暂不提供购买入口</span>
        </div>
        <div v-if="b.affiliateUrl && b.archiveStatus !== 'historical'" class="bd-aff-note">含推广链接，通过链接注册可能为本站带来佣金。</div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.bd-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 12px;
}
.bd-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.bd-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin-bottom: 14px;
}
.bd-check {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--text-secondary);
}
.bd-card {
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  background: var(--bg-page);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
}
.bd-card-primary {
  border-color: var(--brand-primary);
  background: #F4FAF9;
}
.bd-card-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.bd-name-row {
  display: flex;
  align-items: center;
  gap: 6px;
}
.bd-order {
  font-size: 12px;
  font-weight: 700;
  color: var(--text-secondary);
}
.bd-name {
  font-weight: 700;
  font-size: 15.5px;
  color: var(--text-primary);
}
.bd-focus {
  margin: 0;
  font-size: 13px;
  color: var(--text-secondary);
}
.bd-facts {
  display: flex;
  flex-direction: column;
  gap: 2px;
  font-size: 12.5px;
  color: var(--text-primary);
}
.bd-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding-top: 6px;
  border-top: 1px solid var(--border-color);
}
.bd-btn-sm {
  padding: 4px 10px;
  font-size: 12.5px;
}
.bd-aff {
  font-size: 12.5px;
  font-weight: 600;
}
.bd-hist-note {
  font-size: 12px;
  color: var(--text-secondary);
}
.bd-empty {
  padding: 20px;
  text-align: center;
  border: 1px dashed var(--border-color);
  border-radius: 8px;
}
</style>
