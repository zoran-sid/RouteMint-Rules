# 变更日志

由每日构建自动生成。只记录规则层面的变化，格式变化不计。

## 2027-01-02

- **cn-ip**：6241 → 6246（+5）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3428 → 3432（+4）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：22262 → 22308（+46）
  - 新增：DOMAIN-SUFFIX,0c341048.lazyrabbit.pages.dev, DOMAIN-SUFFIX,0wvgrcrsf82k.youranjushgds.com, DOMAIN-SUFFIX,100.10.4.158, DOMAIN-SUFFIX,101.53.225.60, DOMAIN-SUFFIX,101.53.233.141, DOMAIN-SUFFIX,103.214.22.127, DOMAIN-SUFFIX,103.216.141.62, DOMAIN-SUFFIX,103.240.211.121 …
  - 删除：DOMAIN-SUFFIX,101.108.134.155, DOMAIN-SUFFIX,101.108.79.252, DOMAIN-SUFFIX,102.220.160.93, DOMAIN-SUFFIX,103.245.237.10, DOMAIN-SUFFIX,105.184.84.90, DOMAIN-SUFFIX,105.187.30.149, DOMAIN-SUFFIX,105.224.47.137, DOMAIN-SUFFIX,105.225.111.24 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40407 | 82401 | 104709 |
| overseas | 18296 | 60290 | 82598 |
| overseas-return | 17136 | 59130 | 81438 |
| cn-mainland-lite | 13667 | 55661 | 77969 |

## 2027-01-01

- **cn**：6344 → 6449（+105）
  - 新增：DOMAIN-SUFFIX,21wecan.com, DOMAIN-SUFFIX,263xmail.com, DOMAIN-SUFFIX,360che.com, DOMAIN-SUFFIX,5i5j.com, DOMAIN-SUFFIX,aibank.com, DOMAIN-SUFFIX,aidaxue.com, DOMAIN-SUFFIX,aifuwus.com, DOMAIN-SUFFIX,apusic.com …
- **cn-ip**：6242 → 6241（-1）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3433 → 3428（-5）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18400 → 18401（+1）
  - 新增：DOMAIN-SUFFIX,tt.ru
- **reject-malware**：22179 → 22262（+83）
  - 新增：DOMAIN-SUFFIX,1.179.245.251, DOMAIN-SUFFIX,1.70.76.209, DOMAIN-SUFFIX,100.10.4.168, DOMAIN-SUFFIX,100.10.4.44, DOMAIN-SUFFIX,101.53.225.111, DOMAIN-SUFFIX,102.220.161.19, DOMAIN-SUFFIX,103.118.255.215, DOMAIN-SUFFIX,103.158.97.84 …
  - 删除：DOMAIN-SUFFIX,1.61.216.113, DOMAIN-SUFFIX,101.108.76.181, DOMAIN-SUFFIX,101.74.154.151, DOMAIN-SUFFIX,103.76.59.177, DOMAIN-SUFFIX,105.184.34.53, DOMAIN-SUFFIX,105.184.51.38, DOMAIN-SUFFIX,105.184.94.10, DOMAIN-SUFFIX,105.186.171.99 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40398 | 82392 | 104654 |
| overseas | 18287 | 60281 | 82543 |
| overseas-return | 17127 | 59121 | 81383 |
| cn-mainland-lite | 13662 | 55656 | 77918 |

## 2026-12-31

- **ai**：259 → 260（+1）
  - 新增：DOMAIN-SUFFIX,workbuddy.ai
- **ai-others**：196 → 197（+1）
  - 新增：DOMAIN-SUFFIX,workbuddy.ai
- **cn**：6342 → 6344（+2）
  - 新增：DOMAIN-SUFFIX,effirst.com, DOMAIN-SUFFIX,ngarihealth.com
- **cn-ip**：6248 → 6242（-6）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3431 → 3433（+2）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **game-platform**：506 → 507（+1）
  - 新增：DOMAIN-SUFFIX,blzstatic.com
- **google**：627 → 628（+1）
  - 新增：DOMAIN-SUFFIX,googlegroups.com
- **max**：64 → 65（+1）
  - 新增：DOMAIN,d1mgq2hv32qvw2.cloudfront.net
