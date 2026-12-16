# 数据字典与实体规范 (Data Dictionary)

所有结构化数据存储于 `data/` 目录，构建与页面组件统一引用，未知数值统一记为 `null` 或明确状态字面量，禁止以 `0` 填充未知值。

| 数据文件 | 主键 | 核心字段 | 来源属性与限制 |
|---|---|---|---|
| `data/brands.json` | `brandId` (`slug`) | `name`, `displayOrder`, `tier`, `archiveStatus`, `operatingYear`, `couponCode`, `affiliateUrl`, `clientPolicy`, `facts`, `qa`, `historicalTextSpeedtest` | 34家品牌；区分为 `user_supplied` 与 `historical`（4家历史档案） |
| `data/plans.json` | `planId` | `brandId`, `name`, `billingCycle`, `priceCny`, `monthlyEquivalentCny`, `trafficGb`, `resetCycleRaw`, `isOneTimeTotal`, `isAnnualTotal`, `nominalCostPerGb`, `dataStatus`, `saleStatus`, `inLatestSpecial` | 231条原始含价格记录；年付折算月价与实际月付分离；缺失流量为 `null` |
| `data/clients.json` | `clientId` | `name`, `aliases`, `platforms`, `officialUrl`, `cores`, `protocols`, `configFormats`, `isClashEcosystem`, `pricingModel`, `maintenanceStatus`, `qa` | 28款客户端，覆盖 6 大平台；标注 Clash Party 更名与 NekoBox 归档 |
| `data/cores-protocols-formats.json` | `id` | `cores[]`, `protocols[]`, `formats[]` | 分离核心引擎、传输协议与订阅格式，禁止混为一谈 |
| `data/compatibility.json` | `(brandId, clientId)` | `status` (`vendor_reported`/`conditional`/`not_supported`/`conflict`/`unverified`), `note`, `verifiedAt` | 未知不等于支持或不支持 |
| `data/evidence.json` | `evidenceId` | `brandId`, `type`, `dataStatus`, `reviewStatus`, `observedAt`, `protocolDisplayed`, `toolFamily`, `publicPath`, `width`, `height`, `sha256`, `limitations` | 23份真实图像资产（16张2026-08-11测速PNG + 2张2026-07-18无忧链接JPG + 5张2026-08-19光速云JPG） |
| `data/ai-tools.json` | `toolId` | `code`, `name`, `category`, `provider`, `officialUrl`, `sourceStatus`, `testStatus`, `canonicalUrl`, `qa` | 45份通用AI工具档案 |
| `data/free-resources.json` | `resourceId` | `code`, `name`, `category`, `provider`, `platform`, `officialUrl`, `freeType`, `sourceStatus`, `canonicalUrl`, `qa` | 48份免费资源档案（8大分类） |
| `data/short-drama-tools.json` | `toolId` | `code`, `name`, `existingAiEntityId`, `existingFreeResourceId`, `category`, `productType`, `officialUrl`, `canonicalUrl`, `qa` | 40份短剧制作工具；已与AI库及免费资源库完成跨库去重 |
| `data/affiliate-links.json` | `brandId` | `primaryUrl`, `allRecordedUrls`, `status`, `rel`, `target` | 统一商业入口真源，严禁擅改参数、Hash 或大小写 |
| `data/conflicts.json` | `conflictId` | `brandId`, `field`, `summary`, `resolution` | 11条明确冲突与治理规则 |
| `data/keywords.json` | `(keyword, canonicalUrl)` | `priority`, `intent`, `canonicalUrl`, `cluster`, `entityId`, `status` | 2,700组候选关键词映射（候选非真实搜索量） |
| `data/relationships.json` | 边列表 | `from`, `relation`, `to` | 实体知识图谱关系边 |
