<script setup lang="ts">
import { brands, clients, evidence } from '../../../../data/site-data';
import GuangsuyunPlanCards from './GuangsuyunPlanCards.vue';
import SubscriptionCompatibilityLookup from './SubscriptionCompatibilityLookup.vue';

const spotlightClients = [
  clients.find((c) => c.clientId === 'clash-verge-rev'),
  clients.find((c) => c.clientId === 'flclash'),
  clients.find((c) => c.clientId === 'clash-mi'),
  clients.find((c) => c.clientId === 'shadowrocket'),
  clients.find((c) => c.clientId === 'stash'),
  clients.find((c) => c.clientId === 'v2rayn'),
  clients.find((c) => c.clientId === 'hiddify'),
  clients.find((c) => c.clientId === 'openclash'),
].filter((c): c is NonNullable<typeof c> => Boolean(c));

const platformShortcuts = [
  { name: 'Windows 客户端', count: clients.filter((c) => c.platforms.includes('windows')).length, link: '/software/windows/' },
  { name: 'macOS 客户端', count: clients.filter((c) => c.platforms.includes('macos')).length, link: '/software/macos/' },
  { name: 'Android 客户端', count: clients.filter((c) => c.platforms.includes('android')).length, link: '/software/android/' },
  { name: 'iOS / iPadOS', count: clients.filter((c) => c.platforms.includes('ios')).length, link: '/software/ios/' },
  { name: 'Linux 客户端', count: clients.filter((c) => c.platforms.includes('linux')).length, link: '/software/linux/' },
  { name: '路由器 / OpenWrt', count: clients.filter((c) => c.platforms.includes('openwrt')).length, link: '/software/router/' },
];

const featuredBrands = brands.slice(0, 8);
</script>

