<script setup lang="ts">
import { computed } from 'vue';
import { brands, plans, clients, techEntities } from '../../../../data/site-data';

const props = defineProps<{
  mode?: 'pricing' | 'platforms' | 'cores' | 'topology' | 'all';
}>();

const showMode = computed(() => props.mode || 'all');

// Monthly vs Annual Equivalent bar data from verified active brands (first 10 with both monthly & yearly or clear entry)
const activePriceBars = computed(() => {
  const sampleSlugs = ['guangsuyun', 'twilight', 'flycat', 'breezenet', 'dalaoyun', 'xingdaomeng', 'jilianyun', 'speedworld', 'u1s1', 'weitu'];
  return sampleSlugs
    .map((slug) => {
      const b = brands.find((x) => x.brandId === slug);
      if (!b) return null;
      const bPlans = plans.filter((p) => p.brandId === slug && p.dataStatus !== 'historical' && p.inLatestSpecial !== false);
      const monthly = bPlans.filter((p) => p.billingCycle === 'monthly').sort((a, c) => a.priceCny - c.priceCny)[0];
      const yearly = bPlans.filter((p) => p.billingCycle === 'yearly').sort((a, c) => a.priceCny - c.priceCny)[0];
      return {
        brandId: slug,
        name: b.name,
        monthlyPrice: monthly ? monthly.priceCny : null,
        yearlyEquiv: yearly?.monthlyEquivalentCny ?? null,
        yearlyTotal: yearly?.priceCny ?? null,
      };
    })
    .filter((x): x is NonNullable<typeof x> => Boolean(x));
});

const platformCols = ['windows', 'macos', 'android', 'ios', 'linux', 'openwrt'];
const platformLabels: Record<string, string> = {
  windows: 'Windows',
  macos: 'macOS',
  android: 'Android',
  ios: 'iOS',
  linux: 'Linux',
  openwrt: 'OpenWrt',
};
</script>

