# 变更日志

由每日构建自动生成。只记录规则层面的变化，格式变化不计。

## 2026-12-19

- **ai**：245 → 252（+7）
  - 新增：DOMAIN-SUFFIX,lovable.app, DOMAIN-SUFFIX,lovableproject.com, DOMAIN-SUFFIX,openaifoundation.org, DOMAIN-SUFFIX,suno.ai, DOMAIN-SUFFIX,tabbit.ai, DOMAIN-SUFFIX,v0.app, DOMAIN-SUFFIX,v0.dev
- **ai-openai**：22 → 23（+1）
  - 新增：DOMAIN-SUFFIX,openaifoundation.org
- **ai-others**：183 → 189（+6）
  - 新增：DOMAIN-SUFFIX,lovable.app, DOMAIN-SUFFIX,lovableproject.com, DOMAIN-SUFFIX,suno.ai, DOMAIN-SUFFIX,tabbit.ai, DOMAIN-SUFFIX,v0.app, DOMAIN-SUFFIX,v0.dev
- **cn**：6308 → 6313（+5）
  - 新增：DOMAIN-SUFFIX,appmiaoda.com, DOMAIN-SUFFIX,flashcat.cloud, DOMAIN-SUFFIX,flashduty.com, DOMAIN-SUFFIX,moark.com, DOMAIN-SUFFIX,tabbit.com
- **cn-ip**：6268 → 6237（-31）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3425 → 3434（+9）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18364 → 18371（+7）
  - 新增：DOMAIN-SUFFIX,goq.co.jp, DOMAIN-SUFFIX,goqsystem.com, DOMAIN-SUFFIX,shadcn.com, DOMAIN-SUFFIX,turborepo.dev, DOMAIN-SUFFIX,v0.com, DOMAIN-SUFFIX,vercel-insights.com, DOMAIN-SUFFIX,vercel-storage.com
- **reject-ads**：40803 → 40840（+37）
  - 新增：DOMAIN-SUFFIX,1jvq7rk6wqg2mzq6jnimmntmut.cfd, DOMAIN-SUFFIX,asaronbelight.qpon, DOMAIN-SUFFIX,assetproxy-raw.done-63.workers.dev, DOMAIN-SUFFIX,auri-velle.com, DOMAIN-SUFFIX,awinkzygenid.cfd, DOMAIN-SUFFIX,belatedexternal.com, DOMAIN-SUFFIX,bwusgcsnoaxou.online, DOMAIN-SUFFIX,callidrant.rest …
  - 删除：DOMAIN-SUFFIX,gw.laxatorsecs.cyou
- **reject-malware**：20324 → 20774（+450）
  - 新增：DOMAIN-SUFFIX,0utpusetup.tos-cn-shanghai.volces.com, DOMAIN-SUFFIX,0water.tattoo, DOMAIN-SUFFIX,101.21.9.93, DOMAIN-SUFFIX,101.53.224.132, DOMAIN-SUFFIX,102.204.222.109, DOMAIN-SUFFIX,102.204.222.117, DOMAIN-SUFFIX,102.204.222.27, DOMAIN-SUFFIX,102.220.163.178 …
  - 删除：DOMAIN-SUFFIX,1.70.76.88, DOMAIN-SUFFIX,100.1.84.193, DOMAIN-SUFFIX,101.108.5.0, DOMAIN-SUFFIX,101.108.60.81, DOMAIN-SUFFIX,101.53.225.48, DOMAIN-SUFFIX,101.53.228.21, DOMAIN-SUFFIX,103.152.141.10, DOMAIN-SUFFIX,103.186.77.95 …
