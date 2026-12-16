<script setup lang="ts">
import { getBrandById, getPlansByBrand } from '../../../../data/site-data';

const brand = getBrandById('guangsuyun');
const allPlans = getPlansByBrand('guangsuyun');

// Fixed order strictly per spec: Monthly -> Yearly -> One-time
const latestFour = [
  allPlans.find((p) => p.name.includes('极速版')),
  allPlans.find((p) => p.name.includes('定制')),
  allPlans.find((p) => p.name.includes('轻量版')),
  allPlans.find((p) => p.name.includes('147')),
].filter((p): p is NonNullable<typeof p> => Boolean(p));

const legacyThree = allPlans.filter((p) => p.inLatestSpecial === false);
</script>

<template>
  <section class="wb-card gsy-wrap" aria-label="光速云第一主推套餐固定展示">
    <div class="gsy-head">
      <div>
        <div class="gsy-badges">
          <span class="wb-badge wb-badge-primary">第一主推商业合作</span>
          <span class="wb-badge">2020年运营（品牌资料）</span>
          <span class="wb-badge wb-badge-amber">优惠码：AMM（仅部分周期适用）</span>
        </div>
        <h2 class="wb-widget-h2" style="margin: 8px 0 4px;">光速云固定套餐体系（月付 → 年付 → 一次性）</h2>
        <p class="gsy-sub">以下四档来自最新专项品牌资料；不自动套用优惠码，不以商业推荐顺序冒充实测性能排名。</p>
      </div>
      <div class="gsy-cta-col">
        <a
          v-if="brand?.affiliateUrl"
          :href="brand.affiliateUrl"
          target="_blank"
          rel="nofollow sponsored noopener"
          class="wb-btn wb-btn-primary"
        >
          访问光速云官方注册入口
        </a>
        <span class="gsy-disclosure">含推广链接，通过链接注册可能为本站带来佣金。</span>
      </div>
    </div>

    <div class="wb-grid-4 gsy-grid">
      <article v-for="p in latestFour" :key="p.planId" class="gsy-plan">
        <div class="gsy-plan-cycle">{{ p.billingCycleRaw }}</div>
        <h3 class="gsy-plan-name">{{ p.name }}</h3>
        <div class="gsy-plan-price tabular-nums">
          <strong>¥{{ p.priceCny }}</strong>
          <span v-if="p.billingCycle === 'monthly'"> / 月</span>
          <span v-else-if="p.billingCycle === 'yearly'"> / 年（折合 ¥{{ p.monthlyEquivalentCny }}/月）</span>
          <span v-else> 一次性</span>
        </div>
        <div class="gsy-plan-traffic tabular-nums">
          流量：<strong>{{ p.trafficRaw }}</strong>（{{ p.resetCycleRaw }}）
        </div>
        <p class="gsy-plan-spec">{{ p.lineSpec }}</p>
        <p class="gsy-plan-disc">{{ p.discountRule }}</p>
      </article>
    </div>

    <div v-if="legacyThree.length" class="gsy-conflict">
      <strong>资料口径冲突提示（CF-001）：</strong>
      V2.2 品牌总清单另记录有 {{ legacyThree.map(x => `${x.name} ${x.priceRaw}/${x.trafficRaw}`).join('、') }} 三档月付记录，未出现在最新四档专项说明中，本站标为“待核实当前在售”，请以下单页实际展示为准。
    </div>
  </section>
</template>

<style scoped>
.gsy-wrap {
  border-color: var(--brand-primary);
  background: linear-gradient(180deg, #F4FAF9 0%, #FFFFFF 120px);
}
.gsy-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 14px;
  margin-bottom: 14px;
}
.gsy-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.gsy-sub {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.gsy-cta-col {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}
@media (max-width: 768px) {
  .gsy-cta-col {
    align-items: flex-start;
  }
}
.gsy-disclosure {
  font-size: 12px;
  color: var(--text-secondary);
}
.gsy-plan {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.gsy-plan-cycle {
  font-size: 12px;
  font-weight: 700;
  color: var(--brand-primary);
}
.gsy-plan-name {
  margin: 0;
  font-size: 16px;
  color: var(--text-primary);
}
.gsy-plan-price {
  font-size: 14px;
  color: var(--text-secondary);
}
.gsy-plan-price strong {
  font-size: 22px;
  color: var(--text-primary);
}
.gsy-plan-traffic {
  font-size: 13.5px;
  color: var(--text-primary);
}
.gsy-plan-spec, .gsy-plan-disc {
  margin: 0;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.gsy-conflict {
  margin-top: 12px;
  padding: 10px 12px;
  background: var(--accent-amber-soft);
  border: 1px solid #E7D2B0;
  border-radius: 6px;
  font-size: 13px;
  color: #6B4D18;
}
</style>
