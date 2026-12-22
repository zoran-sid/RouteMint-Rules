# 变更日志

由每日构建自动生成。只记录规则层面的变化，格式变化不计。

## 2026-12-22

- **cn-ip**：6244 → 6237（-7）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3480 → 3434（-46）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:256::/32,no-resolve, IP-CIDR6,2001:4438::/32,no-resolve, IP-CIDR6,2001:4510::/29,no-resolve, IP-CIDR6,2001:678:12b8::/48,no-resolve, IP-CIDR6,2001:678:12c4::/48,no-resolve …
- **proxy**：18379 → 18380（+1）
  - 新增：DOMAIN-SUFFIX,volna.top
- **reject-ads**：40840 → 40846（+6）
  - 新增：DOMAIN-SUFFIX,clovehall.com, DOMAIN-SUFFIX,edaukooru.net, DOMAIN-SUFFIX,freshoutlook.net, DOMAIN-SUFFIX,muleoutlaw.com, DOMAIN-SUFFIX,truescuba.com, DOMAIN-SUFFIX,wentasunder.com
- **reject-malware**：21121 → 21231（+110）
  - 新增：DOMAIN-SUFFIX,0089.mywbe3.com, DOMAIN-SUFFIX,07tjx8ho6pnr7.s3.ap-south-1.amazonaws.com, DOMAIN-SUFFIX,1.62.87.122, DOMAIN-SUFFIX,101.3.45.22, DOMAIN-SUFFIX,102.184.151.56, DOMAIN-SUFFIX,103.123.98.220, DOMAIN-SUFFIX,103.129.181.200, DOMAIN-SUFFIX,103.180.241.200 …
  - 删除：DOMAIN-SUFFIX,0.232.205.92.host.secureserver.net, DOMAIN-SUFFIX,1.23.99.116, DOMAIN-SUFFIX,102.220.161.39, DOMAIN-SUFFIX,103.168.67.55, DOMAIN-SUFFIX,103.18.13.63, DOMAIN-SUFFIX,103.226.249.227, DOMAIN-SUFFIX,105.184.100.224, DOMAIN-SUFFIX,105.184.83.103 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40232 | 81756 | 102987 |
| overseas | 18126 | 59650 | 80881 |
| overseas-return | 16987 | 58511 | 79742 |
| cn-mainland-lite | 13516 | 55040 | 76271 |

## 2026-12-20

- **ai**：252 → 253（+1）
  - 新增：DOMAIN-SUFFIX,kling.ai
- **ai-others**：189 → 190（+1）
  - 新增：DOMAIN-SUFFIX,kling.ai
- **cn**：6313 → 6315（+2）
  - 新增：DOMAIN-SUFFIX,stepfun.com, DOMAIN-SUFFIX,unisound.com
- **cn-ip**：6237 → 6244（+7）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3434 → 3480（+46）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:256::/32, IP-CIDR6,2001:4438::/32, IP-CIDR6,2001:4510::/29, IP-CIDR6,2001:678:12b8::/48, IP-CIDR6,2001:678:12c4::/48 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **game-platform**：484 → 506（+22）
  - 新增：DOMAIN,riotgamespatcher-a.akamaihd.net, DOMAIN-SUFFIX,arcane.com, DOMAIN-SUFFIX,bandletale.com, DOMAIN-SUFFIX,competetft.com, DOMAIN-SUFFIX,emea-competitiveops.com, DOMAIN-SUFFIX,hextechmayhem.com, DOMAIN-SUFFIX,playriftbound.com, DOMAIN-SUFFIX,playruneterra.com …
- **proxy**：18371 → 18379（+8）
  - 新增：DOMAIN-SUFFIX,beastgames.com, DOMAIN-SUFFIX,beastphilanthropy.org, DOMAIN-SUFFIX,feastables.com, DOMAIN-SUFFIX,lunchly.com, DOMAIN-SUFFIX,mrbeast.store, DOMAIN-SUFFIX,mrbeastburger.com, DOMAIN-SUFFIX,mrbeastjobs.com, DOMAIN-SUFFIX,themostdangerousgames.com
- **reject-malware**：20774 → 21121（+347）
  - 新增：DOMAIN-SUFFIX,1.55.85.138, DOMAIN-SUFFIX,1.62.157.151, DOMAIN-SUFFIX,100.76.232.45, DOMAIN-SUFFIX,101.32.216.220, DOMAIN-SUFFIX,101.32.7.36, DOMAIN-SUFFIX,103.11.62.147, DOMAIN-SUFFIX,103.121.91.75, DOMAIN-SUFFIX,103.168.182.214 …
  - 删除：DOMAIN-SUFFIX,03teste.com, DOMAIN-SUFFIX,101.108.12.162, DOMAIN-SUFFIX,101.108.243.3, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.90.207.13, DOMAIN-SUFFIX,105.184.34.106, DOMAIN-SUFFIX,105.184.49.141, DOMAIN-SUFFIX,105.186.183.234 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40284 | 81802 | 102923 |
| overseas | 18179 | 59697 | 80818 |
| overseas-return | 17040 | 58558 | 79679 |
| cn-mainland-lite | 13523 | 55041 | 76162 |

## 2026-12-19

无规则变化。

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40198 | 81716 | 102490 |
| overseas | 18101 | 59619 | 80393 |
| overseas-return | 16962 | 58480 | 79254 |
| cn-mainland-lite | 13491 | 55009 | 75783 |
