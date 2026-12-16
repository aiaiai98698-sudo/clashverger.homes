<script setup lang="ts">
import { computed, ref } from 'vue';

const symptom = ref('sub_fail');
const platform = ref('windows');
const mode = ref('system_proxy');

interface StepItem {
  step: string;
  action: string;
  safety: string;
}

const plansBySymptom: Record<string, { title: string; cause: string; guideLink: string; steps: StepItem[] }> = {
  sub_fail: {
    title: '订阅更新失败 / 拉取提示超时或格式错误',
    cause: '常见原因包括订阅链接过期、客户端与订阅格式不匹配（如把 sing-box JSON 导入 Clash）、系统代理循环拦截拉取请求或上游域名临时阻断。',
    guideLink: '/troubleshooting/subscription-failed/',
    steps: [
      { step: '1. 备份旧配置', action: '先在客户端导出或保留当前可连通的 Profiles 备份，避免更新失败后丢失本地分流规则。', safety: '不要在未知网页在线转换器粘贴含 token 的私人订阅。' },
      { step: '2. 核对软件与格式', action: '确认所用客户端支持机场提供的订阅格式（Clash YAML vs URI/Base64 vs sing-box JSON）。', safety: '切勿下载非官方渠道的所谓“专用解锁版”。' },
      { step: '3. 临时直连拉取', action: '先关闭系统代理与 TUN，仅用本地基础网络测试是否能获取订阅文本；若上游域名需代理更新，可切换允许经当前节点更新配置。', safety: '验证后再恢复所需网络规则。' },
    ],
  },
  node_timeout: {
    title: '节点测速显示超时 / TLS 握手失败',
    cause: '本地设备时间误差超过 90 秒、套餐流量已用尽或到期、单节点临时维护、或协议版本与内核不兼容（如旧 Clash 核心加载 VLESS）。',
    guideLink: '/troubleshooting/node-timeout/',
    steps: [
      { step: '1. 校准系统时间', action: '检查操作系统时区与网络时间同步（误差需控制在 30 秒内，VMess/TLS 对时间极其敏感）。', safety: '只使用系统自带 NTP 同步。' },
      { step: '2. 核对内核与协议', action: '若服务商提供 VLESS 或 Hysteria 2，确保客户端使用的是 Mihomo / sing-box / Xray 新内核而非已停止维护的旧 Clash 内核。', safety: '对比官方发布页版本号。' },
      { step: '3. 切换地区与测速验证', action: '尝试更换同套餐其他地区节点；若全部节点均超时，登录官网核对套餐到期时间与剩余流量。', safety: '不要将单次节点波动直接等同于品牌跑路。' },
    ],
  },
  connected_no_net: {
    title: '显示已连接但网页打不开 / DNS 解析异常',
    cause: '多款代理软件同时开启抢占端口、系统代理残留失效端口、或 Fake-IP 与本地内网/校园网 DNS 冲突。',
    guideLink: '/troubleshooting/dns-failure/',
    steps: [
      { step: '1. 排查多客户端冲突', action: '确保同一时间仅运行一款代理客户端（关闭浏览器代理插件、系统 VPN 或其他客户端后台进程）。', safety: '保留一款主用客户端即可。' },
      { step: '2. 检查系统代理端口', action: '确认系统代理地址 127.0.0.1 与客户端监听端口（如 7897/7890）一致；若异常可先关闭系统代理并重启软件。', safety: '退出软件前优先通过界面开关关闭系统代理。' },
      { step: '3. 核查 TUN 与 DNS 接管', action: '若开启 TUN 模式，检查虚拟网卡是否正常建立、Fake-IP 缓存是否需要刷新。', safety: '不要随意关闭系统防火墙作为排错手段。' },
    ],
  },
  tun_conflict: {
    title: 'TUN 模式开启失败 / 无法接管应用流量',
    cause: '缺少管理员/系统服务权限（Windows Service 模式未安装、macOS 系统扩展未授权）、或与其他虚拟网卡（Docker/企业VPN/加速器）路由冲突。',
    guideLink: '/troubleshooting/tun-mode/',
    steps: [
      { step: '1. 核查运行权限', action: 'Windows 下优先启用 Clash Verge Rev 服务模式（Service Mode）或以管理员权限验证；macOS 检查授权弹窗。', safety: '仅对从官方 GitHub 核验签名的客户端授予服务权限。' },
      { step: '2. 排除双虚拟网卡冲突', action: '检查是否同时开启了游戏加速器、企业 VPN 或另一款 TUN 客户端，先关闭其虚拟网卡后再试。', safety: '做好原网络路由配置记录以便回滚。' },
    ],
  },
};

