export interface BrandFact {
  factId: string;
  relation: string;
  value: string;
  status: string;
}

export interface QaItem {
  question: string;
  answer: string;
}

export interface BrandRecord {
  brandId: string;
  slug: string;
  name: string;
  displayOrder: number;
  tier: 'primary_recommended' | 'featured_recommended' | 'directory_listed';
  tierLabel: string;
  canonicalUrl: string;
  researchFocus: string;
  archiveStatus: 'user_supplied' | 'historical';
  operatingYear: string | null;
  couponCode: string | null;
  offerSummary: string;
  affiliateUrl: string | null;
  allRecordedUrls: string[];
  clientPolicy: string;
  clientSupportSummary: string;
  networkSummary: string;
  aiStreamingSummary: string;
  limitationsSummary: string;
  recommendedFor: string;
  notRecommendedFor: string;
  compareWith: string;
  seo: { title: string; h1: string; description: string };
  answerFirst: string;
  facts: BrandFact[];
  keywords: Array<{ keyword: string; intent: string; anchor: string }>;
  qa: QaItem[];
  historicalTextSpeedtest: {
    observedAt: string | null;
    condition: string | null;
    rows: Array<{ region: string; latencyMs: number; downloadMbps: number }>;
  };
  sourceRange: string;
}

export interface PlanRecord {
  planId: string;
  brandId: string;
  brandName: string;
  name: string;
  billingCycleRaw: string;
  billingCycle: string;
  priceCny: number;
  priceRaw: string;
  currency: string;
  monthlyEquivalentCny: number | null;
  trafficRaw: string;
  trafficGb: number | null;
  resetCycleRaw: string;
  isOneTimeTotal: boolean;
  isAnnualTotal: boolean;
  nominalCostPerGb: number | null;
  dataStatus: string;
  saleStatus: string;
  sourceFile: string;
  inLatestSpecial: boolean | null;
  lineSpec?: string;
  discountRule?: string;
  conflictNote?: string;
}

export interface ClientRecord {
  clientId: string;
  slug: string;
  name: string;
  aliases: string[];
  category: string;
  platformsRaw: string;
  platforms: string[];
  officialUrl: string;
  checkedAt: string;
  factsAndUpdates: string;
  researchFocus: string;
  answerFirst: string;
  cores: string[];
  protocols: string[];
  configFormats: string[];
  isClashEcosystem: boolean;
  pricingModel: string;
  maintenanceStatus: string;
  canonicalUrl: string;
  seo: { title: string; h1: string; description: string };
  keywords: string[];
  qa: QaItem[];
}

export interface CompatibilityRecord {
  brandId: string;
  clientId: string;
  status: 'verified_supported' | 'vendor_reported' | 'conditional' | 'not_supported' | 'conflict' | 'unverified';
  note: string;
  verifiedAt: string;
}

export interface EvidenceRecord {
  evidenceId: string;
  brandId: string;
  brandName: string;
  type: string;
  dataStatus: string;
  reviewStatus: string;
  observedAt: string;
  dateDisplay: string;
  timezone: string;
  protocolDisplayed: string;
  toolFamily: string;
  dateConfidence?: string;
  reviewNote?: string;
  originalFileName: string;
  publicPath: string;
  width: number;
  height: number;
  sha256: string;
  caption: string;
  alt: string;
  limitations: string[];
}

export interface AiToolRecord {
  toolId: string;
  code: string;
  slug: string;
  name: string;
  category: string;
  provider: string;
  officialUrl: string;
  sourceUrls: string[];
  statusRaw: string;
  sourceStatus: string;
  testStatus: string;
  canonicalUrl: string;
  answerFirst: string;
  researchTask: string;
  limitations: string;
  compareWith: string;
  seo: { title: string; h1: string; description: string };
  keywords: string[];
  qa: QaItem[];
  checkedAt: string;
}

export interface FreeResourceRecord {
  resourceId: string;
  code: string;
  slug: string;
  name: string;
  provider: string;
  category: string;
  platform: string;
  officialUrl: string;
  freeType: string;
  sourceStatus: string;
  testStatus: string;
  answerFirst: string;
  limitations: string;
  canonicalUrl: string;
  seo: { title: string; h1: string; description: string };
  keywords: string[];
  qa: QaItem[];
  checkedAt: string;
}

export interface ShortDramaToolRecord {
  toolId: string;
  code: string;
  slug: string;
  name: string;
  existingAiEntityId: string | null;
  existingFreeResourceId: string | null;
  category: string;
  productType: string;
  officialUrl: string;
  sourceStatus: string;
  statusDetail: string;
  testStatus: string;
  corePositioning: string;
  testTask: string;
  limitations: string;
  compareWith: string;
  canonicalUrl: string;
  shortDramaAnchor: string;
  seo: { title: string; h1: string; description: string };
  keywords: string[];
  qa: QaItem[];
  checkedAt: string;
}