- **proxy**：18396 → 18400（+4）
  - 新增：DOMAIN-SUFFIX,nudeov.com, DOMAIN-SUFFIX,protobuf.dev, DOMAIN-SUFFIX,scriptcat.org, DOMAIN-SUFFIX,vneshtbank.ru
- **reject-ads**：41312 → 41313（+1）
  - 新增：DOMAIN-SUFFIX,adsbygoogle.com
- **reject-malware**：22154 → 22179（+25）
  - 新增：DOMAIN-SUFFIX,102.220.161.192, DOMAIN-SUFFIX,103.254.205.202, DOMAIN-SUFFIX,103.26.83.28, DOMAIN-SUFFIX,103.78.81.106, DOMAIN-SUFFIX,105.184.224.57, DOMAIN-SUFFIX,105.184.51.244, DOMAIN-SUFFIX,105.184.58.218, DOMAIN-SUFFIX,105.186.79.6 …
  - 删除：DOMAIN-SUFFIX,101.108.6.61, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.226.124.232, DOMAIN-SUFFIX,103.87.194.116, DOMAIN-SUFFIX,105.186.149.113, DOMAIN-SUFFIX,105.224.32.139, DOMAIN-SUFFIX,105.226.5.38, DOMAIN-SUFFIX,106.58.110.228 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40298 | 82292 | 104471 |
| overseas | 18188 | 60182 | 82361 |
| overseas-return | 17028 | 59022 | 81201 |
| cn-mainland-lite | 13558 | 55552 | 77731 |

## 2026-12-30

- **ai**：258 → 259（+1）
  - 新增：DOMAIN-SUFFIX,google.ai
- **ai-others**：195 → 196（+1）
  - 新增：DOMAIN-SUFFIX,google.ai
- **cn**：6317 → 6342（+25）
  - 新增：DOMAIN-SUFFIX,allsaints.group, DOMAIN-SUFFIX,allsaints.site, DOMAIN-SUFFIX,allsaints.tv, DOMAIN-SUFFIX,allsaintsm.com, DOMAIN-SUFFIX,allsaintsmusic.com, DOMAIN-SUFFIX,asofme.com, DOMAIN-SUFFIX,asofone.com, DOMAIN-SUFFIX,asofone.xyz …
- **cn-ip**：6240 → 6248（+8）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3430 → 3431（+1）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **dev**：87 → 67（-20）
  - 删除：DOMAIN,productionresultssa0.blob.core.windows.net, DOMAIN,productionresultssa1.blob.core.windows.net, DOMAIN,productionresultssa10.blob.core.windows.net, DOMAIN,productionresultssa11.blob.core.windows.net, DOMAIN,productionresultssa12.blob.core.windows.net, DOMAIN,productionresultssa13.blob.core.windows.net, DOMAIN,productionresultssa14.blob.core.windows.net, DOMAIN,productionresultssa15.blob.core.windows.net …
- **microsoft**：555 → 558（+3）
  - 新增：DOMAIN-SUFFIX,azurecr.io, DOMAIN-SUFFIX,int-azure-api.net, DOMAIN-SUFFIX,windows-ppe.net
- **proxy**：18386 → 18396（+10）
  - 新增：DOMAIN,zftksc.cdn-settings.appsflyersdk.com, DOMAIN,zftksc.launches.appsflyersdk.com, DOMAIN-SUFFIX,alive.bar, DOMAIN-SUFFIX,getsentry.com, DOMAIN-SUFFIX,nano.org, DOMAIN-SUFFIX,regprivate.ru, DOMAIN-SUFFIX,sentry-cdn.com, DOMAIN-SUFFIX,sentry.dev …
  - 删除：DOMAIN-SUFFIX,azurecr.io
- **reject-ads**：41322 → 41312（-10）
  - 新增：DOMAIN,ads-api.twitter.com, DOMAIN-SUFFIX,handymanta.com
  - 删除：DOMAIN-SUFFIX,analytics.tiktok.com, DOMAIN-SUFFIX,appsflyersdk.com, DOMAIN-SUFFIX,datayi.cn, DOMAIN-SUFFIX,getsentry.com, DOMAIN-SUFFIX,gio.ren, DOMAIN-SUFFIX,giocdn.com, DOMAIN-SUFFIX,growin.cn, DOMAIN-SUFFIX,growingio.cn …