- **steam-direct**：122 → 66（-56）
  - 新增：IP-CIDR,103.10.124.122/32, IP-CIDR,103.10.125.24/32, IP-CIDR,103.28.54.165/32, IP-CIDR,146.66.152.39/32, IP-CIDR,155.133.224.22/32, IP-CIDR,155.133.227.34/32, IP-CIDR,155.133.248.38/32, IP-CIDR,162.254.192.101/32 …
  - 删除：IP-CIDR,103.10.124.122/31,no-resolve, IP-CIDR,103.10.124.124/31,no-resolve, IP-CIDR,103.10.125.24/32,no-resolve, IP-CIDR,103.10.125.42/32,no-resolve, IP-CIDR,103.28.54.162/32,no-resolve, IP-CIDR,103.28.54.165/32,no-resolve, IP-CIDR,103.28.54.169/32,no-resolve, IP-CIDR,103.28.54.171/32,no-resolve …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40198 | 81716 | 102490 |
| overseas | 18101 | 59619 | 80393 |
| overseas-return | 16962 | 58480 | 79254 |
| cn-mainland-lite | 13491 | 55009 | 75783 |

## 2026-12-15

- **ai**：243 → 245（+2）
  - 新增：DOMAIN-SUFFIX,g.ai, DOMAIN-SUFFIX,undetectable.ai
- **ai-others**：181 → 183（+2）
  - 新增：DOMAIN-SUFFIX,g.ai, DOMAIN-SUFFIX,undetectable.ai
- **cn**：6309 → 6308（-1）
  - 删除：DOMAIN-SUFFIX,900.la
- **cn-ip**：6226 → 6268（+42）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3421 → 3425（+4）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18356 → 18364（+8）
  - 新增：DOMAIN-SUFFIX,alfabank.sale, DOMAIN-SUFFIX,t-static-wv.ru, DOMAIN-SUFFIX,tb.ru, DOMAIN-SUFFIX,timeweb.org, DOMAIN-SUFFIX,tw1.ru, DOMAIN-SUFFIX,tw1.su, DOMAIN-SUFFIX,twc1.net, DOMAIN-SUFFIX,webtm.ru
- **reject-ads**：40680 → 40803（+123）
  - 新增：DOMAIN-SUFFIX,06c1e78476.d5b93f5cc6.com, DOMAIN-SUFFIX,14912224a7.48328f40df.com, DOMAIN-SUFFIX,1ad397fd59.10b68222ab.com, DOMAIN-SUFFIX,1eca9d5aef.37311d8f46.com, DOMAIN-SUFFIX,20cc829ee5.6b5a22a28f.com, DOMAIN-SUFFIX,23e7560cb7.7d7678297c.com, DOMAIN-SUFFIX,2ab71df24a.69bf22a94d.com, DOMAIN-SUFFIX,2we.tewhwj7745futl2tele7yfqoo4.cfd …
  - 删除：DOMAIN-SUFFIX,00d3f0bb66.ddd1cb4508.com, DOMAIN-SUFFIX,00ef400e98.3a1ebd5d26.com, DOMAIN-SUFFIX,12454f109f.69b22afb80.com, DOMAIN-SUFFIX,152a3793ce.9e031f589f.com, DOMAIN-SUFFIX,1b055640f0.9ab8ff816c.com, DOMAIN-SUFFIX,2716de5c33.9e1b47e1b9.com, DOMAIN-SUFFIX,33bbaf45e4.f9fd639740.com, DOMAIN-SUFFIX,35b51a2474.5ac36d146b.com …
- **reject-malware**：20380 → 20324（-56）
  - 新增：DOMAIN-SUFFIX,100.10.1.176, DOMAIN-SUFFIX,101.29.17.211, DOMAIN-SUFFIX,102.135.110.21, DOMAIN-SUFFIX,102.203.200.213, DOMAIN-SUFFIX,103.114.162.51, DOMAIN-SUFFIX,103.82.120.154, DOMAIN-SUFFIX,105.184.146.181, DOMAIN-SUFFIX,105.184.220.67 …
  - 删除：DOMAIN-SUFFIX,101.108.15.52, DOMAIN-SUFFIX,101.108.77.202, DOMAIN-SUFFIX,101.108.96.80, DOMAIN-SUFFIX,103.196.161.144, DOMAIN-SUFFIX,105.157.20.136, DOMAIN-SUFFIX,105.184.17.134, DOMAIN-SUFFIX,105.184.187.73, DOMAIN-SUFFIX,105.186.160.251 …