<template>
  <div class="hw-root">
    <!-- 2. Compact Editorial Workbench Intro (No giant marketing hero) -->
    <section class="wb-card hw-intro">
      <div class="hw-intro-grid">
        <div>
          <div class="hw-kicker">订阅软件选型工作台 · 独立中文研究平台</div>
          <h1 class="hw-h1">Clash订阅软件推荐：先选对软件，再选适合的订阅服务</h1>
          <p class="hw-lead">
            本站专注 Clash 客户端选型、Mihomo 与 sing-box 内核解析、订阅格式兼容性、机场真实支付成本及网络故障排查。
            不冒充任何软件或机场官方项目，商业推广位与客观数据口径严格分离。
          </p>
          <div class="hw-actions">
            <a href="/tools/client-selector/" class="wb-btn wb-btn-primary">打开客户端选型工作台</a>
            <a href="/brands/guangsuyun/" class="wb-btn wb-btn-outline">光速云万字旗舰评测</a>
            <a href="/tools/plan-filter/" class="wb-btn wb-btn-outline">套餐预算筛选器</a>
          </div>
        </div>
        <div class="hw-pipeline">
          <div class="hw-pipe-title">八层研究与消费决策模型</div>
          <ol class="hw-pipe-list">
            <li><strong>设备平台</strong>：Windows / macOS / Android / iOS / Linux / OpenWrt</li>
            <li><strong>客户端与内核</strong>：区分图形客户端、Mihomo / sing-box / Xray 内核</li>
            <li><strong>协议与订阅格式</strong>：VLESS / Trojan / SS 与 Clash YAML / JSON</li>
            <li><strong>品牌与套餐</strong>：34 家品牌实付月付、年付折算与一次性总量</li>
            <li><strong>证据与条件</strong>：核对 23 份原始实测截图与冲突台账后决策</li>
          </ol>
        </div>
      </div>
    </section>

    <!-- 3. Device & Client Selection Workbench -->
    <section class="hw-section">
      <div class="hw-sec-head">
        <div>
          <h2>设备平台与客户端选型工作台</h2>
          <p>收录 28 款独立客户端档案，明确区分开源免费软件、App Store 付费工具与机场自研客户端。</p>
        </div>
        <a href="/software/">查看全部 28 款客户端 →</a>
      </div>

      <div class="hw-platform-bar">
        <a v-for="p in platformShortcuts" :key="p.link" :href="p.link" class="hw-plat-pill">
          <span>{{ p.name }}</span>
          <span class="wb-badge tabular-nums">{{ p.count }}款</span>
        </a>
      </div>

      <div class="wb-grid-4">
        <article v-for="c in spotlightClients" :key="c.clientId" class="wb-card hw-client-card">
          <div class="hw-client-top">
            <a :href="c.canonicalUrl" class="hw-client-name">{{ c.name }}</a>
            <span class="wb-badge wb-badge-primary">已核对入口</span>
          </div>
          <div class="hw-client-meta">
            <span><strong>平台：</strong>{{ c.platforms.join(' / ') }}</span>
            <span><strong>内核：</strong>{{ c.cores.join(' / ') }}</span>
            <span><strong>格式：</strong>{{ c.configFormats.join(' / ') }}</span>
          </div>
        </article>
      </div>
    </section>

    <!-- 4. Guangsuyun Primary Recommended Service -->
    <section class="hw-section">
      <div class="hw-sec-head">
        <div>
          <h2>第一主推订阅服务：光速云专项核验数据</h2>
          <p>本站商业主推品牌，公开披露推广关系；固定展示月付、年付与一次性四档明确套餐。</p>
        </div>
        <a href="/brands/guangsuyun/">阅读光速云完整评测与实测解读 →</a>
      </div>
      <GuangsuyunPlanCards />
    </section>

    <!-- 5. Client Compatibility Workbench -->
    <section class="hw-section">
      <div class="hw-sec-head">
        <div>
          <h2>客户端与订阅兼容性工作台</h2>
          <p>购买前先核对机场套餐是否提供第三方 Clash 订阅，避免“仅支持专属客户端”造成购买错配。</p>
        </div>
        <a href="/subscription/format-compatibility/">订阅格式兼容百科 →</a>
      </div>
      <SubscriptionCompatibilityLookup />
    </section>

    <!-- 6. Airport Plan Price Database Preview -->
    <section class="hw-section">
      <div class="hw-sec-head">
        <div>
          <h2>机场推荐顺序与套餐价格数据库（34家品牌 / 231条价格记录）</h2>
          <p>商业展示顺序与客观预算筛选严格分离；以下展示前 8 位重点推荐品牌摘要。</p>
        </div>
        <div class="hw-sec-links">
          <a href="/airports/">机场推荐专栏</a>
          <span>·</span>
          <a href="/plans/ranking/">客观价格排行榜</a>
          <span>·</span>
          <a href="/brands/">全部 34 家数据库</a>
        </div>
      </div>

      <div class="wb-card">
        <div class="wb-table-wrap">
          <table>
            <thead>
              <tr>
                <th>展示序</th>
                <th>品牌</th>
                <th>研究定位</th>
                <th>客户端与订阅条件</th>
                <th>线路与协议资料</th>
                <th>档案详情</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="b in featuredBrands" :key="b.brandId">
                <td class="tabular-nums">{{ String(b.displayOrder).padStart(2, '0') }}</td>
                <td>
                  <a :href="b.canonicalUrl"><strong>{{ b.name }}</strong></a>
                  <span v-if="b.displayOrder === 1" class="wb-badge wb-badge-primary" style="margin-left: 4px;">第一主推</span>
                </td>
                <td>{{ b.researchFocus }}</td>
                <td>{{ b.clientSupportSummary }}</td>
                <td>{{ b.networkSummary }}</td>
                <td><a :href="b.canonicalUrl">查看档案</a></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- 7 & 8. Software Tech Knowledge & Latest Troubleshooting Solutions -->
    <section class="hw-section">
      <div class="wb-grid-2">
        <div class="wb-card">
          <div class="hw-col-head">
            <h2>软件与网络技术知识</h2>
            <a href="/knowledge/">进入网络百科 →</a>
          </div>
          <ul class="hw-link-list">
            <li><a href="/subscription/mihomo/">Clash、Clash Verge Rev 与 Mihomo 内核关系详解</a></li>
            <li><a href="/knowledge/protocols/">VLESS、Trojan、Shadowsocks 与 Hysteria 2 协议区别</a></li>
            <li><a href="/knowledge/iepl-iplc/">IEPL 与 IPLC 专线是什么？如何看待标称 2.5Gbps 带宽</a></li>
            <li><a href="/knowledge/metrics/">如何读懂测速图中的 TLS RTT、HTTPS 延迟与 MB/s 换算</a></li>
            <li><a href="/knowledge/vpn-vs-proxy/">VPN 软件与机场代理客户端的本质区别与付费口径</a></li>
          </ul>
        </div>
        <div class="wb-card">
          <div class="hw-col-head">
            <h2>常见故障解决方案</h2>
            <a href="/troubleshooting/">打开故障诊断助手 →</a>
          </div>
          <ul class="hw-link-list">
            <li><a href="/troubleshooting/subscription-failed/">订阅更新失败、提示超时或 YAML 解析错误排查清单</a></li>
            <li><a href="/troubleshooting/node-timeout/">节点全部显示超时：系统时间误差与内核版本兼容检查</a></li>
            <li><a href="/troubleshooting/tun-mode/">TUN 虚拟网卡无法启动或与企业 VPN/加速器冲突处理</a></li>
            <li><a href="/troubleshooting/system-proxy/">关闭软件后浏览器仍断网：系统代理端口残留恢复方案</a></li>
            <li><a href="/troubleshooting/security-privacy/">识别假冒 Clash 下载站点、保护订阅链接隐私与退款避坑</a></li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 9. Risk & Evidence + 10. Extended Resources -->
    <section class="hw-section">
      <div class="wb-grid-2">
        <div class="wb-card">
          <div class="hw-col-head">
            <h2>实测证据与数据冲突治理</h2>
            <a href="/tools/evidence-coverage/">查询 34 家完整度 →</a>
          </div>
          <p class="hw-p">
            本站已归档 <strong>{{ evidence.length }} 份原始测试截图</strong>（包含 2026-08-11 批次 16 家测速 PNG、2026-07-18 无忧链接双图及 2026-08-19 光速云 5 张三网测速/流媒体解锁图）。
            所有历史档案（4家）均已剔除出现行价格榜，并公开登记 11 项跨资料冲突说明。
          </p>
          <div class="hw-actions">
            <a href="/plans/price-history/" class="wb-btn wb-btn-outline">历史档案与价格快照</a>
            <a href="/about/" class="wb-btn wb-btn-outline">查看资料审计规范</a>
          </div>
        </div>
        <div class="wb-card">
          <div class="hw-col-head">
            <h2>扩展实用资源与 AI 专题</h2>
            <a href="/resources/">浏览全部资源库 →</a>
          </div>
          <p class="hw-p">
            在不稀释 Clash 客户端核心定位的前提下，整合 45 款 AI 工具使用条件、48 份合法免费网络/建站/开源资源，以及独立的 AI 短剧与 AI 漫剧制作工作流专题。
          </p>
          <div class="hw-actions">
            <a href="/resources/ai-tools/" class="wb-btn wb-btn-outline">45款AI工具库</a>
            <a href="/resources/free/" class="wb-btn wb-btn-outline">48份免费资源</a>
            <a href="/ai/short-drama/" class="wb-btn wb-btn-outline">AI短剧专题与成本工具</a>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.hw-root {
  display: flex;
  flex-direction: column;
  gap: 24px;
}
.hw-intro {
  padding: 20px 24px;
}
@media (max-width: 640px) {
  .hw-intro {
    padding: 16px;
  }
}
.hw-intro-grid {
  display: grid;
  grid-template-columns: 1.35fr 1fr;
  gap: 20px;
  align-items: center;
}
@media (max-width: 900px) {
  .hw-intro-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}