- **reject-malware**：22016 → 22154（+138）
  - 新增：DOMAIN-SUFFIX,1.188.253.156, DOMAIN-SUFFIX,100.10.5.210, DOMAIN-SUFFIX,101.108.159.137, DOMAIN-SUFFIX,101.12.121.2, DOMAIN-SUFFIX,102.205.124.59, DOMAIN-SUFFIX,102.220.160.141, DOMAIN-SUFFIX,102.33.34.42, DOMAIN-SUFFIX,103.186.77.74 …
  - 删除：DOMAIN-SUFFIX,1.58.121.106, DOMAIN-SUFFIX,101.108.102.23, DOMAIN-SUFFIX,101.108.60.160, DOMAIN-SUFFIX,101.108.73.165, DOMAIN-SUFFIX,101.108.97.215, DOMAIN-SUFFIX,101.108.99.43, DOMAIN-SUFFIX,101.132.83.252, DOMAIN-SUFFIX,103.136.137.73 …
- **tiktok**：36 → 40（+4）
  - 新增：DOMAIN,roovza-launches.appsflyersdk.com, DOMAIN,roovza.inapps.appsflyersdk.com, DOMAIN,roovza.launches.appsflyersdk.com, DOMAIN,roovza.skadsdk.appsflyersdk.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40292 | 82285 | 104439 |
| overseas | 18186 | 60179 | 82333 |
| overseas-return | 17028 | 59021 | 81175 |
| cn-mainland-lite | 13560 | 55553 | 77707 |

## 2026-12-29

无规则变化。

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40260 | 82263 | 104279 |
| overseas | 18147 | 60150 | 82166 |
| overseas-return | 16993 | 58996 | 81012 |
| cn-mainland-lite | 13526 | 55529 | 77545 |

## 2026-12-28

- **ai**：256 → 258（+2）
  - 新增：DOMAIN,stitch.googleapis.com, DOMAIN-SUFFIX,stitch.google.com
- **ai-others**：193 → 195（+2）
  - 新增：DOMAIN,stitch.googleapis.com, DOMAIN-SUFFIX,stitch.google.com
- **cn-ip**：6244 → 6240（-4）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3425 → 3430（+5）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18385 → 18386（+1）
  - 新增：DOMAIN-SUFFIX,v2ex.pro
- **reject-ads**：40847 → 41322（+475）
  - 新增：DOMAIN-SUFFIX,04ed8ad350.5927766685.com, DOMAIN-SUFFIX,0519059720.2a2747444a.com, DOMAIN-SUFFIX,1.97lntwr738952z22up2198g.cyou, DOMAIN-SUFFIX,1.eo145lzbx5hw2wpq.cfd, DOMAIN-SUFFIX,1.t9v34p4etn95r9exc7ep.cyou, DOMAIN-SUFFIX,13uezuu5b.rpf9koe6k15rru.cfd, DOMAIN-SUFFIX,15d01af175.a1c955f039.com, DOMAIN-SUFFIX,15xy22841.rzg477k2ykex43.cfd …
  - 删除：DOMAIN-SUFFIX,0bd426eab7.13728c1810.com, DOMAIN-SUFFIX,0d007b9ed4.e091049a84.com, DOMAIN-SUFFIX,0d34238250.42299b10ef.com, DOMAIN-SUFFIX,10f08b9ab4.d033093f1f.com, DOMAIN-SUFFIX,18cfe73bfa.800482112b.com, DOMAIN-SUFFIX,20cf12ac8e.de2bdad928.com, DOMAIN-SUFFIX,288a224bc3.ee2b93a3a4.com, DOMAIN-SUFFIX,2c15e32f3f.7d6958cb00.com …
- **reject-malware**：21797 → 22016（+219）
  - 新增：DOMAIN-SUFFIX,1.71.249.133, DOMAIN-SUFFIX,100.10.5.115, DOMAIN-SUFFIX,101.108.4.183, DOMAIN-SUFFIX,103.25.81.230, DOMAIN-SUFFIX,104.105.204.49, DOMAIN-SUFFIX,105.158.34.186, DOMAIN-SUFFIX,105.184.137.174, DOMAIN-SUFFIX,105.184.206.167 …
  - 删除：DOMAIN-SUFFIX,101.109.81.93, DOMAIN-SUFFIX,101.29.42.96, DOMAIN-SUFFIX,103.166.103.151, DOMAIN-SUFFIX,103.18.254.193, DOMAIN-SUFFIX,105.184.120.70, DOMAIN-SUFFIX,105.184.254.66, DOMAIN-SUFFIX,105.184.76.93, DOMAIN-SUFFIX,105.184.91.132 …