<template>
  <div class="obs-suite">
    <!-- 1. Pricing Comparison Bar Chart (Zero-Baseline) -->
    <section v-if="showMode === 'all' || showMode === 'pricing'" class="observatory-panel" aria-label="月付与年付折算成本观测图">
      <div class="obs-header">
        <div>
          <span class="obs-tag">数据来源：推广机场品牌清单 V2.2 + 光速云专项资料</span>
          <h2 class="wb-widget-h2">重点品牌月付实付 vs 年付折算月价对照（零基线条形图）</h2>
        </div>
        <span class="obs-wm">整理/制图：clash订阅软件 · clashverger.homes</span>
      </div>
      <p class="observatory-muted">
        说明：条形图严格以 0 元为基线；绿色代表最低月付实际付款金额，琥珀色代表年付总价÷12 折算月价（购买时须一次支付全年总额，不代表可按月购买）。
      </p>

      <div class="observatory-inner obs-svg-scroll">
        <svg width="760" height="320" viewBox="0 0 760 320" role="img" aria-label="重点品牌月付实付与年付折算月价零基线条形图">
          <rect x="0" y="0" width="760" height="320" fill="#172235" rx="6" />
          <!-- Grid lines (0 to 30元) -->
          <g stroke="#29374B" stroke-width="1">
            <line x1="110" y1="30" x2="110" y2="280" />
            <line x1="230" y1="30" x2="230" y2="280" />
            <line x1="350" y1="30" x2="350" y2="280" />
            <line x1="470" y1="30" x2="470" y2="280" />
            <line x1="590" y1="30" x2="590" y2="280" />
            <line x1="710" y1="30" x2="710" y2="280" />
          </g>
          <g fill="#B3C0D1" font-size="11" text-anchor="middle">
            <text x="110" y="298">¥0</text>
            <text x="230" y="298">¥6</text>
            <text x="350" y="298">¥12</text>
            <text x="470" y="298">¥18</text>
            <text x="590" y="298">¥24</text>
            <text x="710" y="298">¥30</text>
          </g>
          <g v-for="(row, idx) in activePriceBars" :key="row.brandId">
            <text x="100" :y="48 + idx * 24" fill="#F1F5F9" font-size="12" text-anchor="end">{{ row.name }}</text>
            <rect
              v-if="row.monthlyPrice !== null"
              x="110"
              :y="37 + idx * 24"
              :width="Math.min(600, row.monthlyPrice * 20)"
              height="8"
              rx="2"
              fill="#54C6A0"
            />
            <text
              v-if="row.monthlyPrice !== null"
              :x="116 + Math.min(600, row.monthlyPrice * 20)"
              :y="45 + idx * 24"
              fill="#54C6A0"
              font-size="10.5"
            >月¥{{ row.monthlyPrice }}</text>
            <rect
              v-if="row.yearlyEquiv !== null"
              x="110"
              :y="47 + idx * 24"
              :width="Math.min(600, row.yearlyEquiv * 20)"
              height="8"
              rx="2"
              fill="#E7B96B"
            />
            <text
              v-if="row.yearlyEquiv !== null"
              :x="116 + Math.min(600, row.yearlyEquiv * 20)"
              :y="55 + idx * 24"
              fill="#E7B96B"
              font-size="10.5"
            >年折¥{{ row.yearlyEquiv }}/月 (付¥{{ row.yearlyTotal }})</text>
          </g>
        </svg>
      </div>

      <div class="wb-table-wrap obs-table-dark">
        <table>
          <thead>
            <tr>
              <th>品牌</th>
              <th>最低月付实付</th>
              <th>年付实付总额</th>
              <th>年付折合月价</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in activePriceBars" :key="row.brandId">
              <td>{{ row.name }}</td>
              <td class="tabular-nums">{{ row.monthlyPrice !== null ? `¥${row.monthlyPrice}` : '无/未知' }}</td>
              <td class="tabular-nums">{{ row.yearlyTotal !== null ? `¥${row.yearlyTotal}/年` : '无/未知' }}</td>
              <td class="tabular-nums">{{ row.yearlyEquiv !== null ? `¥${row.yearlyEquiv}/月` : '—' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- 2. Client x Platform Matrix -->
    <section v-if="showMode === 'all' || showMode === 'platforms'" class="observatory-panel" aria-label="28款客户端平台支持矩阵">
      <div class="obs-header">
        <div>
          <span class="obs-tag">数据来源：通用机场代理客户端大全 V2.0 (28款实体)</span>
          <h2 class="wb-widget-h2">全平台代理客户端支持矩阵</h2>
        </div>
        <span class="obs-wm">整理/制图：clash订阅软件</span>
      </div>
      <div class="wb-table-wrap obs-table-dark">
        <table>
          <thead>
            <tr>
              <th>客户端</th>
              <th v-for="p in platformCols" :key="p">{{ platformLabels[p] }}</th>
              <th>核心引擎</th>
              <th>配置格式</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="c in clients" :key="c.clientId">
              <td><a :href="c.canonicalUrl" class="obs-link">{{ c.name }}</a></td>
              <td v-for="p in platformCols" :key="p" class="obs-center">
                <span v-if="c.platforms.includes(p)" class="obs-dot-ok">支持</span>
                <span v-else class="obs-dot-no">—</span>
              </td>
              <td>{{ c.cores.join(' / ') }}</td>
              <td>{{ c.configFormats.join(' / ') }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- 3. Core x Protocol Matrix -->
    <section v-if="showMode === 'all' || showMode === 'cores'" class="observatory-panel" aria-label="网络内核与协议支持关系">
      <div class="obs-header">
        <div>
          <span class="obs-tag">技术模型：内核 ≠ 客户端 ≠ 订阅格式</span>
          <h2 class="wb-widget-h2">网络内核、协议与配置格式对照表</h2>
        </div>
      </div>
      <div class="wb-table-wrap obs-table-dark">
        <table>
          <thead>
            <tr>
              <th>网络内核</th>
              <th>定位</th>
              <th>原生配置格式</th>
              <th>支持协议范围</th>
              <th>代表客户端与说明</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="core in techEntities.cores" :key="core.id">
              <td><strong>{{ core.name }}</strong></td>
              <td>{{ core.type }}</td>
              <td>{{ core.formats.join(' / ') }}</td>
              <td>{{ core.protocols.join(', ') }}</td>
              <td>{{ core.notes }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- 4. Network Path Principle Diagram -->
    <section v-if="showMode === 'all' || showMode === 'topology'" class="observatory-panel" aria-label="代理连接与专线原理示意图">
      <div class="obs-header">
        <div>
          <span class="obs-tag">图种属性：通用技术原理示意（非任何品牌物理拓扑）</span>
          <h2 class="wb-widget-h2">代理连接链路与 IEPL/IPLC 传输机制原理示意</h2>
        </div>
        <span class="obs-wm">原理示意 · clashverger.homes</span>
      </div>
      <div class="observatory-inner obs-svg-scroll">
        <svg width="760" height="170" viewBox="0 0 760 170" role="img" aria-label="代理网络连接通用技术原理示意图">
          <rect x="0" y="0" width="760" height="170" fill="#172235" rx="6" />
          <g font-size="12" text-anchor="middle">
            <!-- Nodes -->
            <rect x="20" y="45" width="115" height="62" rx="8" fill="#1E2B40" stroke="#8CA9D6" stroke-width="1.5" />
            <text x="77" y="72" fill="#F1F5F9" font-weight="700">1. 用户设备</text>
            <text x="77" y="92" fill="#B3C0D1" font-size="10.5">系统代理 / TUN</text>

            <rect x="170" y="45" width="125" height="62" rx="8" fill="#1E2B40" stroke="#54C6A0" stroke-width="1.5" />
            <text x="232" y="72" fill="#F1F5F9" font-weight="700">2. 客户端与内核</text>
            <text x="232" y="92" fill="#B3C0D1" font-size="10.5">Mihomo / sing-box</text>

            <rect x="330" y="45" width="130" height="62" rx="8" fill="#1E2B40" stroke="#E7B96B" stroke-width="1.5" />
            <text x="395" y="72" fill="#F1F5F9" font-weight="700">3. 入口与传输通道</text>
            <text x="395" y="92" fill="#B3C0D1" font-size="10.5">直连 / 中转 / 专线</text>

            <rect x="495" y="45" width="115" height="62" rx="8" fill="#1E2B40" stroke="#8CA9D6" stroke-width="1.5" />
            <text x="552" y="72" fill="#F1F5F9" font-weight="700">4. 境外落地节点</text>
            <text x="552" y="92" fill="#B3C0D1" font-size="10.5">出口 IP 与地区属性</text>

            <rect x="645" y="45" width="95" height="62" rx="8" fill="#1E2B40" stroke="#54C6A0" stroke-width="1.5" />
            <text x="692" y="72" fill="#F1F5F9" font-weight="700">5. 目标服务</text>
            <text x="692" y="92" fill="#B3C0D1" font-size="10.5">网页 / API / 应用</text>

            <!-- Connectors -->
            <line x1="135" y1="76" x2="170" y2="76" stroke="#8CA9D6" stroke-width="2" />
            <line x1="295" y1="76" x2="330" y2="76" stroke="#54C6A0" stroke-width="2" stroke-dasharray="4 3" />
            <line x1="460" y1="76" x2="495" y2="76" stroke="#E7B96B" stroke-width="2" stroke-dasharray="4 3" />
            <line x1="610" y1="76" x2="645" y2="76" stroke="#8CA9D6" stroke-width="2" />
          </g>
          <text x="20" y="142" fill="#B3C0D1" font-size="11">
            图例：实线表示本地或明确接口；虚线表示具体路径取决于品牌套餐与网络条件。未获公开证据时不推定具体中转城市或物理路由。
          </text>
        </svg>
      </div>
    </section>
  </div>
</template>

<style scoped>
.obs-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 6px;
}
.obs-tag {
  display: inline-block;
  font-size: 11.5px;
  color: var(--obs-ok);
  background: rgba(84, 198, 160, 0.12);
  border: 1px solid rgba(84, 198, 160, 0.35);
  padding: 2px 8px;
  border-radius: 4px;
  margin-bottom: 6px;
}
.obs-wm {
  font-size: 11.5px;
  color: var(--obs-muted);
  opacity: 0.7;
}
.obs-svg-scroll {
  overflow-x: auto;
  margin: 12px 0;
}
.obs-table-dark {
  border-color: var(--obs-border);
  background: var(--obs-panel);
}
.obs-table-dark th {
  background: var(--obs-panel-2);
  color: var(--obs-text);
  border-color: var(--obs-border);
}
.obs-table-dark td {
  color: var(--obs-muted);
  border-color: var(--obs-border);
}
.obs-link {
  color: #7AD7BA;
  font-weight: 600;
}
.obs-center {
  text-align: center !important;
}
.obs-dot-ok {
  color: var(--obs-ok);
  font-weight: 600;
  font-size: 12px;
}
.obs-dot-no {
  color: #64748B;
}
</style>
