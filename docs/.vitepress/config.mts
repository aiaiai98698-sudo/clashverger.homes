import { defineConfig } from 'vitepress';
import type { DefaultTheme, HeadConfig } from 'vitepress';
import affiliateLinksData from '../../data/affiliate-links.json';

const affiliateSet = new Set<string>(
  affiliateLinksData.flatMap((x) => [x.primaryUrl, ...(x.allRecordedUrls || [])]).filter(Boolean)
);

const SITE_URL = 'https://clashverger.homes';
const SITE_NAME = 'clash订阅软件';
const INDEXABLE = process.env.INDEXABLE !== 'false';

function toCanonicalPath(relativePath: string): string {
  if (relativePath === 'index.md') return '/';
  if (relativePath === '404.md') return '/404.html';
  return '/' + relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '/');
}

function buildBreadcrumbItems(canonicalPath: string, pageTitle: string) {
  const segmentLabels: Record<string, string> = {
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
    ai: 'AI与短剧专题',
    'short-drama': 'AI短剧与AI漫剧',
    about: '关于与纠错',
    sitemap: '网站地图',
    search: '全站搜索',
  };
  const parts = canonicalPath.split('/').filter(Boolean);
  const items = [
    {
      '@type': 'ListItem',
      position: 1,
      name: '首页',
      item: `${SITE_URL}/`,
    },
  ];
  let acc = '';
  parts.forEach((part, idx) => {
    acc += `/${part}`;
    const isLast = idx === parts.length - 1;
    items.push({
      '@type': 'ListItem',
      position: idx + 2,
      name: isLast ? pageTitle : (segmentLabels[part] || part),
      item: `${SITE_URL}${acc}/`,
    });
  });
  return items;
}