- **telegram**：31 → 32（+1）
  - 新增：DOMAIN-SUFFIX,stel.com, IP-CIDR,149.154.160.0/20, IP-CIDR,185.76.151.0/24, IP-CIDR,91.108.16.0/21, IP-CIDR,91.108.4.0/22, IP-CIDR,91.108.56.0/22, IP-CIDR,91.108.8.0/21, IP-CIDR6,2001:67c:4e8::/48 …
  - 删除：IP-CIDR,149.154.160.0/20,no-resolve, IP-CIDR,185.76.151.0/24,no-resolve, IP-CIDR,91.108.16.0/21,no-resolve, IP-CIDR,91.108.4.0/22,no-resolve, IP-CIDR,91.108.56.0/22,no-resolve, IP-CIDR,91.108.8.0/21,no-resolve, IP-CIDR6,2001:67c:4e8::/48,no-resolve, IP-CIDR6,2001:b28:f23c::/47,no-resolve …
- **youtube**：178 → 193（+15）
  - 新增：DOMAIN,jnn-pa.googleapis.com, DOMAIN,wide-youtube.l.google.com, DOMAIN,youtube-ui.l.google.com, DOMAIN,youtube.googleapis.com, DOMAIN,youtubeembeddedplayer.googleapis.com, DOMAIN,youtubei.googleapis.com, DOMAIN-SUFFIX,youtube.co.it, DOMAIN-SUFFIX,youtube.co.me …
  - 删除：DOMAIN-SUFFIX,wide-youtube.l.google.com, DOMAIN-SUFFIX,youtube-ui.l.google.com, DOMAIN-SUFFIX,youtube.googleapis.com, DOMAIN-SUFFIX,youtubeembeddedplayer.googleapis.com, DOMAIN-SUFFIX,youtubei.googleapis.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40260 | 82263 | 104279 |
| overseas | 18147 | 60150 | 82166 |
| overseas-return | 16993 | 58996 | 81012 |
| cn-mainland-lite | 13526 | 55529 | 77545 |

## 2026-12-27

- **cn-ip**：6243 → 6244（+1）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3429 → 3425（-4）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：21717 → 21797（+80）
  - 新增：DOMAIN-SUFFIX,1.10.255.111, DOMAIN-SUFFIX,1.177.63.27, DOMAIN-SUFFIX,103.240.211.121, DOMAIN-SUFFIX,103.78.81.106, DOMAIN-SUFFIX,103.98.37.218, DOMAIN-SUFFIX,104.233.0.31, DOMAIN-SUFFIX,105.155.61.177, DOMAIN-SUFFIX,105.184.114.36 …
  - 删除：DOMAIN-SUFFIX,1.61.219.148, DOMAIN-SUFFIX,101.108.96.224, DOMAIN-SUFFIX,105.184.130.169, DOMAIN-SUFFIX,105.184.95.225, DOMAIN-SUFFIX,105.186.118.148, DOMAIN-SUFFIX,105.224.118.151, DOMAIN-SUFFIX,105.224.60.222, DOMAIN-SUFFIX,105.97.188.214 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40240 | 81768 | 103565 |
| overseas | 18129 | 59657 | 81454 |
| overseas-return | 16990 | 58518 | 80315 |
| cn-mainland-lite | 13528 | 55056 | 76853 |

## 2026-12-26

- **cn-ip**：6236 → 6243（+7）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3431 → 3429（-2）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：21412 → 21717（+305）
  - 新增：DOMAIN-SUFFIX,1.54.179.94, DOMAIN-SUFFIX,1.72.140.84, DOMAIN-SUFFIX,101.108.252.248, DOMAIN-SUFFIX,101.109.232.124, DOMAIN-SUFFIX,101.168.54.35, DOMAIN-SUFFIX,101.255.92.205, DOMAIN-SUFFIX,101.43.115.8, DOMAIN-SUFFIX,102.117.235.52 …
  - 删除：DOMAIN-SUFFIX,101.108.105.139, DOMAIN-SUFFIX,101.58.112.120, DOMAIN-SUFFIX,102.214.109.147, DOMAIN-SUFFIX,103.167.175.121, DOMAIN-SUFFIX,105.155.23.96, DOMAIN-SUFFIX,105.184.188.211, DOMAIN-SUFFIX,105.184.22.217, DOMAIN-SUFFIX,105.184.253.31 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40243 | 81771 | 103488 |
