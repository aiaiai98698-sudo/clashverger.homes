<script setup lang="ts">
import { computed, defineAsyncComponent, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue';
import { useData, useRoute } from 'vitepress';
import { brands, clients, statusLabelZh } from '../../../data/site-data';

const PagefindSearchModal = defineAsyncComponent(() => import('./components/PagefindSearchModal.vue'));

const { frontmatter, page, theme } = useData();
const route = useRoute();

const searchOpen = ref(false);
const mobileMenuOpen = ref(false);
const expandedMobileGroup = ref<string | null>(null);
const activeTocSlug = ref('');
const domHeaders = ref<Array<{ title: string; slug: string; level: number }>>([]);

const isHome = computed(() => frontmatter.value.layout === 'home');
const is404 = computed(() => page.value.isNotFound);

const navItems = computed(() => theme.value.nav || []);

function toggleMobileGroup(text: string) {
  expandedMobileGroup.value = expandedMobileGroup.value === text ? null : text;
}

function isNavActive(link: string): boolean {
  const path = route.path;
  if (link === '/') return path === '/';
  return path.startsWith(link);
}

const formattedDate = computed(() => {
  const raw = frontmatter.value.dateModified || frontmatter.value.datePublished;
  if (!raw) return '2026-12-16';
  return String(raw).slice(0, 10);
});

const statusBadgeText = computed(() => {
  const st = frontmatter.value.dataStatus;
  if (!st) return '';
  return statusLabelZh[st] || st;
});

const breadcrumbs = computed(() => {
  const segLabels: Record<string, string> = {
    software: '订阅软件',
    subscription: 'Clash订阅',
    airports: '机场推荐',
    brands: '品牌数据库',
    clients: '客户端档案',
    plans: '价格与套餐',
    knowledge: '网络百科',
    troubleshooting: '故障诊断',
    tools: '选择工具',
    resources: '实用资源',
    ai: 'AI专题',
    'short-drama': 'AI短剧与AI漫剧',
    about: '关于与纠错',
    sitemap: '网站地图',
    search: '全站搜索',
  };
  const parts = route.path.split('/').filter(Boolean);
  const crumbs = [{ name: '首页', path: '/' }];
  let acc = '';
  parts.forEach((p, idx) => {
    acc += `/${p}`;
    const isLast = idx === parts.length - 1;
    crumbs.push({
      name: isLast ? (page.value.title || segLabels[p] || p) : (segLabels[p] || p),
      path: `${acc}/`,
    });
  });
  return crumbs;
});

const headers = computed(() => {
  if (domHeaders.value.length > 0) return domHeaders.value;
  const raw = page.value.headers || [];
  const flat: Array<{ title: string; slug: string; level: number }> = [];
  for (const h of raw) {
    flat.push({ title: h.title, slug: h.slug, level: h.level });
    if (h.children) {
      for (const ch of h.children) {
        flat.push({ title: ch.title, slug: ch.slug, level: ch.level });
      }
    }
  }
  return flat;
});

function collectDomHeaders() {
  if (typeof document === 'undefined' || isHome.value || is404.value) {
    domHeaders.value = [];
    return;
  }
  const container = document.getElementById('main-content');
  if (!container) {
    domHeaders.value = [];
    return;
  }
  const nodes = Array.from(container.querySelectorAll('h2[id], h3[id]'));
  const list: Array<{ title: string; slug: string; level: number }> = [];
  for (const el of nodes) {
    if (el.closest('.wb-doc-provenance') || el.closest('.observatory-panel')) continue;
    const clone = el.cloneNode(true) as HTMLElement;
    clone.querySelectorAll('.header-anchor').forEach((a) => a.remove());
    const title = (clone.textContent || '').replace(/\u200B/g, '').trim();
    if (!title || !el.id) continue;
    list.push({
      title,
      slug: el.id,
      level: el.tagName === 'H2' ? 2 : 3,
    });
  }
  domHeaders.value = list;
}

const sidebarSections = [
  {
    title: '设备与客户端选型',
    links: [
      { text: '订阅软件总览 (28款)', link: '/software/' },
      { text: 'Windows 客户端', link: '/software/windows/' },
      { text: 'macOS 客户端', link: '/software/macos/' },
      { text: 'Android 客户端', link: '/software/android/' },
      { text: 'iOS / iPadOS 客户端', link: '/software/ios/' },
      { text: 'Linux 与路由器', link: '/software/router/' },
      { text: 'Clash Verge Rev 档案', link: '/clients/clash-verge-rev/' },
      { text: 'Shadowrocket 档案', link: '/clients/shadowrocket/' },
    ],
  },
  {
    title: 'Clash 订阅与原理',
    links: [
      { text: 'Clash 订阅知识总览', link: '/subscription/' },
      { text: 'Mihomo 内核解析', link: '/subscription/mihomo/' },
      { text: '订阅格式兼容性', link: '/subscription/format-compatibility/' },
      { text: '代理协议与传输', link: '/knowledge/protocols/' },
      { text: 'IEPL 与 IPLC 专线', link: '/knowledge/iepl-iplc/' },
      { text: '订阅更新与节点超时', link: '/troubleshooting/node-timeout/' },
    ],
  },
  {
    title: '品牌研究与消费决策',
    links: [
      { text: '第一主推：光速云旗舰评测', link: '/brands/guangsuyun/' },
      { text: '34家机场品牌数据库', link: '/brands/' },
      { text: '综合机场推荐榜单', link: '/airports/' },
      { text: '套餐预算筛选器', link: '/tools/plan-filter/' },
      { text: '订阅兼容性查询', link: '/tools/compatibility/' },
      { text: '事实证据完整度查询', link: '/tools/evidence-coverage/' },
    ],
  },
];

const aiDeepItems = [
  { text: 'ChatGPT 使用指南与条件', link: '/ai/tools/chatgpt/' },
  { text: 'Claude 使用指南与条件', link: '/ai/tools/claude/' },
  { text: 'Gemini 使用指南与条件', link: '/ai/tools/gemini/' },
  { text: 'DeepSeek 使用指南与条件', link: '/ai/tools/deepseek/' },
  { text: 'Kimi 使用指南与条件', link: '/ai/tools/kimi/' },
  { text: 'Google Antigravity 指南', link: '/ai/tools/antigravity/' },
  { text: 'OpenAI Codex 指南', link: '/ai/tools/codex/' },
  { text: 'Runway 视频创作指南', link: '/ai/tools/runway/' },
  { text: '可灵AI 创作指南', link: '/ai/tools/kling-ai/' },
  { text: '即梦AI 创作指南', link: '/ai/tools/jimeng/' },
];

const pager = computed(() => {
  const path = route.path;
  if (isHome.value || is404.value || path === '/search/' || path === '/sitemap/' || path === '/about/') {
    return { prev: null, next: null };
  }
  let series: Array<{ text: string; link: string }> = [];
  if (path.startsWith('/brands/') && path !== '/brands/') {
    series = brands.map((b) => ({ text: `${b.name} 品牌档案`, link: `/brands/${b.brandId}/` }));
  } else if (path.startsWith('/clients/') && path !== '/clients/') {
    series = clients.map((c) => ({ text: `${c.name} 客户端指南`, link: `/clients/${c.clientId}/` }));
  } else if (path.startsWith('/ai/tools/') && path !== '/ai/tools/') {
    series = aiDeepItems;
  } else {
    for (const navItem of navItems.value as Array<{ link: string; items?: Array<{ text: string; link: string }> }>) {
      if (navItem.items && navItem.items.some((s) => s.link === path)) {
        series = navItem.items;
        break;
      }
    }
  }
  const idx = series.findIndex((s) => s.link === path);
  if (idx === -1) return { prev: null, next: null };
  return {
    prev: idx > 0 ? series[idx - 1] : null,
    next: idx < series.length - 1 ? series[idx + 1] : null,
  };
});

function updateActiveTocHeading() {
  if (typeof window === 'undefined') return;
  const items = headers.value;
  if (!items.length) {
    activeTocSlug.value = '';
    return;
  }
  const atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 8;
  if (atBottom) {
    activeTocSlug.value = items[items.length - 1].slug;
    return;
  }
  let current = items[0].slug;
  const threshold = 110;
  for (const h of items) {
    const el = document.getElementById(h.slug);
    if (el && el.getBoundingClientRect().top <= threshold) {
      current = h.slug;
    }
  }
  activeTocSlug.value = current;
}

function enhanceCodeBlocks() {
  if (typeof document === 'undefined') return;
  const root = document.getElementById('main-content');
  if (!root) return;
  root.querySelectorAll('pre').forEach((pre) => {
    if (pre.querySelector('.wb-copy-btn')) return;
    const codeText = (pre.querySelector('code')?.textContent ?? pre.textContent ?? '').trimEnd();
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'wb-copy-btn';
    btn.setAttribute('aria-label', '复制代码');
    btn.textContent = '复制';
    btn.addEventListener('click', async () => {
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          await navigator.clipboard.writeText(codeText);
        } else {
          const ta = document.createElement('textarea');
          ta.value = codeText;
          ta.style.position = 'fixed';
          ta.style.opacity = '0';
          document.body.appendChild(ta);
          ta.select();
          document.execCommand('copy');
          document.body.removeChild(ta);
        }
        btn.textContent = '已复制';
        btn.classList.add('copied');
        window.setTimeout(() => {
          btn.textContent = '复制';
          btn.classList.remove('copied');
        }, 1800);
      } catch {
        btn.textContent = '请手动复制';
      }
    });
    pre.appendChild(btn);
  });
}

