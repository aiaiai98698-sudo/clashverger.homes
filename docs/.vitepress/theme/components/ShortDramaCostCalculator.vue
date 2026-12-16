<script setup lang="ts">
import { computed, ref } from 'vue';

const episodes = ref(10);
const finishedSecPerEp = ref(60);
const reworkFactor = ref(3.0);
const unitPricePerSec = ref(0.5);
const subscriptionShareCny = ref(140);
const audioCostPerEp = ref(15);
const stockAndLaborPerEp = ref(80);

const validEp = computed(() => Math.max(0, Number(episodes.value) || 0));
const validSec = computed(() => Math.max(0, Number(finishedSecPerEp.value) || 0));
const validRework = computed(() => Math.max(1, Number(reworkFactor.value) || 1));
const validUnit = computed(() => Math.max(0, Number(unitPricePerSec.value) || 0));
const validSub = computed(() => Math.max(0, Number(subscriptionShareCny.value) || 0));
const validAudio = computed(() => Math.max(0, Number(audioCostPerEp.value) || 0));
const validLabor = computed(() => Math.max(0, Number(stockAndLaborPerEp.value) || 0));

const validInput = computed(() => validEp.value > 0 && validSec.value > 0);
const billedSecondsTotal = computed(() => validEp.value * validSec.value * validRework.value);
const videoGenBudget = computed(() => billedSecondsTotal.value * validUnit.value);
const totalBudget = computed(() => {
  if (!validInput.value) return 0;
  return videoGenBudget.value + validSub.value + validEp.value * (validAudio.value + validLabor.value);
});
const perEpCost = computed(() => (validEp.value > 0 ? totalBudget.value / validEp.value : 0));
</script>

<template>
  <section class="wb-card" aria-label="AI短剧制作成本计算器">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">AI短剧制作成本与预算计算器（估算模型）</h2>
    <p class="sd-sub">按用户输入集数、成片时长、返工抽卡系数、生成单价、会员分摊、配音及人工成本估算总预算；所有输入均为假设参数，不代表任何平台官方实时报价或收益保证。</p>

    <div class="wb-grid-4 sd-inputs">
      <label class="sd-field">
        <span>计划集数</span>
        <input v-model.number="episodes" type="number" min="1" step="1" class="wb-input" />
      </label>
      <label class="sd-field">
        <span>每集成片秒数 (秒)</span>
        <input v-model.number="finishedSecPerEp" type="number" min="5" step="5" class="wb-input" />
      </label>
      <label class="sd-field">
        <span>生成与返工系数 (倍)</span>
        <input v-model.number="reworkFactor" type="number" min="1" max="20" step="0.5" class="wb-input" />
      </label>
      <label class="sd-field">
        <span>视频生成估算单价 (元/秒)</span>
        <input v-model.number="unitPricePerSec" type="number" min="0" step="0.05" class="wb-input" />
      </label>
      <label class="sd-field">
        <span>全周期会员/积分分摊 (元)</span>
        <input v-model.number="subscriptionShareCny" type="number" min="0" step="10" class="wb-input" />
      </label>
      <label class="sd-field">
        <span>单集配音与音效许可 (元)</span>
        <input v-model.number="audioCostPerEp" type="number" min="0" step="5" class="wb-input" />
      </label>
      <label class="sd-field">
        <span>单集素材与人工后期 (元)</span>
        <input v-model.number="stockAndLaborPerEp" type="number" min="0" step="10" class="wb-input" />
      </label>
    </div>

    <div v-if="!validInput" class="sd-warn">请输入大于 0 的集数与每集成片秒数。</div>

    <div v-else class="wb-grid-4 sd-results">
      <div class="sd-stat">
        <span>预计计费生成总秒数</span>
        <strong class="tabular-nums">{{ billedSecondsTotal.toFixed(0) }} 秒</strong>
      </div>
      <div class="sd-stat">
        <span>视频生成预算</span>
        <strong class="tabular-nums">¥{{ videoGenBudget.toFixed(2) }}</strong>
      </div>
      <div class="sd-stat">
        <span>单集估算总成本</span>
        <strong class="tabular-nums">¥{{ perEpCost.toFixed(2) }}</strong>
      </div>
      <div class="sd-stat sd-stat-main">
        <span>全剧估算总预算</span>
        <strong class="tabular-nums">¥{{ totalBudget.toFixed(2) }}</strong>
      </div>
    </div>
    <p class="sd-formula">计算公式：预计计费秒数 = 集数 × 单集成片秒数 × 返工系数；总预算 = 视频生成费 + 未重复计入的会员分摊 + 集数 × (单集音频 + 单集素材及人工)。</p>
  </section>
</template>

<style scoped>
.sd-sub, .sd-formula {
  font-size: 13px;
  color: var(--text-secondary);
  margin: 0 0 12px;
}
.sd-formula {
  margin: 10px 0 0;
}
.sd-inputs {
  margin-bottom: 14px;
}
.sd-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.sd-stat {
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
.sd-stat strong {
  font-size: 18px;
  color: var(--text-primary);
}
.sd-stat-main {
  background: var(--brand-primary-soft);
  border-color: #B4DBD6;
}
.sd-warn {
  padding: 12px;
  background: var(--risk-red-soft);
  color: var(--risk-red);
  border-radius: 6px;
}
</style>