- **reject-tracker**：677 → 678（+1）
  - 新增：DOMAIN-SUFFIX,maestra.io
- **youtube**：177 → 178（+1）
  - 新增：DOMAIN-SUFFIX,youtube-3rd-party.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40257 | 81738 | 102062 |
| overseas | 18167 | 59648 | 79972 |
| overseas-return | 17028 | 58509 | 78833 |
| cn-mainland-lite | 13566 | 55047 | 75371 |

## 2026-12-14

- **reject-ads**：40659 → 40680（+21）
  - 新增：DOMAIN-SUFFIX,atlas5.co, DOMAIN-SUFFIX,bokeveryonegumming.com, DOMAIN-SUFFIX,cdn.l1native.com, DOMAIN-SUFFIX,claycandle.com, DOMAIN-SUFFIX,cougarblossom.com, DOMAIN-SUFFIX,dmpxs.com, DOMAIN-SUFFIX,doeeyeddear.com, DOMAIN-SUFFIX,eastcapelots.com …
- **reject-malware**：20332 → 20380（+48）
  - 新增：DOMAIN-SUFFIX,1.171.41.66, DOMAIN-SUFFIX,100.70.245.146, DOMAIN-SUFFIX,103.213.112.98, DOMAIN-SUFFIX,103.39.78.45, DOMAIN-SUFFIX,103.76.59.177, DOMAIN-SUFFIX,105.184.206.146, DOMAIN-SUFFIX,105.186.173.128, DOMAIN-SUFFIX,105.186.99.58 …
  - 删除：DOMAIN-SUFFIX,101.85.133.18, DOMAIN-SUFFIX,103.79.185.121, DOMAIN-SUFFIX,103.86.86.244, DOMAIN-SUFFIX,105.186.184.139, DOMAIN-SUFFIX,105.186.221.48, DOMAIN-SUFFIX,105.225.90.213, DOMAIN-SUFFIX,106.254.250.98, DOMAIN-SUFFIX,109.108.36.153 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40201 | 81558 | 101938 |
| overseas | 18119 | 59476 | 79856 |
| overseas-return | 16981 | 58338 | 78718 |
| cn-mainland-lite | 13523 | 54880 | 75260 |

## 2026-12-13

- **cn-ip6**：3422 → 3421（-1）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：40613 → 40659（+46）
  - 新增：DOMAIN-SUFFIX,48ii3ig63puv3plz.cfd, DOMAIN-SUFFIX,ad.alpham.co.kr, DOMAIN-SUFFIX,aeonialblouses.rest, DOMAIN-SUFFIX,airsomelarger.cyou, DOMAIN-SUFFIX,api.doem-0tpdlqj.com, DOMAIN-SUFFIX,arctiumplunger.com, DOMAIN-SUFFIX,bashirian.biz, DOMAIN-SUFFIX,boroka.org …
  - 删除：DOMAIN-SUFFIX,html-load.cc, DOMAIN-SUFFIX,html-load.com
- **reject-malware**：20275 → 20332（+57）
  - 新增：DOMAIN-SUFFIX,0gceg2w8jb4hkgq.s3.ap-south-1.amazonaws.com, DOMAIN-SUFFIX,101.200.220.118, DOMAIN-SUFFIX,103.110.22.67, DOMAIN-SUFFIX,103.26.82.213, DOMAIN-SUFFIX,105.186.109.53, DOMAIN-SUFFIX,105.224.240.109, DOMAIN-SUFFIX,105.224.57.67, DOMAIN-SUFFIX,106.14.58.169 …
  - 删除：DOMAIN-SUFFIX,101.108.149.184, DOMAIN-SUFFIX,103.120.63.69, DOMAIN-SUFFIX,103.76.59.177, DOMAIN-SUFFIX,105.184.11.78, DOMAIN-SUFFIX,105.184.25.143, DOMAIN-SUFFIX,105.186.143.114, DOMAIN-SUFFIX,105.186.213.188, DOMAIN-SUFFIX,105.186.237.172 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40201 | 81537 | 101869 |