function handleShortcut(e: KeyboardEvent) {
  if (e.key === 'Escape' && mobileMenuOpen.value) {
    mobileMenuOpen.value = false;
    return;
  }
  if ((e.key === '/' || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) && !searchOpen.value) {
    const tag = (e.target as HTMLElement)?.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    e.preventDefault();
    searchOpen.value = true;
  }
}

watch(
  () => route.path,
  async () => {
    mobileMenuOpen.value = false;
    await nextTick();
    collectDomHeaders();
    enhanceCodeBlocks();
    updateActiveTocHeading();
  }
);

onMounted(() => {
  window.addEventListener('keydown', handleShortcut);
  window.addEventListener('scroll', updateActiveTocHeading, { passive: true });
  collectDomHeaders();
  enhanceCodeBlocks();
  updateActiveTocHeading();
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleShortcut);
  window.removeEventListener('scroll', updateActiveTocHeading);
});
</script>

<template>
  <div class="wb-root">
    <a href="#main-content" class="wb-sr-only">跳至主要内容</a>

    <header class="wb-header">
      <div class="wb-header-inner">
        <a href="/" class="wb-brand">
          <img src="/brand-mark.svg" alt="clash订阅软件标志" width="32" height="32" />
          <span class="wb-brand-name">clash订阅软件</span>
          <span class="wb-brand-domain">clashverger.homes</span>
        </a>

        <nav class="wb-nav" aria-label="主导航">
          <div v-for="item in navItems" :key="item.text" class="wb-nav-item">
            <a
              :href="item.link"
              class="wb-nav-trigger"
              :class="{ active: isNavActive(item.link) }"
              :aria-haspopup="item.items ? 'true' : undefined"
            >
              <span>{{ item.text }}</span>
              <svg
                v-if="item.items && item.items.length"
                class="wb-nav-caret"
                width="12"
                height="12"
                viewBox="0 0 12 12"
                fill="none"
                aria-hidden="true"
              >
                <path d="M3 4.5L6 7.5L9 4.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </a>
            <div v-if="item.items && item.items.length" class="wb-dropdown">
              <a
                v-for="sub in item.items"
                :key="sub.link"
                :href="sub.link"
                :class="{ active: route.path === sub.link }"
              >
                {{ sub.text }}
              </a>
            </div>
          </div>
        </nav>

        <div class="wb-header-actions">
          <button type="button" class="wb-search-btn" aria-label="打开全站搜索" @click="searchOpen = true">
            <span>全站搜索</span>
            <kbd class="wb-search-kbd">/</kbd>
          </button>
          <button
            type="button"
            class="wb-mobile-toggle"
            :aria-expanded="mobileMenuOpen"
            aria-label="切换导航菜单"
            @click="mobileMenuOpen = !mobileMenuOpen"
          >
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true">
              <path v-if="!mobileMenuOpen" d="M3 5h14M3 10h14M3 15h14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" />
              <path v-else d="M5 5l10 10M15 5L5 15" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" />
            </svg>
          </button>
        </div>
      </div>

      <div v-if="mobileMenuOpen" class="wb-mobile-drawer">
        <div v-for="item in navItems" :key="item.text" class="wb-mobile-group">
          <div class="wb-mobile-group-head">
            <a :href="item.link" class="wb-mobile-group-link" @click="mobileMenuOpen = false">{{ item.text }}</a>
            <button
              v-if="item.items && item.items.length"
              type="button"
              class="wb-mobile-expand"
              :aria-expanded="expandedMobileGroup === item.text"
              @click="toggleMobileGroup(item.text)"
            >
              {{ expandedMobileGroup === item.text ? '收起' : '展开' }}
            </button>
          </div>
          <div v-if="expandedMobileGroup === item.text && item.items" class="wb-mobile-sublinks">
            <a v-for="sub in item.items" :key="sub.link" :href="sub.link" @click="mobileMenuOpen = false">
              {{ sub.text }}
            </a>
          </div>
        </div>
      </div>
    </header>

    <div class="wb-shell">
      <main v-if="is404" id="main-content" class="wb-main-article vp-doc">
        <h1>404 — 页面未找到</h1>
        <p>您访问的地址可能已迁移或尚未收录。建议通过以下入口继续查找：</p>
        <div class="wb-card" style="margin-top: 16px;">
          <h2 class="wb-widget-h2">快捷导航恢复入口</h2>
          <ul>
            <li><a href="/">返回 clash订阅软件 选型工作台首页</a></li>
            <li><a href="/software/">浏览 28 款代理客户端档案</a></li>
            <li><a href="/brands/guangsuyun/">查看第一主推：光速云旗舰评测</a></li>
            <li><a href="/sitemap/">查看全站 HTML 网站地图</a></li>
          </ul>
        </div>
      </main>

      <main v-else-if="isHome" id="main-content" class="wb-home-main" data-pagefind-body>
        <div class="vp-doc">
          <Content />
        </div>
      </main>

      <div v-else class="wb-doc-grid" :class="{ 'wb-doc-grid-no-toc': headers.length === 0 }">
        <aside class="wb-left-sidebar" aria-label="工作台知识导航" data-pagefind-ignore>
          <div v-for="sec in sidebarSections" :key="sec.title" class="wb-sidebar-section">
            <h2 class="wb-sidebar-title">{{ sec.title }}</h2>
            <ul class="wb-sidebar-links">
              <li v-for="lnk in sec.links" :key="lnk.link">
                <a :href="lnk.link" :class="{ active: route.path === lnk.link }">{{ lnk.text }}</a>
              </li>
            </ul>
          </div>
        </aside>

        <main id="main-content" class="wb-main-article vp-doc" :data-pagefind-body="route.path !== '/search/' ? '' : undefined">
          <nav class="wb-breadcrumb" aria-label="面包屑导航" data-pagefind-ignore>
            <template v-for="(c, idx) in breadcrumbs" :key="c.path">
              <span v-if="idx > 0" aria-hidden="true">/</span>
              <a v-if="idx < breadcrumbs.length - 1" :href="c.path">{{ c.name }}</a>
              <span v-else aria-current="page">{{ c.name }}</span>
            </template>
          </nav>

          <div class="wb-meta-bar">
            <span class="wb-badge wb-badge-primary">{{ frontmatter.categoryLabel || '技术研究档案' }}</span>
            <span v-if="statusBadgeText" class="wb-badge" :class="frontmatter.dataStatus === 'historical' || frontmatter.dataStatus === 'conflict' ? 'wb-badge-amber' : ''">
              资料属性：{{ statusBadgeText }}
            </span>
            <span class="wb-badge tabular-nums">核验日期：{{ formattedDate }}</span>
          </div>

          <Content />

          <div class="wb-doc-provenance" data-pagefind-ignore>
            <div>
              <strong>事实边界与数据治理：</strong>
              本站严格区分软件能力、品牌标称资料与实际截图快照；未知或未测试字段明确标为待核实，不以商业推荐顺序冒充性能排名。
            </div>
            <div>
              <strong>纠错与反馈：</strong>
              如发现套餐价格、客户端版本或兼容状态变更，欢迎通过 Telegram
              <a href="https://t.me/XXFF555333" target="_blank" rel="noopener noreferrer">@XXFF555333</a>
              向编辑部反馈核实。
            </div>
          </div>

          <nav v-if="pager.prev || pager.next" class="wb-pager" aria-label="同专题上下篇导读" data-pagefind-ignore>
            <a v-if="pager.prev" :href="pager.prev.link" class="wb-pager-link">
              <span class="wb-pager-dir">← 上一篇</span>
              <span class="wb-pager-title">{{ pager.prev.text }}</span>
            </a>
            <a v-if="pager.next" :href="pager.next.link" class="wb-pager-link wb-pager-next">
              <span class="wb-pager-dir">下一篇 →</span>
              <span class="wb-pager-title">{{ pager.next.text }}</span>
            </a>
          </nav>
        </main>

        <aside v-if="headers.length > 0" class="wb-toc" aria-label="本页目录">
          <h2 class="wb-toc-title">本页目录</h2>
          <ul class="wb-toc-list">
            <li v-for="h in headers" :key="h.slug">
              <a
                :href="`#${h.slug}`"
                :class="[`lvl-${h.level}`, { active: activeTocSlug === h.slug }]"
              >
                {{ h.title }}
              </a>
            </li>
          </ul>
        </aside>
      </div>
    </div>

    <footer class="wb-footer">
      <div class="wb-footer-inner">
        <div class="wb-footer-cols">
          <div class="wb-footer-col">
            <h4>核心栏目与交互工具</h4>
            <ul>
              <li><a href="/software/">订阅软件选型与28款档案</a></li>
              <li><a href="/subscription/">Clash订阅与Mihomo内核专题</a></li>
              <li><a href="/tools/client-selector/">客户端选型工作台</a></li>
              <li><a href="/tools/compatibility/">订阅兼容性查询</a></li>
              <li><a href="/tools/plan-filter/">套餐预算筛选器</a></li>
              <li><a href="/troubleshooting/">网络故障排查助手</a></li>
            </ul>
          </div>
          <div class="wb-footer-col">
            <h4>品牌研究与扩展资源</h4>
            <ul>
              <li><a href="/brands/guangsuyun/">第一主推：光速云深度评测</a></li>
              <li><a href="/brands/">34家机场品牌数据库</a></li>
              <li><a href="/plans/ranking/">客观套餐价格排行榜</a></li>
              <li><a href="/tools/evidence-coverage/">事实证据完整度查询</a></li>
              <li><a href="/resources/ai-tools/">45款AI工具可用条件库</a></li>
              <li><a href="/ai/short-drama/">AI短剧与AI漫剧制作专题</a></li>
            </ul>
          </div>
          <div class="wb-footer-col">
            <h4>网站声明与纠错渠道</h4>
            <ul>
              <li><a href="/about/">关于 clash订阅软件 与编辑方法论</a></li>
              <li><a href="/sitemap/">全站 HTML 网站地图</a></li>
              <li><a href="/search/">Pagefind 全站中文搜索</a></li>
              <li>纠错与合作反馈：Telegram <a href="https://t.me/XXFF555333" target="_blank" rel="noopener noreferrer">@XXFF555333</a></li>
              <li>商业披露：含推广链接，通过链接注册可能为本站带来佣金。</li>
            </ul>
          </div>
        </div>
        <div class="wb-footer-bottom">
          <span>© 2026 clash订阅软件 (clashverger.homes) · 独立中文客户端与网络订阅研究平台，非 Clash / Clash Verge Rev 或服务商官方项目。</span>
          <span>数据更新口径：2026-12-16 · 不托管来历不明安装包 · 不收集私人订阅链接</span>
        </div>
      </div>
    </footer>

    <PagefindSearchModal :open="searchOpen" @close="searchOpen = false" />
  </div>
</template>