export default defineConfig({
  lang: 'zh-CN',
  title: SITE_NAME,
  titleTemplate: ':title｜clash订阅软件',
  description:
    'clash订阅软件（clashverger.homes）专注Clash客户端选型、Mihomo/sing-box内核解析、订阅格式兼容、机场套餐实付比较与网络故障诊断。先选对软件，再选适合的订阅服务。',
  cleanUrls: false,
  lastUpdated: false,
  ignoreDeadLinks: false,
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/brand-mark.svg' }],
    ['meta', { name: 'theme-color', content: '#087F73' }],
    ['link', { rel: 'alternate', type: 'application/rss+xml', title: `${SITE_NAME} RSS`, href: `${SITE_URL}/rss.xml` }],
  ],
  markdown: {
    config(md) {
      const escapeHtml = (str: string): string =>
        str
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;');

      const defaultLinkOpen =
        md.renderer.rules.link_open ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options);
        };
      md.renderer.rules.link_open = function (tokens, idx, options, env, self) {
        const token = tokens[idx];
        const href = token.attrGet('href') || '';
        if (/^https?:\/\//i.test(href) && !href.startsWith(SITE_URL)) {
          if (!token.attrGet('target')) {
            token.attrSet('target', '_blank');
          }
          const isAffiliate = affiliateSet.has(href) || href.includes('gsyvipaff.com');
          const existingRel = token.attrGet('rel');
          if (isAffiliate) {
            token.attrSet('rel', 'nofollow sponsored noopener');
          } else if (!existingRel) {
            token.attrSet('rel', 'noopener noreferrer');
          }
        }
        return defaultLinkOpen(tokens, idx, options, env, self);
      };

      const defaultHeadingClose =
        md.renderer.rules.heading_close ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options);
        };
      md.renderer.rules.heading_close = function (tokens, idx, options, env, self) {
        const html = defaultHeadingClose(tokens, idx, options, env, self);
        const token = tokens[idx];
        const answer = env?.frontmatter?.answerFirst;
        if (token?.tag === 'h1' && answer && !env.__answerBoxInserted) {
          env.__answerBoxInserted = true;
          return `${html}\n<div class="wb-answer-box"><div class="wb-answer-label">核心结论（Answer-First）</div><div>${escapeHtml(String(answer))}</div></div>\n`;
        }
        return html;
      };

      const defaultTableOpen =
        md.renderer.rules.table_open ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options);
        };
      const defaultTableClose =
        md.renderer.rules.table_close ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options);
        };
      md.renderer.rules.table_open = function (tokens, idx, options, env, self) {
        return `<div class="wb-table-wrap">${defaultTableOpen(tokens, idx, options, env, self)}`;
      };
      md.renderer.rules.table_close = function (tokens, idx, options, env, self) {
        return `${defaultTableClose(tokens, idx, options, env, self)}</div>`;
      };
    },
  },
  themeConfig: {
    siteTitle: SITE_NAME,
    logo: '/brand-mark.svg',
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    nav: [
      {
        text: '订阅软件',
        link: '/software/',
        items: [
          { text: '软件总览与28款档案', link: '/software/' },
          { text: 'Windows 客户端', link: '/software/windows/' },
          { text: 'macOS 客户端', link: '/software/macos/' },
          { text: 'Android 客户端', link: '/software/android/' },
          { text: 'iOS 客户端', link: '/software/ios/' },
          { text: 'Linux 客户端', link: '/software/linux/' },
          { text: '路由器 / OpenWrt', link: '/software/router/' },
          { text: '第三方客户端比较', link: '/software/third-party-comparison/' },
          { text: '自研客户端研究', link: '/software/proprietary-clients/' },
        ],
      },
      {
        text: 'Clash订阅',
        link: '/subscription/',
        items: [
          { text: 'Clash订阅知识总览', link: '/subscription/' },
          { text: 'Clash Verge Rev', link: '/subscription/clash-verge-rev/' },
          { text: 'Mihomo 内核解析', link: '/subscription/mihomo/' },
          { text: '订阅格式兼容', link: '/subscription/format-compatibility/' },
          { text: '订阅管理与迁移', link: '/subscription/management/' },
          { text: '客户端与服务商关系', link: '/subscription/client-provider-relation/' },
          { text: '订阅更新问题', link: '/subscription/update-issues/' },
          { text: '订阅隐私保护', link: '/subscription/privacy-protection/' },
        ],
      },
      {
        text: '机场推荐',
        link: '/airports/',
        items: [
          { text: '综合机场推荐', link: '/airports/' },
          { text: '第一主推：光速云', link: '/brands/guangsuyun/' },
          { text: 'Clash兼容机场', link: '/airports/clash-compatible/' },
          { text: '性价比机场', link: '/airports/value/' },
          { text: '高速与专线机场', link: '/airports/iplc-iepl/' },
          { text: '新手订阅服务', link: '/airports/beginner/' },
          { text: '多设备机场', link: '/airports/multi-device/' },
          { text: '备用机场', link: '/airports/backup/' },
          { text: '34家品牌数据库', link: '/brands/' },
        ],
      },
      {
        text: '价格与套餐',
        link: '/plans/',
        items: [
          { text: '套餐价格数据库', link: '/plans/' },
          { text: '月付套餐', link: '/plans/monthly/' },
          { text: '年付套餐', link: '/plans/yearly/' },
          { text: '不限时流量套餐', link: '/plans/onetime/' },
          { text: '低价机场边界', link: '/plans/budget/' },
          { text: '大流量机场', link: '/plans/high-traffic/' },
          { text: '套餐价格排行榜', link: '/plans/ranking/' },
          { text: '历史价格快照', link: '/plans/price-history/' },
          { text: '优惠码与活动核查', link: '/plans/deals/' },
        ],
      },
      {
        text: '网络百科',
        link: '/knowledge/',
        items: [
          { text: '网络技术总览', link: '/knowledge/' },
          { text: '网络内核', link: '/knowledge/cores/' },
          { text: '代理协议', link: '/knowledge/protocols/' },
          { text: '订阅格式', link: '/knowledge/formats/' },
          { text: 'IEPL与IPLC专线', link: '/knowledge/iepl-iplc/' },
          { text: 'BGP与中转线路', link: '/knowledge/bgp-transit/' },
          { text: 'DNS与网络连接', link: '/knowledge/dns/' },
          { text: '节点地区与IP属性', link: '/knowledge/regions-ip/' },
          { text: '网络性能指标', link: '/knowledge/metrics/' },
          { text: 'VPN与代理区别', link: '/knowledge/vpn-vs-proxy/' },
        ],
      },
      {
        text: '故障诊断',
        link: '/troubleshooting/',
        items: [
          { text: '故障排查总览', link: '/troubleshooting/' },
          { text: '客户端启动异常', link: '/troubleshooting/client-startup/' },
          { text: '订阅更新失败', link: '/troubleshooting/subscription-failed/' },
          { text: '节点连接超时', link: '/troubleshooting/node-timeout/' },
          { text: '系统代理异常', link: '/troubleshooting/system-proxy/' },
          { text: 'TUN兼容性问题', link: '/troubleshooting/tun-mode/' },
          { text: 'DNS故障', link: '/troubleshooting/dns-failure/' },
          { text: '网络速度不稳定', link: '/troubleshooting/unstable-speed/' },
          { text: '多软件代理冲突', link: '/troubleshooting/proxy-conflict/' },
          { text: '安全与隐私避坑', link: '/troubleshooting/security-privacy/' },
        ],
      },
      {
        text: '选择工具',
        link: '/tools/',
        items: [
          { text: '工具工作台总览', link: '/tools/' },
          { text: '客户端选型工作台', link: '/tools/client-selector/' },
          { text: '订阅兼容性查询', link: '/tools/compatibility/' },
          { text: '软件费用比较器', link: '/tools/software-cost/' },
          { text: '机场品牌比较器', link: '/tools/brand-compare/' },
          { text: '套餐预算筛选器', link: '/tools/plan-filter/' },
          { text: '流量需求计算器', link: '/tools/traffic-calculator/' },
          { text: '一次性流量周期计算', link: '/tools/onetime-calculator/' },
          { text: '网络故障诊断助手', link: '/tools/diagnostics/' },
          { text: '证据完整度查询', link: '/tools/evidence-coverage/' },
          { text: 'AI短剧制作成本计算', link: '/tools/short-drama-cost/' },
        ],
      },
      {
        text: '实用资源',
        link: '/resources/',
        items: [
          { text: '实用资源总览', link: '/resources/' },
          { text: 'AI 工具知识库', link: '/resources/ai-tools/' },
          { text: 'AI 办公知识', link: '/resources/ai-office/' },
          { text: 'AI 与流媒体使用条件', link: '/resources/ai-streaming-conditions/' },
          { text: '免费资源大全', link: '/resources/free/' },
          { text: '开发与建站工具', link: '/resources/dev-tools/' },
          { text: '网络检测资源', link: '/resources/network-testing/' },
          { text: 'AI短剧与AI漫剧专题', link: '/ai/short-drama/' },
        ],
      },
    ] as unknown as DefaultTheme.NavItem[],
  },
  transformHead({ pageData }) {
    const heads: HeadConfig[] = [];
    const rel = pageData.relativePath;
    const fm = pageData.frontmatter || {};
    const canonicalPath = toCanonicalPath(rel);
    const fullUrl = `${SITE_URL}${canonicalPath}`;
    const isNoIndexPage = rel === '404.md' || canonicalPath === '/search/' || fm.noindex === true;
    const robotsContent = !INDEXABLE || isNoIndexPage ? 'noindex, nofollow' : 'index, follow';

    heads.push(['meta', { name: 'robots', content: robotsContent }]);
    if (rel !== '404.md') {
      heads.push(['link', { rel: 'canonical', href: fullUrl }]);
    }

    const title = fm.seoTitle || pageData.title || SITE_NAME;
    const desc = fm.description || pageData.description || '';

    heads.push(['meta', { property: 'og:type', content: fm.ogType || 'article' }]);
    heads.push(['meta', { property: 'og:site_name', content: SITE_NAME }]);
    heads.push(['meta', { property: 'og:locale', content: 'zh_CN' }]);
    heads.push(['meta', { property: 'og:title', content: title }]);
    if (desc) {
      heads.push(['meta', { property: 'og:description', content: desc }]);
    }
    heads.push(['meta', { property: 'og:url', content: fullUrl }]);
    heads.push(['meta', { property: 'og:image', content: `${SITE_URL}/og-cover.png` }]);
    heads.push(['meta', { property: 'og:image:width', content: '1200' }]);
    heads.push(['meta', { property: 'og:image:height', content: '630' }]);
    heads.push(['meta', { name: 'twitter:card', content: 'summary_large_image' }]);
    heads.push(['meta', { name: 'twitter:image', content: `${SITE_URL}/og-cover.png` }]);

    // Zero-placeholder webmaster verification hooks
    if (process.env.SITE_VERIFY_GOOGLE) {
      heads.push(['meta', { name: 'google-site-verification', content: process.env.SITE_VERIFY_GOOGLE }]);
    }
    if (process.env.SITE_VERIFY_BING) {
      heads.push(['meta', { name: 'msvalidate.01', content: process.env.SITE_VERIFY_BING }]);
    }
    if (process.env.SITE_VERIFY_BAIDU) {
      heads.push(['meta', { name: 'baidu-site-verification', content: process.env.SITE_VERIFY_BAIDU }]);
    }
    if (process.env.SITE_VERIFY_SHENMA) {
      heads.push(['meta', { name: 'shenma-site-verification', content: process.env.SITE_VERIFY_SHENMA }]);
    }

    // Structured data JSON-LD
    if (rel !== '404.md') {
      const schemaType = fm.schemaType || (rel === 'index.md' ? 'WebPage' : 'TechArticle');
      const graph: Record<string, unknown>[] = [
        {
          '@type': 'Organization',
          '@id': `${SITE_URL}/#organization`,
          name: SITE_NAME,
          url: `${SITE_URL}/`,
          logo: `${SITE_URL}/brand-mark.svg`,
          sameAs: ['https://t.me/XXFF555333'],
        },
        {
          '@type': 'WebSite',
          '@id': `${SITE_URL}/#website`,
          name: SITE_NAME,
          url: `${SITE_URL}/`,
          publisher: { '@id': `${SITE_URL}/#organization` },
          inLanguage: 'zh-CN',
        },
      ];

      if (rel !== 'index.md') {
        graph.push({
          '@type': 'BreadcrumbList',
          '@id': `${fullUrl}#breadcrumb`,
          itemListElement: buildBreadcrumbItems(canonicalPath, pageData.title || title),
        });
      }

      const mainEntity: Record<string, unknown> = {
        '@type': schemaType,
        '@id': `${fullUrl}#webpage`,
        url: fullUrl,
        name: title,
        isPartOf: { '@id': `${SITE_URL}/#website` },
        inLanguage: 'zh-CN',
      };
      if (desc) mainEntity.description = desc;
      if (fm.dateModified) mainEntity.dateModified = String(fm.dateModified).slice(0, 10);
      if (fm.datePublished) mainEntity.datePublished = String(fm.datePublished).slice(0, 10);
      if (schemaType === 'TechArticle' || schemaType === 'Article') {
        mainEntity.headline = fm.h1 || title;
        mainEntity.author = { '@id': `${SITE_URL}/#organization` };
        mainEntity.publisher = { '@id': `${SITE_URL}/#organization` };
      }
      if (schemaType === 'SoftwareApplication' && fm.softwareApp) {
        mainEntity.applicationCategory = 'UtilitiesApplication';
        mainEntity.operatingSystem = fm.softwareApp.operatingSystem;
      }
      graph.push(mainEntity);

      if (Array.isArray(fm.faq) && fm.faq.length > 0) {
        graph.push({
          '@type': 'FAQPage',
          '@id': `${fullUrl}#faq`,
          mainEntity: fm.faq.map((item: { question: string; answer: string }) => ({
            '@type': 'Question',
            name: item.question,
            acceptedAnswer: {
              '@type': 'Answer',
              text: item.answer,
            },
          })),
        });
      }

      heads.push([
        'script',
        { type: 'application/ld+json' },
        JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }),
      ]);
    }

    return heads;
  },
  vite: {
    build: {
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (id.includes('/data/plans.json')) return 'data-plans';
            if (id.includes('/data/compatibility.json')) return 'data-compat';
            if (id.includes('/data/brands.json')) return 'data-brands';
            if (id.includes('/data/clients.json')) return 'data-clients';
            if (id.includes('/data/ai-tools.json') || id.includes('/data/free-resources.json') || id.includes('/data/short-drama-tools.json')) return 'data-resources';
          },
        },
      },
    },
  },
});
