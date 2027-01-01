# 构建报告

生成时间：`2027-01-01T00:40:44+00:00`　规则总数：**104951**　分类：**33**

## 分类规模

| 分类 | 域名 | IP | 关键字 | 合计 | 预算 |
|---|---|---|---|---|---|
| ai | 260 | 0 | 0 | 260 | 20000 (1%) |
| ai-anthropic | 19 | 0 | 0 | 19 | 60 (32%) |
| ai-copilot | 9 | 0 | 0 | 9 | 40 (22%) |
| ai-gemini | 7 | 0 | 0 | 7 | 40 (18%) |
| ai-openai | 23 | 0 | 0 | 23 | 60 (38%) |
| ai-others | 197 | 0 | 0 | 197 | 260 (76%) |
| ai-perplexity | 5 | 0 | 0 | 5 | 20 (25%) |
| apple | 1425 | 0 | 0 | 1425 | 2500 (57%) |
| baidu-pan | 20 | 0 | 0 | 20 | 60 (33%) |
| cn | 6449 | 0 | 0 | 6449 | 7000 (92%) |
| cn-ip | 0 | 6241 | 0 | 6241 | 8000 (78%) |
| cn-ip6 | 0 | 3428 | 0 | 3428 | 4500 (76%) |
| cn-region-locked | 37 | 0 | 0 | 37 | 200 (18%) |
| dev | 67 | 0 | 0 | 67 | 2000 (3%) |
| disney | 218 | 0 | 0 | 218 | 400 (55%) |
| game-download | 96 | 0 | 0 | 96 | 200 (48%) |
| game-platform | 507 | 0 | 0 | 507 | 1200 (42%) |
| google | 628 | 0 | 0 | 628 | 1600 (39%) |
| max | 65 | 0 | 0 | 65 | 150 (43%) |
| microsoft | 558 | 0 | 0 | 558 | 1000 (56%) |
| netflix | 24 | 0 | 4 | 28 | 80 (35%) |
| primevideo | 25 | 0 | 0 | 25 | 80 (31%) |
| private | 5 | 18 | 0 | 23 | 80 (29%) |
| proxy | 18401 | 0 | 0 | 18401 | 26000 (71%) |
| reject-ads | 41313 | 0 | 0 | 41313 | 45000 (92%) |
| reject-malware | 22262 | 0 | 0 | 22262 | 25000 (89%) |
| reject-tracker | 681 | 0 | 0 | 681 | 2500 (27%) |
| spotify | 23 | 0 | 0 | 23 | 80 (29%) |
| steam-direct | 51 | 15 | 0 | 66 | 1200 (6%) |
| streaming-others | 1605 | 0 | 0 | 1605 | 3000 (54%) |
| telegram | 22 | 10 | 0 | 32 | 80 (40%) |
| tiktok | 40 | 0 | 0 | 40 | 100 (40%) |
| youtube | 193 | 0 | 0 | 193 | 300 (64%) |

## 预设规模

| 预设 | ads-off | ads-light | ads-strict | 预算 |
|---|---|---|---|---|
| cn-mainland | 40398 | 82392 | 104654 | 110000 |
| overseas | 18287 | 60281 | 82543 | 85000 |
| overseas-return | 17127 | 59121 | 81383 | 85000 |
| cn-mainland-lite | 13662 | 55656 | 77918 | 80000 |

## 冲突裁决

| 被丢弃分类 | 获胜分类 | 规则 | 原因 |
|---|---|---|---|
| reject-ads | reject-tracker | DOMAIN,disney.my.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN,o207216.ingest.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN,o207216.ingest.us.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN,o30969.ingest.us.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN,o33249.ingest.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN,o33249.ingest.us.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN,o4504926511693824.ingest.sentry.io | covered by suffix sentry.io |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,33across.com | covered by suffix 33across.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,3lift.com | covered by suffix 3lift.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,adjust.com | covered by suffix adjust.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,adnxs.com | covered by suffix adnxs.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,adroll.com | covered by suffix adroll.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,adsrvr.org | covered by suffix adsrvr.org |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,adsymptotic.com | covered by suffix adsymptotic.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,advertising.com | covered by suffix advertising.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,amazon-adsystem.com | covered by suffix amazon-adsystem.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api-secure.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api-secure.eu.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api-sr.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api-sr.eu.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api.eu.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,api2.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,app2.emlgrid.com | covered by suffix emlgrid.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,appcontent.mobivity.com | covered by suffix mobivity.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,appnexus.com | covered by suffix appnexus.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,assistant-api.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,assistant-api.eu.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,btn.createsend1.com | covered by suffix createsend1.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,casalemedia.com | covered by suffix casalemedia.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,cdn.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,cdn.eu.amplitude.com | covered by suffix amplitude.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,cdn.hextom.com | covered by suffix hextom.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,cookie-bar.conversionbear.com | covered by suffix conversionbear.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,criteo.com | covered by suffix criteo.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,decide.mixpanel.com | covered by suffix mixpanel.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,device.marketingcloudapis.com | covered by suffix marketingcloudapis.com |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,districtm.io | covered by suffix districtm.io |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,doubleclick.net | covered by suffix doubleclick.net |
| reject-ads | reject-tracker | DOMAIN-SUFFIX,dsp.branch.io | covered by suffix branch.io |

（仅显示前 40 条，共 5931 条。）

## 上游抓取

| 网络下载 | 命中缓存 | 沿用旧快照 | 失败 |
|---|---|---|---|
| 8 | 0 | 0 | 0 |

## 配置校验