| overseas | 18132 | 59660 | 81377 |
| overseas-return | 16993 | 58521 | 80238 |
| cn-mainland-lite | 13527 | 55055 | 76772 |

## 2026-12-25

- **cn**：6315 → 6317（+2）
  - 新增：DOMAIN-SUFFIX,geevisit.com, DOMAIN-SUFFIX,gsensebot.com
- **reject-malware**：21429 → 21412（-17）
  - 新增：DOMAIN-SUFFIX,1.171.28.15, DOMAIN-SUFFIX,102.23.89.5, DOMAIN-SUFFIX,103.242.27.141, DOMAIN-SUFFIX,103.5.135.190, DOMAIN-SUFFIX,104.233.0.33, DOMAIN-SUFFIX,105.158.199.65, DOMAIN-SUFFIX,105.184.185.84, DOMAIN-SUFFIX,105.184.187.175 …
  - 删除：DOMAIN-SUFFIX,1.70.76.87, DOMAIN-SUFFIX,101.108.11.84, DOMAIN-SUFFIX,101.109.81.209, DOMAIN-SUFFIX,103.18.13.203, DOMAIN-SUFFIX,103.184.95.162, DOMAIN-SUFFIX,103.240.211.121, DOMAIN-SUFFIX,103.74.5.124, DOMAIN-SUFFIX,105.184.236.68 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40238 | 81766 | 103178 |
| overseas | 18127 | 59655 | 81067 |
| overseas-return | 16988 | 58516 | 79928 |
| cn-mainland-lite | 13520 | 55048 | 76460 |

## 2026-12-24

- **ai**：253 → 256（+3）
  - 新增：DOMAIN,aicode.googleapis.com, DOMAIN,aida.googleapis.com, DOMAIN,aisandbox-pa.googleapis.com, DOMAIN,alkalimakersuiteapplets.pa.clients.google.com, DOMAIN,alkalimakersuiteapplets.pa.clients6.google.com, DOMAIN,geller-pa.googleapis.com, DOMAIN,labstailwind.pa.googleapis.com, DOMAIN,proactivebackend-pa.googleapis.com …
  - 删除：DOMAIN,ai.google.dev, DOMAIN-SUFFIX,aicode.googleapis.com, DOMAIN-SUFFIX,aida.googleapis.com, DOMAIN-SUFFIX,aisandbox-pa.googleapis.com, DOMAIN-SUFFIX,geller-pa.googleapis.com, DOMAIN-SUFFIX,labstailwind.pa.googleapis.com, DOMAIN-SUFFIX,proactivebackend-pa.googleapis.com, DOMAIN-SUFFIX,robinfrontend-pa.googleapis.com
- **ai-others**：190 → 193（+3）
  - 新增：DOMAIN,aicode.googleapis.com, DOMAIN,aida.googleapis.com, DOMAIN,aisandbox-pa.googleapis.com, DOMAIN,alkalimakersuiteapplets.pa.clients.google.com, DOMAIN,alkalimakersuiteapplets.pa.clients6.google.com, DOMAIN,geller-pa.googleapis.com, DOMAIN,labstailwind.pa.googleapis.com, DOMAIN,proactivebackend-pa.googleapis.com …
  - 删除：DOMAIN,ai.google.dev, DOMAIN-SUFFIX,aicode.googleapis.com, DOMAIN-SUFFIX,aida.googleapis.com, DOMAIN-SUFFIX,aisandbox-pa.googleapis.com, DOMAIN-SUFFIX,geller-pa.googleapis.com, DOMAIN-SUFFIX,labstailwind.pa.googleapis.com, DOMAIN-SUFFIX,proactivebackend-pa.googleapis.com, DOMAIN-SUFFIX,robinfrontend-pa.googleapis.com