| overseas | 18119 | 59455 | 79787 |
| overseas-return | 16981 | 58317 | 78649 |
| cn-mainland-lite | 13523 | 54859 | 75191 |

## 2026-12-12

- **ai**：235 → 243（+8）
  - 新增：DOMAIN,aicode.clients.google.com, DOMAIN,aicode.clients6.google.com, DOMAIN,alkalicore-pa.clients.google.com, DOMAIN,alkalimakersuite-pa.clients.google.com, DOMAIN,antigravity.static.usercontent.goog, DOMAIN,webchannel-alkalimakersuite-pa.clients.google.com, DOMAIN-SUFFIX,antigravity.google.com, DOMAIN-SUFFIX,qwen.com
- **ai-others**：173 → 181（+8）
  - 新增：DOMAIN,aicode.clients.google.com, DOMAIN,aicode.clients6.google.com, DOMAIN,alkalicore-pa.clients.google.com, DOMAIN,alkalimakersuite-pa.clients.google.com, DOMAIN,antigravity.static.usercontent.goog, DOMAIN,webchannel-alkalimakersuite-pa.clients.google.com, DOMAIN-SUFFIX,antigravity.google.com, DOMAIN-SUFFIX,qwen.com
- **cn-ip**：6230 → 6226（-4）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3423 → 3422（-1）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：20212 → 20275（+63）
  - 新增：DOMAIN-SUFFIX,100.70.39.100, DOMAIN-SUFFIX,101.108.64.49, DOMAIN-SUFFIX,103.187.199.91, DOMAIN-SUFFIX,103.26.82.49, DOMAIN-SUFFIX,103.76.85.17, DOMAIN-SUFFIX,103.96.96.35, DOMAIN-SUFFIX,105.186.160.138, DOMAIN-SUFFIX,105.224.108.158 …
  - 删除：DOMAIN-SUFFIX,1.2.185.92, DOMAIN-SUFFIX,101.108.9.4, DOMAIN-SUFFIX,101.200.220.118, DOMAIN-SUFFIX,103.173.173.98, DOMAIN-SUFFIX,103.252.90.105, DOMAIN-SUFFIX,104.238.34.222, DOMAIN-SUFFIX,105.184.139.80, DOMAIN-SUFFIX,105.184.158.225 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40202 | 81492 | 101767 |
| overseas | 18120 | 59410 | 79685 |
| overseas-return | 16982 | 58272 | 78547 |
| cn-mainland-lite | 13523 | 54813 | 75088 |

## 2026-12-11

- **cn-ip**：6260 → 6230（-30）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3416 → 3423（+7）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：40472 → 40613（+141）
  - 新增：DOMAIN-SUFFIX,07c225f3.online, DOMAIN-SUFFIX,2ktraffic.com, DOMAIN-SUFFIX,52bba41f4c0e048df22235447f6050b1.r2.cloudflarestorage.com, DOMAIN-SUFFIX,7zew4rv5fvpp4f.cfd, DOMAIN-SUFFIX,aboardyahoo.com, DOMAIN-SUFFIX,adone.yicha.jp, DOMAIN-SUFFIX,aforenowpear.com, DOMAIN-SUFFIX,ahuramazda.org …
  - 删除：DOMAIN-SUFFIX,fb.html-load.com, DOMAIN-SUFFIX,sng.link, DOMAIN-SUFFIX,stg.html-load.com
- **reject-malware**：20074 → 20212（+138）
  - 新增：DOMAIN-SUFFIX,101.23.120.174, DOMAIN-SUFFIX,103.26.104.209, DOMAIN-SUFFIX,104.234.124.191, DOMAIN-SUFFIX,105.184.135.115, DOMAIN-SUFFIX,105.198.0.22, DOMAIN-SUFFIX,105.224.192.172, DOMAIN-SUFFIX,105.224.33.129, DOMAIN-SUFFIX,106.110.208.133 …
  - 删除：DOMAIN-SUFFIX,0akw8w.com, DOMAIN-SUFFIX,101.108.8.2, DOMAIN-SUFFIX,105.184.213.176, DOMAIN-SUFFIX,105.186.220.180, DOMAIN-SUFFIX,105.186.95.116, DOMAIN-SUFFIX,105.187.32.75, DOMAIN-SUFFIX,109.25.123.70, DOMAIN-SUFFIX,112.248.105.114 …
