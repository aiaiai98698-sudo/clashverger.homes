<script setup lang="ts">
import { brands, clients } from '../../../../data/site-data';
</script>

<template>
  <div class="sm-grid">
    <section class="wb-card">
      <h2 class="wb-widget-h2">核心栏目与专题</h2>
      <ul>
        <li><a href="/">首页：clash订阅软件选型工作台</a></li>
        <li><a href="/software/">订阅软件总览</a> (<a href="/software/windows/">Windows</a> / <a href="/software/macos/">macOS</a> / <a href="/software/android/">Android</a> / <a href="/software/ios/">iOS</a> / <a href="/software/linux/">Linux</a> / <a href="/software/router/">路由器</a>)</li>
        <li><a href="/subscription/">Clash订阅专题</a> (<a href="/subscription/clash-verge-rev/">Clash Verge Rev</a> / <a href="/subscription/mihomo/">Mihomo</a> / <a href="/subscription/format-compatibility/">格式兼容</a> / <a href="/subscription/management/">订阅管理</a>)</li>
        <li><a href="/airports/">综合机场推荐</a> (<a href="/airports/clash-compatible/">Clash兼容</a> / <a href="/airports/value/">性价比</a> / <a href="/airports/iplc-iepl/">专线</a> / <a href="/airports/beginner/">新手</a> / <a href="/airports/multi-device/">多设备</a> / <a href="/airports/backup/">备用</a>)</li>
        <li><a href="/plans/">价格与套餐数据库</a> (<a href="/plans/monthly/">月付</a> / <a href="/plans/yearly/">年付</a> / <a href="/plans/onetime/">一次性</a> / <a href="/plans/ranking/">价格排行榜</a> / <a href="/plans/price-history/">历史价格</a> / <a href="/plans/deals/">优惠码核查</a>)</li>
        <li><a href="/knowledge/">网络百科</a> (<a href="/knowledge/cores/">内核</a> / <a href="/knowledge/protocols/">协议</a> / <a href="/knowledge/formats/">格式</a> / <a href="/knowledge/iepl-iplc/">IEPL/IPLC</a> / <a href="/knowledge/metrics/">性能指标</a> / <a href="/knowledge/vpn-vs-proxy/">VPN区别</a>)</li>
        <li><a href="/troubleshooting/">故障诊断中心</a> (<a href="/troubleshooting/subscription-failed/">订阅失败</a> / <a href="/troubleshooting/node-timeout/">节点超时</a> / <a href="/troubleshooting/tun-mode/">TUN模式</a> / <a href="/troubleshooting/security-privacy/">安全隐私</a>)</li>
        <li><a href="/tools/">10项交互选择工具</a> · <a href="/resources/">实用资源</a> · <a href="/ai/short-drama/">AI短剧与AI漫剧</a> · <a href="/about/">关于本站</a></li>
      </ul>
    </section>

    <section class="wb-card">
      <h2 class="wb-widget-h2">34家机场品牌研究档案</h2>
      <ul class="sm-cols">
        <li v-for="b in brands" :key="b.brandId">
          <a :href="b.canonicalUrl">{{ String(b.displayOrder).padStart(2, '0') }}. {{ b.name }}</a>
          <span v-if="b.archiveStatus === 'historical'"> (历史)</span>
        </li>
      </ul>
    </section>

    <section class="wb-card">
      <h2 class="wb-widget-h2">28款代理客户端档案</h2>
      <ul class="sm-cols">
        <li v-for="c in clients" :key="c.clientId">
          <a :href="c.canonicalUrl">{{ c.name }}</a>
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.sm-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
}
.sm-cols {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 6px 16px;
}
@media (max-width: 768px) {
  .sm-cols {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 480px) {
  .sm-cols {
    grid-template-columns: minmax(0, 1fr);
  }
}
</style>
