import { defineAsyncComponent } from 'vue';
import type { Theme } from 'vitepress';
import Layout from './Layout.vue';
import './style.css';

export default {
  Layout,
  enhanceApp({ app }) {
    app.component('HomeWorkbench', defineAsyncComponent(() => import('./components/HomeWorkbench.vue')));
    app.component('ClientSelectorWorkbench', defineAsyncComponent(() => import('./components/ClientSelectorWorkbench.vue')));
    app.component('SubscriptionCompatibilityLookup', defineAsyncComponent(() => import('./components/SubscriptionCompatibilityLookup.vue')));
    app.component('SoftwareCostComparator', defineAsyncComponent(() => import('./components/SoftwareCostComparator.vue')));
    app.component('BrandDirectoryExplorer', defineAsyncComponent(() => import('./components/BrandDirectoryExplorer.vue')));
    app.component('BrandComparatorTool', defineAsyncComponent(() => import('./components/BrandComparatorTool.vue')));
    app.component('PlanBudgetFilter', defineAsyncComponent(() => import('./components/PlanBudgetFilter.vue')));
    app.component('TrafficCalculator', defineAsyncComponent(() => import('./components/TrafficCalculator.vue')));
    app.component('OneTimeDurationCalculator', defineAsyncComponent(() => import('./components/OneTimeDurationCalculator.vue')));
    app.component('TroubleshootingAssistant', defineAsyncComponent(() => import('./components/TroubleshootingAssistant.vue')));
    app.component('EvidenceCoverageExplorer', defineAsyncComponent(() => import('./components/EvidenceCoverageExplorer.vue')));
    app.component('ShortDramaCostCalculator', defineAsyncComponent(() => import('./components/ShortDramaCostCalculator.vue')));
    app.component('GuangsuyunPlanCards', defineAsyncComponent(() => import('./components/GuangsuyunPlanCards.vue')));
    app.component('ObservatoryChartSuite', defineAsyncComponent(() => import('./components/ObservatoryChartSuite.vue')));
    app.component('EvidenceGallery', defineAsyncComponent(() => import('./components/EvidenceGallery.vue')));
    app.component('AiToolsExplorer', defineAsyncComponent(() => import('./components/AiToolsExplorer.vue')));
    app.component('FreeResourcesExplorer', defineAsyncComponent(() => import('./components/FreeResourcesExplorer.vue')));
    app.component('ShortDramaToolsExplorer', defineAsyncComponent(() => import('./components/ShortDramaToolsExplorer.vue')));
    app.component('PagefindSearchModal', defineAsyncComponent(() => import('./components/PagefindSearchModal.vue')));
    app.component('SiteMapHtmlView', defineAsyncComponent(() => import('./components/SiteMapHtmlView.vue')));
  },
} satisfies Theme;