- **reject-tracker**：674 → 677（+3）
  - 新增：DOMAIN-SUFFIX,onetext.com, DOMAIN-SUFFIX,quikly.com, DOMAIN-SUFFIX,revenuehero.io

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40199 | 81489 | 101701 |
| overseas | 18117 | 59407 | 79619 |
| overseas-return | 16979 | 58269 | 78481 |
| cn-mainland-lite | 13519 | 54809 | 75021 |

## 2026-12-10

- **ai**：233 → 235（+2）
  - 新增：DOMAIN-SUFFIX,qwen.ai, DOMAIN-SUFFIX,qwenlm.ai
- **ai-others**：171 → 173（+2）
  - 新增：DOMAIN-SUFFIX,qwen.ai, DOMAIN-SUFFIX,qwenlm.ai
- **cn**：6310 → 6309（-1）
  - 新增：DOMAIN-SUFFIX,qingtingfm.com
  - 删除：DOMAIN-SUFFIX,qwen.ai, DOMAIN-SUFFIX,qwenlm.ai
- **reject-ads**：40466 → 40472（+6）
  - 新增：DOMAIN-SUFFIX,ad-cdn.qingting.fm, DOMAIN-SUFFIX,ad-cdn.qtfm.cn, DOMAIN-SUFFIX,ad.qingting.fm, DOMAIN-SUFFIX,ad.qtfm.cn, DOMAIN-SUFFIX,adlaunch.qingting.fm, DOMAIN-SUFFIX,adlaunch.qtfm.cn
- **reject-malware**：19981 → 20074（+93）
  - 新增：DOMAIN-SUFFIX,1.70.76.126, DOMAIN-SUFFIX,101.51.148.76, DOMAIN-SUFFIX,102.135.110.39, DOMAIN-SUFFIX,102.220.163.30, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.76.59.177, DOMAIN-SUFFIX,105.155.51.33, DOMAIN-SUFFIX,105.155.59.49 …
  - 删除：DOMAIN-SUFFIX,101.108.69.64, DOMAIN-SUFFIX,101.109.243.108, DOMAIN-SUFFIX,101.255.92.202, DOMAIN-SUFFIX,101.74.52.251, DOMAIN-SUFFIX,101.99.76.207, DOMAIN-SUFFIX,103.101.85.165, DOMAIN-SUFFIX,103.101.85.173, DOMAIN-SUFFIX,103.123.98.220 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40222 | 81368 | 101442 |
| overseas | 18140 | 59286 | 79360 |
| overseas-return | 17002 | 58148 | 78222 |
| cn-mainland-lite | 13549 | 54695 | 74769 |

## 2026-12-09

- **cn-ip**：6270 → 6260（-10）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3415 → 3416（+1）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：19934 → 19981（+47）
  - 新增：DOMAIN-SUFFIX,101.108.250.194, DOMAIN-SUFFIX,103.101.153.27, DOMAIN-SUFFIX,105.224.70.205, DOMAIN-SUFFIX,110.4.13.252, DOMAIN-SUFFIX,112.251.226.238, DOMAIN-SUFFIX,112.4.110.22, DOMAIN-SUFFIX,112.78.185.154, DOMAIN-SUFFIX,113.235.15.208 …
  - 删除：DOMAIN-SUFFIX,02teste.cc, DOMAIN-SUFFIX,1.196.104.238, DOMAIN-SUFFIX,101.108.252.170, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.68.21.2, DOMAIN-SUFFIX,103.84.164.4, DOMAIN-SUFFIX,105.184.180.148, DOMAIN-SUFFIX,105.186.189.253 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40221 | 81361 | 101342 |
| overseas | 18139 | 59279 | 79260 |
| overseas-return | 17001 | 58141 | 78122 |
| cn-mainland-lite | 13548 | 54688 | 74669 |