| 文件 | 结果 | 输出 |
|---|---|---|
| configs/cn-mainland/ads-off/mihomo.conf | PASS | 2154Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:46.836500372Z" level=info msg="Initial configuration complete, total time: 2ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/cn-mainland/ads-off/mihomo.conf test is successful |
| configs/cn-mainland/ads-off/singbox.conf | PASS |  |
| configs/cn-mainland/ads-light/mihomo.conf | PASS | 1Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:46.937387259Z" level=info msg="Initial configuration complete, total time: 10ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/cn-mainland/ads-light/mihomo.conf test is successful |
| configs/cn-mainland/ads-light/singbox.conf | PASS |  |
| configs/cn-mainland/ads-strict/mihomo.conf | PASS | 9Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.032397406Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/cn-mainland/ads-strict/mihomo.conf test is successful |
| configs/cn-mainland/ads-strict/singbox.conf | PASS |  |
| configs/overseas/ads-off/mihomo.conf | PASS | 2773234Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.083802757Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/overseas/ads-off/mihomo.conf test is successful |
| configs/overseas/ads-off/singbox.conf | PASS |  |
| configs/overseas/ads-light/mihomo.conf | PASS | 23326Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.153818537Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/overseas/ads-light/mihomo.conf test is successful |
| configs/overseas/ads-light/singbox.conf | PASS |  |
| configs/overseas/ads-strict/mihomo.conf | PASS | 6610Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.237264445Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/overseas/ads-strict/mihomo.conf test is successful |
| configs/overseas/ads-strict/singbox.conf | PASS |  |
| configs/overseas-return/ads-off/mihomo.conf | PASS | Z" level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.287084504Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/overseas-return/ads-off/mihomo.conf test is successful |
| configs/overseas-return/ads-off/singbox.conf | PASS |  |
| configs/overseas-return/ads-light/mihomo.conf | PASS |  level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.356582133Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/overseas-return/ads-light/mihomo.conf test is successful |
| configs/overseas-return/ads-light/singbox.conf | PASS |  |
| configs/overseas-return/ads-strict/mihomo.conf | PASS | level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.440671481Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/overseas-return/ads-strict/mihomo.conf test is successful |
| configs/overseas-return/ads-strict/singbox.conf | PASS |  |
| configs/cn-mainland-lite/ads-off/mihomo.conf | PASS | " level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.487256753Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/cn-mainland-lite/ads-off/mihomo.conf test is successful |
| configs/cn-mainland-lite/ads-off/singbox.conf | PASS |  |
| configs/cn-mainland-lite/ads-light/mihomo.conf | PASS | level=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.554334426Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/cn-mainland-lite/ads-light/mihomo.conf test is successful |
| configs/cn-mainland-lite/ads-light/singbox.conf | PASS |  |
| configs/cn-mainland-lite/ads-strict/mihomo.conf | PASS | evel=info msg="Geosite Matcher implementation: succinct" time="2027-01-01T00:40:47.630771403Z" level=info msg="Initial configuration complete, total time: 1ms" configuration file /home/runner/work/RouteMint-Rules/RouteMint-Rules/dist/configs/cn-mainland-lite/ads-strict/mihomo.conf test is successful |
| configs/cn-mainland-lite/ads-strict/singbox.conf | PASS |  |

## 失效域名抽样（报告项）

本次抽样解析 40 个手工域名，NXDOMAIN 1 个。

| 分类 | 规则 |
|---|---|
| ai-openai | DOMAIN-SUFFIX,oaiusercontent.com |

## 警告

- ai-openai: 1 upstream entries unsupported (regexp/keyword)
- ai-others: 1 upstream entries unsupported (regexp/keyword)
- cn: 3 upstream entries unsupported (regexp/keyword)
- dev: 1 upstream entries unsupported (regexp/keyword)
- disney: 1 upstream entries unsupported (regexp/keyword)
- game-platform: 3 upstream entries unsupported (regexp/keyword)
- google: 2 upstream entries unsupported (regexp/keyword)
- microsoft: 1 upstream entries unsupported (regexp/keyword)
- netflix: 4 upstream entries unsupported (regexp/keyword)
- proxy: 158 upstream entries unsupported (regexp/keyword)
- reject-ads: 14 lines skipped as invalid
- reject-ads: 1 upstream entries unsupported (regexp/keyword)
- reject-malware: 6 lines skipped as invalid
- reject-tracker: 9 lines skipped as invalid
- preset cn-mainland (ads-off): 40398 rules
- preset cn-mainland (ads-light): 82392 rules
- preset cn-mainland (ads-strict): 104654 rules
- preset overseas (ads-off): 18287 rules
- preset overseas (ads-light): 60281 rules
- preset overseas (ads-strict): 82543 rules
- preset overseas-return (ads-off): 17127 rules
- preset overseas-return (ads-light): 59121 rules
- preset overseas-return (ads-strict): 81383 rules
- preset cn-mainland-lite (ads-off): 13662 rules
- preset cn-mainland-lite (ads-light): 55656 rules
- preset cn-mainland-lite (ads-strict): 77918 rules
- 疑似失效域名：DOMAIN-SUFFIX,oaiusercontent.com（ai-openai），建议核实后从 sources 删除

## 阻断项

- 无

## 与上一版对比

| 分类 | 上一版 | 本版 | 变化 |
|---|---|---|---|
| cn | 6344 | 6449 | +105 |
| cn-ip | 6242 | 6241 | -1 |
| cn-ip6 | 3433 | 3428 | -5 |
| proxy | 18400 | 18401 | +1 |
| reject-malware | 22179 | 22262 | +83 |
