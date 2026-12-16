<script setup lang="ts">
import { ref, watch, onMounted, onBeforeUnmount, nextTick } from 'vue';

const props = defineProps<{
  open: boolean;
  inlineMode?: boolean;
}>();

const emit = defineEmits<{
  (e: 'close'): void;
}>();

interface SearchHit {
  url: string;
  title: string;
  excerpt: string;
  category: string;
}

const query = ref('');
const categoryFilter = ref('all');
const loading = ref(false);
const initializing = ref(false);
const results = ref<SearchHit[]>([]);
const indexReady = ref(false);
const errorMsg = ref('');
const inputEl = ref<HTMLInputElement | null>(null);

let pagefindMod: any = null;

function inferCategory(url: string): string {
  if (url.includes('/brands/')) return '品牌档案';
  if (url.includes('/clients/') || url.includes('/software/')) return '订阅软件';
  if (url.includes('/plans/')) return '价格套餐';
  if (url.includes('/troubleshooting/')) return '故障诊断';
  if (url.includes('/tools/')) return '选择工具';
  if (url.includes('/ai/short-drama/')) return 'AI短剧';
  if (url.includes('/resources/') || url.includes('/ai/')) return 'AI与资源';
  return '技术百科';
}

async function ensurePagefind() {
  if (pagefindMod) return true;
  initializing.value = true;
  try {
    const pfUrl = '/_pagefind/pagefind.js';
    pagefindMod = await import(/* @vite-ignore */ pfUrl);
    if (pagefindMod.init) await pagefindMod.init();
    indexReady.value = true;
    return true;
  } catch {
    errorMsg.value = '全文索引需在静态构建（npm run build）后于预览环境启用；您也可通过网站地图或分类导航浏览全部条目。';
    return false;
  } finally {
    initializing.value = false;
  }
}

async function runSearch() {
  const q = query.value.trim();
  if (!q) {
    results.value = [];
    return;
  }
  const ok = await ensurePagefind();
  if (!ok || !pagefindMod) return;
  loading.value = true;
  try {
    const res = await pagefindMod.search(q);
    const items = await Promise.all(
      res.results.slice(0, 30).map(async (r: any) => {
        const d = await r.data();
        const cat = inferCategory(d.url || '');
        return {
          url: d.url,
          title: d.meta?.title || d.url,
          excerpt: d.excerpt || '',
          category: cat,
        } as SearchHit;
      })
    );
    results.value = categoryFilter.value === 'all'
      ? items
      : items.filter((i) => i.category === categoryFilter.value);
  } catch {
    errorMsg.value = '检索过程出现异常，请稍后重试。';
  } finally {
    loading.value = false;
  }
}

watch([query, categoryFilter], () => {
  runSearch();
});

watch(
  () => props.open,
  async (val) => {
    if (val) {
      ensurePagefind();
      await nextTick();
      inputEl.value?.focus();
    }
  }
);

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' && props.open && !props.inlineMode) {
    emit('close');
  }
}

onMounted(() => {
  window.addEventListener('keydown', onKeydown);
  if (props.inlineMode) {
    ensurePagefind();
  }
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKeydown);
});
</script>

<template>
  <div
    v-if="open || inlineMode"
    :class="inlineMode ? 'pf-inline-wrap' : 'pf-modal-backdrop'"
    role="dialog"
    :aria-modal="!inlineMode"
    aria-label="全站全文检索"
    @click.self="!inlineMode && emit('close')"
  >
    <div :class="inlineMode ? 'pf-inline-box' : 'pf-modal-card'">
      <div class="pf-search-head">
        <label for="pf-search-input" class="wb-sr-only">输入关键词搜索全站</label>
        <input
          id="pf-search-input"
          ref="inputEl"
          v-model="query"
          type="search"
          class="wb-input pf-input"
          placeholder="搜索客户端、品牌、价格、协议、故障或AI工具（如：光速云、Clash Verge Rev、99元）"
        />
        <select v-model="categoryFilter" class="wb-select" aria-label="按内容分类筛选">
          <option value="all">全部分类</option>
          <option value="订阅软件">订阅软件</option>
          <option value="品牌档案">品牌档案</option>
          <option value="价格套餐">价格套餐</option>
          <option value="技术百科">技术百科</option>
          <option value="故障诊断">故障诊断</option>
          <option value="选择工具">选择工具</option>
          <option value="AI与资源">AI与资源</option>
          <option value="AI短剧">AI短剧</option>
        </select>
        <button v-if="!inlineMode" type="button" class="wb-btn wb-btn-outline" @click="emit('close')">关闭</button>
      </div>

      <p v-if="errorMsg" class="pf-note">{{ errorMsg }}</p>
      <p v-else-if="loading || initializing" class="pf-note">正在检索全站索引...</p>
      <p v-else-if="query.trim() && results.length === 0" class="pf-note">
        未找到与“{{ query }}”匹配的条目。可尝试切换“全部分类”或前往 <a href="/sitemap/">HTML网站地图</a> 查看全部页面。
      </p>

      <ul v-if="results.length > 0" class="pf-results">
        <li v-for="hit in results" :key="hit.url" class="pf-hit">
          <div class="pf-hit-top">
            <span class="wb-badge wb-badge-primary">{{ hit.category }}</span>
            <a :href="hit.url" class="pf-hit-title" @click="!inlineMode && emit('close')">{{ hit.title }}</a>
          </div>
          <p class="pf-hit-excerpt" v-html="hit.excerpt"></p>
        </li>
      </ul>

      <div v-if="!query.trim()" class="pf-quick-links">
        <span class="pf-quick-label">常见检索词：</span>
        <button type="button" class="pf-chip" @click="query = '光速云'">光速云</button>
        <button type="button" class="pf-chip" @click="query = 'Clash Verge Rev'">Clash Verge Rev</button>
        <button type="button" class="pf-chip" @click="query = 'TUN模式'">TUN模式</button>
        <button type="button" class="pf-chip" @click="query = '99元'">99元年付</button>
        <button type="button" class="pf-chip" @click="query = 'VLESS'">VLESS</button>
        <button type="button" class="pf-chip" @click="query = 'AI短剧'">AI短剧</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pf-modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(16, 24, 39, 0.56);
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding: 64px 16px 24px;
}
.pf-modal-card {
  width: 100%;
  max-width: 780px;
  max-height: calc(100vh - 96px);
  overflow-y: auto;
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 20px 44px rgba(16, 24, 39, 0.25);
}
.pf-inline-box {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  padding: 16px;
}
.pf-search-head {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
.pf-input {
  flex: 1 1 260px;
  min-width: 0;
}
.pf-note {
  margin: 12px 0 4px;
  font-size: 13.5px;
  color: var(--text-secondary);
}
.pf-results {
  list-style: none;
  margin: 14px 0 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.pf-hit {
  padding: 10px 12px;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  background: var(--bg-page);
}
.pf-hit-top {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.pf-hit-title {
  font-weight: 600;
  font-size: 15px;
}
.pf-hit-excerpt {
  margin: 6px 0 0;
  font-size: 13px;
  color: var(--text-secondary);
}
.pf-quick-links {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
  margin-top: 12px;
}
.pf-quick-label {
  font-size: 12.5px;
  color: var(--text-secondary);
}
.pf-chip {
  padding: 3px 9px;
  font-size: 12.5px;
  border: 1px solid var(--border-color);
  background: var(--bg-page);
  border-radius: 999px;
  cursor: pointer;
  color: var(--text-primary);
}
.pf-chip:hover {
  border-color: var(--brand-primary);
  color: var(--brand-primary);
}
</style>