## 2026-12-08

- **cn-ip**：6262 → 6270（+8）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3412 → 3415（+3）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：39060 → 40466（+1406）
  - 新增：DOMAIN-SUFFIX,05fb39c2b8.83ed0abe64.com, DOMAIN-SUFFIX,092dab5c34.ee06d8c0f3.com, DOMAIN-SUFFIX,0ac57c747e.8b81ffcb90.com, DOMAIN-SUFFIX,0bfb38fa62.ad6afd1671.com, DOMAIN-SUFFIX,1a0886d72a.0b206686c8.com, DOMAIN-SUFFIX,1aurl.net, DOMAIN-SUFFIX,1i.i1niv63oyb2z2vth.cyou, DOMAIN-SUFFIX,1oga.com …
  - 删除：DOMAIN-SUFFIX,0241190085.2b178ee32a.com, DOMAIN-SUFFIX,03f8e481e5.119dbc9238.com, DOMAIN-SUFFIX,06535ece62.5101c555fc.com, DOMAIN-SUFFIX,0c6bdc3ecc.cfabf1ef11.com, DOMAIN-SUFFIX,1492b67edf.1fa25f6cc1.com, DOMAIN-SUFFIX,359ee5b1d7.790e74d0c5.com, DOMAIN-SUFFIX,3c6c1c8f3e.606f307b0e.com, DOMAIN-SUFFIX,3c9f5dc29d.6ff38f6d1b.com …
- **reject-malware**：19836 → 19934（+98）
  - 新增：DOMAIN-SUFFIX,100.10.5.73, DOMAIN-SUFFIX,101.255.92.202, DOMAIN-SUFFIX,102.185.203.157, DOMAIN-SUFFIX,103.26.86.241, DOMAIN-SUFFIX,103.31.103.127, DOMAIN-SUFFIX,103.47.145.182, DOMAIN-SUFFIX,103.72.56.236, DOMAIN-SUFFIX,104.219.248.200 …
  - 删除：DOMAIN-SUFFIX,103.160.130.178, DOMAIN-SUFFIX,103.167.175.111, DOMAIN-SUFFIX,103.49.130.10, DOMAIN-SUFFIX,105.184.177.144, DOMAIN-SUFFIX,105.184.232.230, DOMAIN-SUFFIX,105.224.242.127, DOMAIN-SUFFIX,112.231.205.143, DOMAIN-SUFFIX,112.248.17.144 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40230 | 81370 | 101304 |
| overseas | 18148 | 59288 | 79222 |
| overseas-return | 17010 | 58150 | 78084 |
| cn-mainland-lite | 13558 | 54698 | 74632 |

## 2026-12-07

- **cn-ip**：6266 → 6262（-4）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3415 → 3412（-3）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：39006 → 39060（+54）
  - 新增：DOMAIN-SUFFIX,ad.stuffserve.me, DOMAIN-SUFFIX,ads.bizwd.net, DOMAIN-SUFFIX,agtcmuohbt.in, DOMAIN-SUFFIX,becostnaim.cyou, DOMAIN-SUFFIX,bellesae.com, DOMAIN-SUFFIX,chelaepentrit.click, DOMAIN-SUFFIX,deslimecestuy.click, DOMAIN-SUFFIX,dewaxeyrir.cfd …
  - 删除：DOMAIN-SUFFIX,prebid.setupad.io
- **reject-malware**：19830 → 19836（+6）
  - 新增：DOMAIN-SUFFIX,102.36.158.117, DOMAIN-SUFFIX,103.110.19.60, DOMAIN-SUFFIX,103.247.164.242, DOMAIN-SUFFIX,103.83.145.186, DOMAIN-SUFFIX,105.154.106.213, DOMAIN-SUFFIX,105.156.76.25, DOMAIN-SUFFIX,105.184.91.154, DOMAIN-SUFFIX,105.224.24.252 …
  - 删除：DOMAIN-SUFFIX,1.61.151.195, DOMAIN-SUFFIX,101.108.253.190, DOMAIN-SUFFIX,101.108.6.60, DOMAIN-SUFFIX,103.18.13.54, DOMAIN-SUFFIX,104.219.248.200, DOMAIN-SUFFIX,104.250.238.131, DOMAIN-SUFFIX,105.156.250.235, DOMAIN-SUFFIX,105.184.113.151 …