const currentPlan = computed(() => plansBySymptom[symptom.value]);
</script>

<template>
  <section class="wb-card" aria-label="网络故障诊断助手">
    <h2 class="wb-widget-h2" style="margin: 0 0 6px;">网络故障诊断助手（分层自检流程）</h2>
    <p class="da-sub">按故障现象、设备系统与代理接管模式提供分步排查建议，优先保护本地原始配置与凭据安全。</p>

    <div class="wb-grid-3 da-controls">
      <label class="da-field">
        <span>故障现象</span>
        <select v-model="symptom" class="wb-select">
          <option value="sub_fail">订阅更新失败 / 无法导入</option>
          <option value="node_timeout">节点连接超时 / 全部无响应</option>
          <option value="connected_no_net">显示已连接但网页打不开</option>
          <option value="tun_conflict">TUN 模式开启失败 / 路由冲突</option>
        </select>
      </label>
      <label class="da-field">
        <span>当前设备平台</span>
        <select v-model="platform" class="wb-select">
          <option value="windows">Windows</option>
          <option value="macos">macOS</option>
          <option value="android">Android</option>
          <option value="ios">iOS / iPadOS</option>
          <option value="openwrt">OpenWrt 路由器</option>
        </select>
      </label>
      <label class="da-field">
        <span>当前接管模式</span>
        <select v-model="mode" class="wb-select">
          <option value="system_proxy">系统代理 (HTTP/SOCKS)</option>
          <option value="tun">TUN 虚拟网卡模式</option>
          <option value="router">路由器透明代理</option>
        </select>
      </label>
    </div>

    <div class="da-result">
      <div class="da-result-head">
        <strong>{{ currentPlan.title }}</strong>
        <a :href="currentPlan.guideLink">查看完整专题指南 →</a>
      </div>
      <p class="da-cause"><strong>常见成因：</strong>{{ currentPlan.cause }}</p>
      <p v-if="platform === 'openwrt' || mode === 'router'" class="da-router-warn">
        路由器提示：修改 OpenWrt firewall4 / dnsmasq 配置前，请先备份当前配置以便异常时回滚，切勿直接执行来历不明的远程脚本。
      </p>
      <div class="da-steps">
        <div v-for="s in currentPlan.steps" :key="s.step" class="da-step">
          <div class="da-step-title">{{ s.step }}</div>
          <p>{{ s.action }}</p>
          <div class="da-step-safe">安全边界：{{ s.safety }}</div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.da-sub {
  margin: 0 0 12px;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.da-controls {
  margin-bottom: 14px;
}
.da-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  color: var(--text-secondary);
}
.da-result {
  background: var(--bg-page);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 14px;
}
.da-result-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 8px;
}
.da-cause {
  margin: 0 0 10px;
  font-size: 13.5px;
}
.da-router-warn {
  margin: 0 0 10px;
  padding: 8px 10px;
  background: var(--risk-red-soft);
  border: 1px solid #E4B9B4;
  border-radius: 6px;
  font-size: 13px;
  color: var(--risk-red);
}
.da-steps {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.da-step {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  padding: 10px 12px;
}
.da-step-title {
  font-weight: 700;
  font-size: 14px;
  color: var(--brand-primary);
}
.da-step p {
  margin: 4px 0;
  font-size: 13.5px;
}
.da-step-safe {
  font-size: 12px;
  color: var(--text-secondary);
}
</style>
