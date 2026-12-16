import siteConfigJson from './site-config.json';
import brandsJson from './brands.json';
import plansJson from './plans.json';
import clientsJson from './clients.json';
import compatibilityJson from './compatibility.json';
import evidenceJson from './evidence.json';
import aiToolsJson from './ai-tools.json';
import freeResourcesJson from './free-resources.json';
import shortDramaToolsJson from './short-drama-tools.json';
import conflictsJson from './conflicts.json';
import techEntitiesJson from './cores-protocols-formats.json';
import affiliateLinksJson from './affiliate-links.json';
import type {
  BrandRecord,
  PlanRecord,
  ClientRecord,
  CompatibilityRecord,
  EvidenceRecord,
  AiToolRecord,
  FreeResourceRecord,
  ShortDramaToolRecord,
} from './types';

export const siteConfig = siteConfigJson;
export const brands = brandsJson as BrandRecord[];
export const plans = plansJson as PlanRecord[];
export const clients = clientsJson as ClientRecord[];
export const compatibility = compatibilityJson as CompatibilityRecord[];
export const evidence = evidenceJson as EvidenceRecord[];
export const aiTools = aiToolsJson as AiToolRecord[];
export const freeResources = freeResourcesJson as FreeResourceRecord[];
export const shortDramaTools = shortDramaToolsJson as ShortDramaToolRecord[];
export const conflicts = conflictsJson;
export const techEntities = techEntitiesJson;
export const affiliateLinks = affiliateLinksJson;

export function getBrandById(brandId: string): BrandRecord | undefined {
  return brands.find((b) => b.brandId === brandId);
}

export function getPlansByBrand(brandId: string): PlanRecord[] {
  return plans.filter((p) => p.brandId === brandId);
}

export function getEvidenceByBrand(brandId: string): EvidenceRecord[] {
  return evidence.filter((e) => e.brandId === brandId);
}

export function getClientById(clientId: string): ClientRecord | undefined {
  return clients.find((c) => c.clientId === clientId);
}

export function getCompatibility(brandId: string, clientId: string): CompatibilityRecord | undefined {
  return compatibility.find((r) => r.brandId === brandId && r.clientId === clientId);
}

export const statusLabelZh: Record<string, string> = {
  user_supplied: '用户提供资料',
  vendor_reported: '品牌资料声明',
  verified_supported: '已核验支持',
  conditional: '特定条件支持',
  not_supported: '不支持通用订阅',
  conflict: '资料存在冲突',
  unverified: '待核实',
  historical: '历史档案',
  measured: '原始测试截图',
  user_supplied_screenshot: '用户提供测试截图',
  not_tested: '尚未实测',
  pending_verification: '待核实当前在售',
};

export const cycleLabelZh: Record<string, string> = {
  monthly: '月付',
  quarterly: '季付',
  semiannual: '半年付',
  yearly: '年付',
  biennial: '两年付',
  triennial: '三年付',
  one_time: '一次性流量',
  free: '免费体验',
  other: '其他周期',
};