- **reject-tracker**：673 → 674（+1）
  - 新增：DOMAIN-SUFFIX,tray.com.br

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40219 | 79953 | 99789 |
| overseas | 18137 | 57871 | 77707 |
| overseas-return | 16999 | 56733 | 76569 |
| cn-mainland-lite | 13550 | 53284 | 73120 |

## 2026-12-06

- **cn-ip**：6267 → 6266（-1）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3419 → 3415（-4）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18350 → 18356（+6）
  - 新增：DOMAIN-SUFFIX,bybit.eu, DOMAIN-SUFFIX,bybit.kz, DOMAIN-SUFFIX,bybit.org, DOMAIN-SUFFIX,ffbbbdc6d3c353211fe2ba39c9f744cd.com, DOMAIN-SUFFIX,ffe390afd658c19dcbf707e0597b846d.de, DOMAIN-SUFFIX,wsot2022.com
- **reject-ads**：38997 → 39006（+9）
  - 新增：DOMAIN-SUFFIX,abosoutas.click, DOMAIN-SUFFIX,accostdubbeh.com, DOMAIN-SUFFIX,accurseionizes.qpon, DOMAIN-SUFFIX,alrunacassiecasque.cfd, DOMAIN-SUFFIX,brushetlengthychorous.cyou, DOMAIN-SUFFIX,gozelora.com, DOMAIN-SUFFIX,lorienvampey.rest, DOMAIN-SUFFIX,mn.rlcdn.com …
- **reject-malware**：19725 → 19830（+105）
  - 新增：DOMAIN-SUFFIX,1.171.15.140, DOMAIN-SUFFIX,103.47.145.226, DOMAIN-SUFFIX,105.157.28.84, DOMAIN-SUFFIX,105.184.114.199, DOMAIN-SUFFIX,105.184.43.32, DOMAIN-SUFFIX,105.186.249.95, DOMAIN-SUFFIX,105.186.84.74, DOMAIN-SUFFIX,105.224.80.81 …
  - 删除：DOMAIN-SUFFIX,0rder-ver1f2345.com, DOMAIN-SUFFIX,103.226.187.112, DOMAIN-SUFFIX,103.247.164.242, DOMAIN-SUFFIX,105.184.69.210, DOMAIN-SUFFIX,105.186.69.206, DOMAIN-SUFFIX,106.1.9.225, DOMAIN-SUFFIX,109.166.211.222, DOMAIN-SUFFIX,112.239.96.243 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40226 | 79905 | 99735 |
| overseas | 18144 | 57823 | 77653 |
| overseas-return | 17006 | 56685 | 76515 |
| cn-mainland-lite | 13554 | 53233 | 73063 |

## 2026-12-05

- **ai**：231 → 233（+2）
  - 新增：DOMAIN-SUFFIX,openaimerge.com, DOMAIN-SUFFIX,searchgpt.com
- **ai-openai**：20 → 22（+2）
  - 新增：DOMAIN-SUFFIX,openaimerge.com, DOMAIN-SUFFIX,searchgpt.com
- **cn-ip**：6255 → 6267（+12）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3432 → 3419（-13）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：38974 → 38997（+23）
  - 新增：DOMAIN-SUFFIX,112.news, DOMAIN-SUFFIX,ad287.com, DOMAIN-SUFFIX,algorbid.com, DOMAIN-SUFFIX,archive-digger.com, DOMAIN-SUFFIX,archonph.com, DOMAIN-SUFFIX,clear-vine.com, DOMAIN-SUFFIX,clicks2.com, DOMAIN-SUFFIX,d2k9e2m2.aacdn.net …
  - 删除：DOMAIN-SUFFIX,echo.teasernet.ru
