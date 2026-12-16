import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const dataDir = path.join(process.cwd(), 'data');
const brands = JSON.parse(fs.readFileSync(path.join(dataDir, 'brands.json'), 'utf-8'));
const plans = JSON.parse(fs.readFileSync(path.join(dataDir, 'plans.json'), 'utf-8'));
const clients = JSON.parse(fs.readFileSync(path.join(dataDir, 'clients.json'), 'utf-8'));
const aiTools = JSON.parse(fs.readFileSync(path.join(dataDir, 'ai-tools.json'), 'utf-8'));
const freeRes = JSON.parse(fs.readFileSync(path.join(dataDir, 'free-resources.json'), 'utf-8'));
const sdTools = JSON.parse(fs.readFileSync(path.join(dataDir, 'short-drama-tools.json'), 'utf-8'));

// 1. Entity count checks
assert.equal(brands.length, 34, 'Must have 34 brands');
assert.equal(plans.length, 231, 'Must preserve all 231 price rows');
assert.equal(clients.length, 28, 'Must have 28 clients');
assert.equal(aiTools.length, 45, 'Must have 45 AI tools');
assert.equal(freeRes.length, 48, 'Must have 48 free resources');
assert.equal(sdTools.length, 40, 'Must have 40 short drama tools');

// 2. Guangsuyun pricing & affiliate integrity checks
const gsy = brands.find((b) => b.brandId === 'guangsuyun');
assert.equal(gsy.affiliateUrl, 'https://sahude.gsyvipaff.com/#/?code=keqgvT5Y');
const gsyPlans = plans.filter((p) => p.brandId === 'guangsuyun');
const gsyLight = gsyPlans.find((p) => p.name.includes('轻量版'));
assert.equal(gsyLight.priceCny, 99);
assert.equal(gsyLight.monthlyEquivalentCny, 8.25);
assert.equal(gsyLight.trafficGb, 69);

const gsy147 = gsyPlans.find((p) => p.name.includes('147'));
assert.equal(gsy147.priceCny, 147);
assert.equal(gsy147.trafficGb, 247);
assert.equal(gsy147.isOneTimeTotal, true);

// 3. Missing traffic null checks (never 0)
const nullTrafficPlans = plans.filter((p) => p.trafficGb === null);
assert.ok(nullTrafficPlans.length >= 6, 'Missing traffic plans must stay null');
for (const np of nullTrafficPlans) {
  assert.equal(np.nominalCostPerGb, null, 'Nominal cost per GB must be null when traffic is null');
}

// 4. Calculator formula tests
function calcOneTimeMonths(totalGb, monthlyUsageGb, mult = 1) {
  if (totalGb <= 0 || monthlyUsageGb <= 0 || mult <= 0) return null;
  return totalGb / (monthlyUsageGb * mult);
}
assert.equal(calcOneTimeMonths(247, 10, 1), 24.7);
assert.equal(calcOneTimeMonths(247, 0, 1), null);
assert.equal(calcOneTimeMonths(0, 20, 1), null);

function calcShortDramaBudget({ episodes, secPerEp, rework, unitSecPrice, subShare, audioPerEp, laborPerEp }) {
  if (episodes <= 0 || secPerEp <= 0) return null;
  const billedSecs = episodes * secPerEp * Math.max(1, rework);
  const videoCost = billedSecs * Math.max(0, unitSecPrice);
  const total = videoCost + Math.max(0, subShare) + episodes * (Math.max(0, audioPerEp) + Math.max(0, laborPerEp));
  return { billedSecs, videoCost, total };
}
const sdTest = calcShortDramaBudget({
  episodes: 1,
  secPerEp: 60,
  rework: 3,
  unitSecPrice: 0.5,
  subShare: 0,
  audioPerEp: 10,
  laborPerEp: 65,
});
assert.equal(sdTest.billedSecs, 180);
assert.equal(sdTest.videoCost, 90);
assert.equal(sdTest.total, 165);

// 5. Compatibility matrix & 36-month TCO / Traffic checks
const comp = JSON.parse(fs.readFileSync(path.join(dataDir, 'compatibility.json'), 'utf-8'));
assert.equal(comp.length, brands.length * clients.length, 'Compatibility matrix must cover 34x28 pairs');
const validStatuses = new Set(['vendor_reported', 'conditional', 'conflict', 'not_supported', 'unverified']);
for (const row of comp) {
  assert.ok(validStatuses.has(row.status), `Invalid compatibility status: ${row.status}`);
}
const kuailiCv = comp.find((c) => c.brandId === 'kuaili' && c.clientId === 'clash-verge-rev');
assert.equal(kuailiCv.status, 'conditional', 'Kuaili + Clash Verge Rev must preserve conditional status');
const worryCv = comp.find((c) => c.brandId === 'worryfree' && c.clientId === 'clash-verge-rev');
assert.equal(worryCv.status, 'conflict', 'Worryfree conflict status must remain intact');

function calcSoftwareServiceTco({ softwareCost, pricingType, serviceMonthly, months }) {
  if (months <= 0 || softwareCost < 0 || serviceMonthly < 0) return null;
  const softwareTotal = pricingType === 'subscription' ? softwareCost * Math.ceil(months / 12) : softwareCost;
  return softwareTotal + serviceMonthly * months;
}
assert.equal(calcSoftwareServiceTco({ softwareCost: 0, pricingType: 'free', serviceMonthly: 25, months: 36 }), 900);
assert.equal(calcSoftwareServiceTco({ softwareCost: 22, pricingType: 'one_time', serviceMonthly: 25, months: 36 }), 922);

function calcTrafficDemand({ webHoursPerDay, videoHoursPerDay, gbPerVideoHour, extraGb, multiplier, bufferPct }) {
  const base = (webHoursPerDay * 0.12 + videoHoursPerDay * gbPerVideoHour) * 30 + extraGb;
  return Math.round(base * multiplier * (1 + bufferPct / 100));
}
assert.equal(calcTrafficDemand({ webHoursPerDay: 3, videoHoursPerDay: 1, gbPerVideoHour: 2.5, extraGb: 15, multiplier: 1, bufferPct: 20 }), 121);
assert.equal(calcTrafficDemand({ webHoursPerDay: 3, videoHoursPerDay: 1, gbPerVideoHour: 2.5, extraGb: 15, multiplier: 2, bufferPct: 20 }), 242);

console.log('[test-calculators] All data integrity & calculation boundary tests passed.');