.hw-kicker {
  font-size: 12.5px;
  font-weight: 700;
  color: var(--brand-primary);
  margin-bottom: 6px;
}
.hw-h1 {
  font-size: 26px;
  line-height: 1.3;
  margin: 0 0 10px;
}
.hw-lead {
  margin: 0 0 14px;
  font-size: 15px;
  color: var(--text-secondary);
}
.hw-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.hw-pipeline {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 14px 16px;
}
.hw-pipe-title {
  font-size: 13px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
}
.hw-pipe-list {
  margin: 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 13px;
  color: var(--text-secondary);
}
.hw-section {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.hw-sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 8px;
}
.hw-sec-head h2 {
  margin: 0 0 2px;
  font-size: 20px;
  border: none;
  padding: 0;
}
.hw-sec-head p {
  margin: 0;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.hw-sec-links {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  font-size: 13.5px;
}
.hw-platform-bar {
  display: grid;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: 8px;
}
@media (max-width: 960px) {
  .hw-platform-bar {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}
@media (max-width: 520px) {
  .hw-platform-bar {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
.hw-plat-pill {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 10px 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 13.5px;
  font-weight: 600;
  color: var(--text-primary);
}
.hw-plat-pill:hover {
  border-color: var(--brand-primary);
  color: var(--brand-primary);
  text-decoration: none;
}
.hw-client-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.hw-client-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.hw-client-name {
  font-weight: 700;
  font-size: 15px;
  color: var(--text-primary);
}
.hw-client-meta {
  display: flex;
  flex-direction: column;
  gap: 3px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.hw-col-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}
.hw-col-head h2 {
  margin: 0;
  font-size: 18px;
  border: none;
  padding: 0;
}
.hw-link-list {
  margin: 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: 7px;
  font-size: 14px;
}
.hw-p {
  margin: 0 0 12px;
  font-size: 14px;
  color: var(--text-secondary);
}
</style>