- **reject-malware**：19450 → 19725（+275）
  - 新增：DOMAIN-SUFFIX,1.117.74.144, DOMAIN-SUFFIX,1.15.82.253, DOMAIN-SUFFIX,100.10.4.107, DOMAIN-SUFFIX,101.200.72.6, DOMAIN-SUFFIX,101.35.137.250, DOMAIN-SUFFIX,101.37.167.149, DOMAIN-SUFFIX,101.42.255.92, DOMAIN-SUFFIX,102.204.223.218 …
  - 删除：DOMAIN-SUFFIX,101.133.225.51, DOMAIN-SUFFIX,103.111.23.14, DOMAIN-SUFFIX,103.18.13.1, DOMAIN-SUFFIX,105.184.42.145, DOMAIN-SUFFIX,105.224.37.110, DOMAIN-SUFFIX,106.40.242.20, DOMAIN-SUFFIX,110.39.41.202, DOMAIN-SUFFIX,110.4.13.252 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40225 | 79895 | 99620 |
| overseas | 18149 | 57819 | 77544 |
| overseas-return | 17011 | 56681 | 76406 |
| cn-mainland-lite | 13555 | 53225 | 72950 |

## 2026-12-03

- **cn**：6298 → 6310（+12）
  - 新增：DOMAIN-SUFFIX,96225.com, DOMAIN-SUFFIX,cyctapp.com, DOMAIN-SUFFIX,fmetro.net, DOMAIN-SUFFIX,fzmtr.com, DOMAIN-SUFFIX,gzyct.com, DOMAIN-SUFFIX,hmhpay.com, DOMAIN-SUFFIX,hzmetro.com, DOMAIN-SUFFIX,hzmetro.net …
  - 删除：DOMAIN-SUFFIX,xihuan
- **proxy**：18349 → 18350（+1）
  - 新增：DOMAIN-SUFFIX,payzonaecom.com
- **reject-ads**：38951 → 38974（+23）
  - 新增：DOMAIN-SUFFIX,1ts21.top, DOMAIN-SUFFIX,ads.vk.ru, DOMAIN-SUFFIX,adsupplyadshost.com, DOMAIN-SUFFIX,annualunion.com, DOMAIN-SUFFIX,asiafilm.org, DOMAIN-SUFFIX,brinkhertzunjustly.com, DOMAIN-SUFFIX,carwheelcn.com, DOMAIN-SUFFIX,cenoobi.run …
  - 删除：DOMAIN-SUFFIX,a.jentii.online, DOMAIN-SUFFIX,cot.nomarax.com, DOMAIN-SUFFIX,s.dsilbm.com, DOMAIN-SUFFIX,s.dstmsz.click, DOMAIN-SUFFIX,s.gfwiwi.com, DOMAIN-SUFFIX,s.gqcyumr.com, DOMAIN-SUFFIX,s.nwcrzarmm.com, DOMAIN-SUFFIX,s.srabwiroq.com …
- **reject-malware**：19336 → 19450（+114）
  - 新增：DOMAIN-SUFFIX,1.14.181.139, DOMAIN-SUFFIX,1.55.85.93, DOMAIN-SUFFIX,1.94.146.36, DOMAIN-SUFFIX,101.108.255.155, DOMAIN-SUFFIX,101.133.225.51, DOMAIN-SUFFIX,101.3.133.78, DOMAIN-SUFFIX,102.220.160.22, DOMAIN-SUFFIX,103.10.228.28 …
  - 删除：DOMAIN-SUFFIX,103.164.128.184, DOMAIN-SUFFIX,103.18.14.116, DOMAIN-SUFFIX,103.90.207.13, DOMAIN-SUFFIX,105.156.34.74, DOMAIN-SUFFIX,105.184.31.171, DOMAIN-SUFFIX,105.184.46.169, DOMAIN-SUFFIX,105.186.70.178, DOMAIN-SUFFIX,105.186.83.56 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40224 | 79871 | 99321 |
| overseas | 18148 | 57795 | 77245 |
| overseas-return | 17010 | 56657 | 76107 |
| cn-mainland-lite | 13541 | 53188 | 72638 |
