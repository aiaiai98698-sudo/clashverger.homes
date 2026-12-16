<script setup lang="ts">
import { computed, ref } from 'vue';

const hoursWeb = ref(2.5);
const hoursVideo = ref(1.5);
const videoQualityGbPerHr = ref(1.8); // 1080p ~1.8GB/hr
const backupSyncGbPerMonth = ref(12);
const multiplier = ref(1);
const safetyMarginPct = ref(20);

const validWeb = computed(() => Math.max(0, Number(hoursWeb.value) || 0));
const validVideo = computed(() => Math.max(0, Number(hoursVideo.value) || 0));
const validRate = computed(() => Math.max(0, Number(videoQualityGbPerHr.value) || 0));
const validBackup = computed(() => Math.max(0, Number(backupSyncGbPerMonth.value) || 0));
const validMult = computed(() => Math.max(0.5, Number(multiplier.value) || 1));
const validMargin = computed(() => Math.max(0, Math.min(100, Number(safetyMarginPct.value) || 0)));

const baseMonthlyGb = computed(() => {
  const dailyWebGb = validWeb.value * 0.12;
  const dailyVideoGb = validVideo.value * validRate.value;
  return (dailyWebGb + dailyVideoGb) * 30 + validBackup.value;
});

const billingMonthlyGb = computed(() => baseMonthlyGb.value * validMult.value);
const recommendedQuotaGb = computed(() => Math.ceil(billingMonthlyGb.value * (1 + validMargin.value / 100)));
</script>

<template>
  <section class="wb-card" aria-label="流量需求计算器">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">月度流量需求计算器</h2>
    <p class="tc-sub">按日均浏览、流媒体画质码率、云同步用量、节点倍率与安全余量估算参考流量；结果依赖用户输入假设。</p>

    <div class="wb-grid-3 tc-inputs">
      <label class="tc-field">
        <span>日均网页/AI对话/办公时长 (小时)</span>
        <input v-model.number="hoursWeb" type="number" min="0" max="24" step="0.5" class="wb-input" />
      </label>
      <label class="tc-field">
        <span>日均流媒体观看时长 (小时)</span>
        <input v-model.number="hoursVideo" type="number" min="0" max="24" step="0.5" class="wb-input" />
      </label>
      <label class="tc-field">
        <span>视频画质参考消耗 (GB/小时)</span>
        <select v-model.number="videoQualityGbPerHr" class="wb-select">
          <option :value="0.7">720P 标清 (~0.7 GB/h)</option>
          <option :value="1.8">1080P 高清 (~1.8 GB/h)</option>
          <option :value="4.5">1440P 2K (~4.5 GB/h)</option>
          <option :value="7.2">2160P 4K (~7.2 GB/h)</option>
        </select>
      </label>
      <label class="tc-field">
        <span>每月文件下载与开发依赖同步 (GB)</span>
        <input v-model.number="backupSyncGbPerMonth" type="number" min="0" step="1" class="wb-input" />
      </label>
      <label class="tc-field">
        <span>常用节点流量倍率 (如 1 倍 / 2 倍)</span>
        <input v-model.number="multiplier" type="number" min="0.5" max="10" step="0.5" class="wb-input" />
      </label>
      <label class="tc-field">
        <span>安全缓冲余量 (%)</span>
        <input v-model.number="safetyMarginPct" type="number" min="0" max="100" step="5" class="wb-input" />
      </label>
    </div>

    <div class="wb-grid-3 tc-out">
      <div class="tc-stat">
        <span>纯业务基础月耗</span>
        <strong class="tabular-nums">{{ baseMonthlyGb.toFixed(1) }} GB</strong>
      </div>
      <div class="tc-stat">
        <span>折算节点倍率后消耗</span>
        <strong class="tabular-nums">{{ billingMonthlyGb.toFixed(1) }} GB</strong>
      </div>
      <div class="tc-stat tc-stat-main">
        <span>建议预留月度套餐额度</span>
        <strong class="tabular-nums">{{ recommendedQuotaGb }} GB/月</strong>
      </div>
    </div>
    <p class="tc-note">计算假设：网页与文字 AI 交互按约 0.12 GB/小时估算，实际受图片加载、大文件下载、系统更新及服务商计费倍率影响。</p>
  </section>
</template>

<style scoped>
.tc-sub, .tc-note {
  font-size: 13px;
  color: var(--text-secondary);
  margin: 0 0 12px;
}
.tc-note {
  margin: 10px 0 0;
}
.tc-inputs {
  margin-bottom: 14px;
}
.tc-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.tc-stat {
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
.tc-stat strong {
  font-size: 20px;
  color: var(--text-primary);
}
.tc-stat-main {
  background: var(--brand-primary-soft);
  border-color: #B4DBD6;
}
</style>