- **cn-ip**：6238 → 6236（-2）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3432 → 3431（-1）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18380 → 18385（+5）
  - 新增：DOMAIN-SUFFIX,binancefuture.com, DOMAIN-SUFFIX,delta-dubbing.online, DOMAIN-SUFFIX,reddituploads.com, DOMAIN-SUFFIX,vercel-analytics.com, DOMAIN-SUFFIX,vercel.link
- **reject-malware**：21399 → 21429（+30）
  - 新增：DOMAIN-SUFFIX,1.52.153.72, DOMAIN-SUFFIX,100.10.0.233, DOMAIN-SUFFIX,101.200.220.118, DOMAIN-SUFFIX,101.53.233.13, DOMAIN-SUFFIX,103.19.50.37, DOMAIN-SUFFIX,103.226.124.232, DOMAIN-SUFFIX,103.26.83.41, DOMAIN-SUFFIX,104.233.0.22 …
  - 删除：DOMAIN-SUFFIX,10.185.202.64.host.secureserver.net, DOMAIN-SUFFIX,102.23.89.5, DOMAIN-SUFFIX,103.123.98.220, DOMAIN-SUFFIX,103.152.101.248, DOMAIN-SUFFIX,103.156.176.162, DOMAIN-SUFFIX,103.161.232.74, DOMAIN-SUFFIX,104.168.70.171, DOMAIN-SUFFIX,105.184.105.234 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40236 | 81764 | 103193 |
| overseas | 18125 | 59653 | 81082 |
| overseas-return | 16986 | 58514 | 79943 |
| cn-mainland-lite | 13518 | 55046 | 76475 |

## 2026-12-23

- **cn-ip**：6240 → 6238（-2）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **reject-ads**：40846 → 40847（+1）
  - 新增：DOMAIN-SUFFIX,capablescarf.me
- **reject-malware**：21290 → 21399（+109）
  - 新增：DOMAIN-SUFFIX,1.58.121.252, DOMAIN-SUFFIX,1.62.227.18, DOMAIN-SUFFIX,102.135.110.145, DOMAIN-SUFFIX,102.135.110.31, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.240.211.121, DOMAIN-SUFFIX,103.66.148.217, DOMAIN-SUFFIX,103.71.99.178 …
  - 删除：DOMAIN-SUFFIX,101.109.176.166, DOMAIN-SUFFIX,101.109.207.137, DOMAIN-SUFFIX,101.109.238.4, DOMAIN-SUFFIX,101.200.220.118, DOMAIN-SUFFIX,101.205.70.39, DOMAIN-SUFFIX,102.182.212.12, DOMAIN-SUFFIX,103.226.124.232, DOMAIN-SUFFIX,105.184.83.252 …
- **reject-tracker**：678 → 681（+3）
  - 新增：DOMAIN-SUFFIX,humanz.com, DOMAIN-SUFFIX,timwe.com, DOMAIN-SUFFIX,timwetech.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40231 | 81759 | 103158 |
| overseas | 18125 | 59653 | 81052 |
| overseas-return | 16986 | 58514 | 79913 |
| cn-mainland-lite | 13517 | 55045 | 76444 |

## 2026-12-22

- **cn-ip**：6237 → 6240（+3）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3434 → 3432（-2）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：21231 → 21290（+59）
  - 新增：DOMAIN-SUFFIX,0.guoguo.one, DOMAIN-SUFFIX,1.70.76.114, DOMAIN-SUFFIX,100.10.5.55, DOMAIN-SUFFIX,102.220.162.222, DOMAIN-SUFFIX,103.159.221.33, DOMAIN-SUFFIX,105.186.227.249, DOMAIN-SUFFIX,106b.com, DOMAIN-SUFFIX,109.248.235.88 …
  - 删除：DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,104.168.147.8, DOMAIN-SUFFIX,105.184.7.4, DOMAIN-SUFFIX,105.186.127.175, DOMAIN-SUFFIX,105.186.248.189, DOMAIN-SUFFIX,105.186.80.120, DOMAIN-SUFFIX,105.224.253.231, DOMAIN-SUFFIX,110.86.160.97 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40233 | 81757 | 103047 |
| overseas | 18127 | 59651 | 80941 |
| overseas-return | 16988 | 58512 | 79802 |
| cn-mainland-lite | 13519 | 55043 | 76333 |
