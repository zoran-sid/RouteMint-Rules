# 变更日志

由每日构建自动生成。只记录规则层面的变化，格式变化不计。

## 2026-12-03

- **ai**：227 → 231（+4）
  - 新增：DOMAIN-SUFFIX,ai.meta.com, DOMAIN-SUFFIX,aidemos.meta.com, DOMAIN-SUFFIX,llama.com, DOMAIN-SUFFIX,vibes.ai
- **ai-others**：167 → 171（+4）
  - 新增：DOMAIN-SUFFIX,ai.meta.com, DOMAIN-SUFFIX,aidemos.meta.com, DOMAIN-SUFFIX,llama.com, DOMAIN-SUFFIX,vibes.ai
- **cn**：6230 → 6298（+68）
  - 新增：DOMAIN-SUFFIX,360dlcdn.com, DOMAIN-SUFFIX,360shuke.com, DOMAIN-SUFFIX,53inside.com, DOMAIN-SUFFIX,53zaixian.com, DOMAIN-SUFFIX,7road.com, DOMAIN-SUFFIX,95ykf.com, DOMAIN-SUFFIX,baoxuexiedu.com, DOMAIN-SUFFIX,bjsubway.com …
- **cn-ip**：6226 → 6255（+29）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3444 → 3432（-12）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：38900 → 38951（+51）
  - 新增：DOMAIN-SUFFIX,5d32q.com, DOMAIN-SUFFIX,a.videobaba.xyz, DOMAIN-SUFFIX,aabdmn.com, DOMAIN-SUFFIX,adnetwork.bet, DOMAIN-SUFFIX,adsbetnet.com, DOMAIN-SUFFIX,adtrk.org, DOMAIN-SUFFIX,ahousewaits.com, DOMAIN-SUFFIX,artbranch.net …
  - 删除：DOMAIN-SUFFIX,a.felor.xyz, DOMAIN-SUFFIX,echo.teasernet.com, DOMAIN-SUFFIX,filter.trackingnodesecure.com, DOMAIN-SUFFIX,u51.aabdmn.com, DOMAIN-SUFFIX,u52.aabdmn.com, DOMAIN-SUFFIX,xml-v4.trackingnodesecure.com, DOMAIN-SUFFIX,xml.trackingnodesecure.com
- **reject-malware**：19335 → 19336（+1）
  - 新增：DOMAIN-SUFFIX,100.76.56.185, DOMAIN-SUFFIX,101.29.17.196, DOMAIN-SUFFIX,102.135.110.66, DOMAIN-SUFFIX,103.116.52.140, DOMAIN-SUFFIX,103.123.98.220, DOMAIN-SUFFIX,103.173.173.98, DOMAIN-SUFFIX,103.247.164.242, DOMAIN-SUFFIX,105.186.70.214 …
  - 删除：DOMAIN-SUFFIX,103.18.13.107, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.28.35.195, DOMAIN-SUFFIX,103.80.57.126, DOMAIN-SUFFIX,105.184.239.231, DOMAIN-SUFFIX,105.184.68.41, DOMAIN-SUFFIX,105.186.112.68, DOMAIN-SUFFIX,105.186.146.124 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40211 | 79835 | 99171 |
| overseas | 18136 | 57760 | 77096 |
| overseas-return | 16991 | 56615 | 75951 |
| cn-mainland-lite | 13529 | 53153 | 72489 |

## 2026-12-01

- **apple**：1453 → 1425（-28）
  - 新增：DOMAIN-SUFFIX,apple-support.akadns.net, DOMAIN-SUFFIX,apple.com.akadns.net, DOMAIN-SUFFIX,apple.com.edgekey.net, DOMAIN-SUFFIX,cdn-apple.com.akadns.net, DOMAIN-SUFFIX,icloud.com.akadns.net, DOMAIN-SUFFIX,icloud.com.edgekey.net, DOMAIN-SUFFIX,ls-apple.com.akadns.net, DOMAIN-SUFFIX,origin-apple.com.akadns.net …
  - 删除：DOMAIN,adcdownload.apple.com.akadns.net, DOMAIN,apple.com.akadns.net, DOMAIN,cds.apple.com.akadns.net, DOMAIN,certs-lb.apple.com.akadns.net, DOMAIN,cl1-cdn.origin-apple.com.akadns.net, DOMAIN,cl2-cdn.origin-apple.com.akadns.net, DOMAIN,cl3-cdn.origin-apple.com.akadns.net, DOMAIN,cl4-cdn.origin-apple.com.akadns.net …
- **cn**：6229 → 6230（+1）
  - 新增：DOMAIN-SUFFIX,chatterflycdn.com, DOMAIN-SUFFIX,giteeusercontent.com, DOMAIN-SUFFIX,workbuddy.host
  - 删除：DOMAIN-SUFFIX,123juzi.com, DOMAIN-SUFFIX,123juzi.net
- **proxy**：18348 → 18349（+1）
  - 新增：DOMAIN-SUFFIX,alibabacloudsso.com
- **reject-ads**：38516 → 38900（+384）
  - 新增：DOMAIN-SUFFIX,067a2a55c5.2b3de9e8f4.com, DOMAIN-SUFFIX,0b8igaax.xyz, DOMAIN-SUFFIX,0e15eece90.8f6bd5c700.com, DOMAIN-SUFFIX,112f2e1517.71b2d37f74.com, DOMAIN-SUFFIX,13cb.xug8mp4pjugqbrqupnf.cyou, DOMAIN-SUFFIX,1bx.xvp5fixtefmmgn.cfd, DOMAIN-SUFFIX,1c.9tzeie61jyjnqtt.cyou, DOMAIN-SUFFIX,1clicklabs.io …
  - 删除：DOMAIN-SUFFIX,00c6c88efd.e5ad8b54ee.com, DOMAIN-SUFFIX,1d7e60f18a.33cd95e164.com, DOMAIN-SUFFIX,287c7eca4f.a9d4750f56.com, DOMAIN-SUFFIX,30b2635297.960021c71c.com, DOMAIN-SUFFIX,30d48a7af1.5852e7a452.com, DOMAIN-SUFFIX,38710f41e0.9334fb3562.com, DOMAIN-SUFFIX,3deb5cf44b.62a53367c9.com, DOMAIN-SUFFIX,4031a423ab.82d36b5fc4.com …
- **reject-malware**：19287 → 19335（+48）
  - 新增：DOMAIN-SUFFIX,1.171.15.217, DOMAIN-SUFFIX,1.189.118.133, DOMAIN-SUFFIX,103.153.68.126, DOMAIN-SUFFIX,103.172.186.176, DOMAIN-SUFFIX,103.94.142.201, DOMAIN-SUFFIX,112.239.122.84, DOMAIN-SUFFIX,112.239.99.159, DOMAIN-SUFFIX,112.242.56.24 …
  - 删除：DOMAIN-SUFFIX,102.220.160.142, DOMAIN-SUFFIX,102.220.160.223, DOMAIN-SUFFIX,103.240.211.121, DOMAIN-SUFFIX,103.247.164.242, DOMAIN-SUFFIX,103.83.87.122, DOMAIN-SUFFIX,105.184.91.101, DOMAIN-SUFFIX,105.224.39.134, DOMAIN-SUFFIX,105.225.115.56 …
- **reject-tracker**：672 → 673（+1）
  - 新增：DOMAIN-SUFFIX,roobrik.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40122 | 79695 | 99030 |
| overseas | 18047 | 57620 | 76955 |
| overseas-return | 16902 | 56475 | 75810 |
| cn-mainland-lite | 13428 | 53001 | 72336 |

## 2026-11-30

- **cn-ip6**：3451 → 3444（-7）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-ads**：38444 → 38516（+72）
  - 新增：DOMAIN-SUFFIX,abilityworkout.com, DOMAIN-SUFFIX,ackprovided.com, DOMAIN-SUFFIX,adnixa.com, DOMAIN-SUFFIX,ads.thnnn.com, DOMAIN-SUFFIX,ads.wanxz.com, DOMAIN-SUFFIX,adsappsvideostorage-h7bcb3c3cdg4c8gd.b02.azurefd.net, DOMAIN-SUFFIX,aizen-ad-manager.up.railway.app, DOMAIN-SUFFIX,alongwindedguy.com …
  - 删除：DOMAIN-SUFFIX,app.termly.io, DOMAIN-SUFFIX,jssdk.gajukogyxywahu.com, DOMAIN-SUFFIX,pbs.hbagency.it
- **reject-malware**：19272 → 19287（+15）
  - 新增：DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.75.190.47, DOMAIN-SUFFIX,105.159.199.111, DOMAIN-SUFFIX,109.166.211.222, DOMAIN-SUFFIX,111.178.125.227, DOMAIN-SUFFIX,112.155.248.107, DOMAIN-SUFFIX,112.232.89.240, DOMAIN-SUFFIX,112.233.2.104 …
  - 删除：DOMAIN-SUFFIX,1.61.202.234, DOMAIN-SUFFIX,101.108.252.112, DOMAIN-SUFFIX,107.175.88.100, DOMAIN-SUFFIX,109.107.155.75, DOMAIN-SUFFIX,109.236.46.215, DOMAIN-SUFFIX,109.69.79.44, DOMAIN-SUFFIX,112.239.123.248, DOMAIN-SUFFIX,112.242.12.244 …
- **reject-tracker**：669 → 672（+3）
  - 新增：DOMAIN-SUFFIX,getripple.ai, DOMAIN-SUFFIX,roirevolution.com, DOMAIN-SUFFIX,swopstore.com, DOMAIN-SUFFIX,tcapi.io
  - 删除：DOMAIN-SUFFIX,impct.site

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40148 | 79336 | 98623 |
| overseas | 18046 | 57234 | 76521 |
| overseas-return | 16901 | 56089 | 75376 |
| cn-mainland-lite | 13427 | 52615 | 71902 |

## 2026-11-29

- **cn-ip**：6235 → 6226（-9）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3449 → 3451（+2）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：19236 → 19272（+36）
  - 新增：DOMAIN-SUFFIX,100.1.77.189, DOMAIN-SUFFIX,100.76.193.171, DOMAIN-SUFFIX,103.145.31.238, DOMAIN-SUFFIX,103.186.77.73, DOMAIN-SUFFIX,103.186.77.75, DOMAIN-SUFFIX,103.194.93.120, DOMAIN-SUFFIX,103.203.45.3, DOMAIN-SUFFIX,103.213.112.90 …
  - 删除：DOMAIN-SUFFIX,1.196.90.55, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.45.66.107, DOMAIN-SUFFIX,105.184.178.250, DOMAIN-SUFFIX,105.224.109.136, DOMAIN-SUFFIX,109.105.31.25, DOMAIN-SUFFIX,109.87.223.241, DOMAIN-SUFFIX,112.198.193.62 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40155 | 79268 | 98540 |
| overseas | 18053 | 57166 | 76438 |
| overseas-return | 16908 | 56021 | 75293 |
| cn-mainland-lite | 13427 | 52540 | 71812 |

## 2026-11-28

- **cn-ip6**：3450 → 3449（-1）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18347 → 18348（+1）
  - 新增：DOMAIN-SUFFIX,fce.gg
- **reject-ads**：38366 → 38444（+78）
  - 新增：DOMAIN-SUFFIX,abenergy.org, DOMAIN-SUFFIX,admthop.com, DOMAIN-SUFFIX,ads.rapt-c-0.net, DOMAIN-SUFFIX,ads.rapt-c-1.net, DOMAIN-SUFFIX,ads.rapt-i-i-1.net, DOMAIN-SUFFIX,ads.rapt-i-rnf-1.net, DOMAIN-SUFFIX,ads.raptivecdn.net, DOMAIN-SUFFIX,ads.tko.media …
  - 删除：DOMAIN-SUFFIX,adserver.bigcrunch.com, DOMAIN-SUFFIX,awin.com, DOMAIN-SUFFIX,click-eu-v4.explclk.com, DOMAIN-SUFFIX,click-v4.explclk.com, DOMAIN-SUFFIX,click.explclk.com, DOMAIN-SUFFIX,lh.bigcrunch.com, DOMAIN-SUFFIX,ship.bigcrunch.com
- **reject-malware**：19140 → 19236（+96）
  - 新增：DOMAIN-SUFFIX,1.159.39.155, DOMAIN-SUFFIX,103.198.154.140, DOMAIN-SUFFIX,103.247.13.147, DOMAIN-SUFFIX,105.159.199.218, DOMAIN-SUFFIX,105.224.243.39, DOMAIN-SUFFIX,109.69.79.44, DOMAIN-SUFFIX,110.137.153.56, DOMAIN-SUFFIX,112.237.166.198 …
  - 删除：DOMAIN-SUFFIX,001-ascjkasckj-acshkask-xnzjsknka.oss-ap-southeast-1.aliyuncs.com, DOMAIN-SUFFIX,103.145.31.238, DOMAIN-SUFFIX,103.146.110.126, DOMAIN-SUFFIX,104.199.248.167, DOMAIN-SUFFIX,105.157.211.201, DOMAIN-SUFFIX,105.184.15.32, DOMAIN-SUFFIX,105.225.151.76, DOMAIN-SUFFIX,110.186.230.101 …
- **reject-tracker**：668 → 669（+1）
  - 新增：DOMAIN-SUFFIX,awin.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40162 | 79275 | 98511 |
| overseas | 18060 | 57173 | 76409 |
| overseas-return | 16915 | 56028 | 75264 |
| cn-mainland-lite | 13436 | 52549 | 71785 |

## 2026-11-27

- **cn-ip**：6242 → 6235（-7）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3493 → 3450（-43）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:256::/32,no-resolve, IP-CIDR6,2001:4438::/32,no-resolve, IP-CIDR6,2001:4510::/29,no-resolve, IP-CIDR6,2001:678:12b8::/48,no-resolve, IP-CIDR6,2001:678:12c4::/48,no-resolve …
- **microsoft**：554 → 555（+1）
  - 新增：DOMAIN,aurora-customization-usw2.lithium.com
- **reject-malware**：19088 → 19140（+52）
  - 新增：DOMAIN-SUFFIX,001-ascjkasckj-acshkask-xnzjsknka.oss-ap-southeast-1.aliyuncs.com, DOMAIN-SUFFIX,101.108.99.149, DOMAIN-SUFFIX,101.58.115.203, DOMAIN-SUFFIX,102.210.149.166, DOMAIN-SUFFIX,103.152.141.10, DOMAIN-SUFFIX,103.159.152.118, DOMAIN-SUFFIX,103.182.135.223, DOMAIN-SUFFIX,103.209.67.34 …
  - 删除：DOMAIN-SUFFIX,103.146.110.125, DOMAIN-SUFFIX,105.112.83.93, DOMAIN-SUFFIX,105.186.250.56, DOMAIN-SUFFIX,109.166.211.222, DOMAIN-SUFFIX,109.171.67.100, DOMAIN-SUFFIX,109.69.79.44, DOMAIN-SUFFIX,112.198.132.186, DOMAIN-SUFFIX,112.226.189.193 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40162 | 79196 | 98336 |
| overseas | 18061 | 57095 | 76235 |
| overseas-return | 16916 | 55950 | 75090 |
| cn-mainland-lite | 13436 | 52470 | 71610 |

## 2026-11-26

- **cn-ip**：6241 → 6242（+1）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3447 → 3493（+46）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:256::/32, IP-CIDR6,2001:4438::/32, IP-CIDR6,2001:4510::/29, IP-CIDR6,2001:678:12b8::/48, IP-CIDR6,2001:678:12c4::/48 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **proxy**：18336 → 18347（+11）
  - 新增：DOMAIN-SUFFIX,megafon.cloud, DOMAIN-SUFFIX,megapbx.ru, DOMAIN-SUFFIX,megatech-it.ru, DOMAIN-SUFFIX,mgts.ru, DOMAIN-SUFFIX,mobileid.ru, DOMAIN-SUFFIX,multifon.ru, DOMAIN-SUFFIX,o7.com, DOMAIN-SUFFIX,onlime.ru …
- **reject-malware**：19087 → 19088（+1）
  - 新增：DOMAIN-SUFFIX,0807.st, DOMAIN-SUFFIX,1.55.243.196, DOMAIN-SUFFIX,101.108.130.86, DOMAIN-SUFFIX,103.195.65.133, DOMAIN-SUFFIX,103.245.78.68, DOMAIN-SUFFIX,103.78.81.106, DOMAIN-SUFFIX,105.112.83.93, DOMAIN-SUFFIX,105.154.114.91 …
  - 删除：DOMAIN-SUFFIX,0x1x2x3.top, DOMAIN-SUFFIX,1.196.78.144, DOMAIN-SUFFIX,101.108.133.141, DOMAIN-SUFFIX,103.159.152.118, DOMAIN-SUFFIX,103.76.59.177, DOMAIN-SUFFIX,103.77.246.150, DOMAIN-SUFFIX,105.184.58.165, DOMAIN-SUFFIX,105.186.93.221 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40211 | 79245 | 98333 |
| overseas | 18111 | 57145 | 76233 |
| overseas-return | 16966 | 56000 | 75088 |
| cn-mainland-lite | 13443 | 52477 | 71565 |

## 2026-11-25

- **reject-malware**：19068 → 19087（+19）
  - 新增：DOMAIN-SUFFIX,103.145.31.238, DOMAIN-SUFFIX,103.60.198.210, DOMAIN-SUFFIX,103.90.207.13, DOMAIN-SUFFIX,104.168.115.68, DOMAIN-SUFFIX,105.225.131.249, DOMAIN-SUFFIX,105.226.10.226, DOMAIN-SUFFIX,107.175.88.30, DOMAIN-SUFFIX,112.244.33.3 …
  - 删除：DOMAIN-SUFFIX,1.55.243.196, DOMAIN-SUFFIX,103.152.141.10, DOMAIN-SUFFIX,103.209.67.34, DOMAIN-SUFFIX,103.245.78.68, DOMAIN-SUFFIX,105.112.83.93, DOMAIN-SUFFIX,110.39.41.202, DOMAIN-SUFFIX,114.231.138.67, DOMAIN-SUFFIX,115.48.145.152 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40153 | 79187 | 98274 |
| overseas | 18064 | 57098 | 76185 |
| overseas-return | 16919 | 55953 | 75040 |
| cn-mainland-lite | 13442 | 52476 | 71563 |

## 2026-11-24

- **ai**：226 → 227（+1）
  - 新增：DOMAIN-SUFFIX,gemma.ai
- **ai-others**：166 → 167（+1）
  - 新增：DOMAIN-SUFFIX,gemma.ai
- **cn**：6225 → 6229（+4）
  - 新增：DOMAIN-SUFFIX,chunithm.wahlap.com, DOMAIN-SUFFIX,maimai.wahlap.com, DOMAIN-SUFFIX,tgk-wcaime.wahlap.com, DOMAIN-SUFFIX,wahlap.net
- **cn-ip**：6224 → 6241（+17）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **proxy**：18331 → 18336（+5）
  - 新增：DOMAIN,courses.myecnu.org, DOMAIN-SUFFIX,cachix.org, DOMAIN-SUFFIX,fastly-insights.com, DOMAIN-SUFFIX,fastlydns.net, DOMAIN-SUFFIX,vivox.com
- **reject-ads**：37722 → 38366（+644）
  - 新增：DOMAIN-SUFFIX,006cdb072c.57b7c28578.com, DOMAIN-SUFFIX,0e55ba5a5e.e6b0db6ec2.com, DOMAIN-SUFFIX,0lluihle.xyz, DOMAIN-SUFFIX,11fea8a7d1.37dfc5e536.com, DOMAIN-SUFFIX,130e7eb7f1.57626432d9.com, DOMAIN-SUFFIX,1790abdbaf.efb25c42eb.com, DOMAIN-SUFFIX,18f1e4c682.2d3e4fb107.com, DOMAIN-SUFFIX,1a6a20f64d.6f48d808f9.com …
  - 删除：DOMAIN-SUFFIX,0a2bdfc424.0e176a58eb.com, DOMAIN-SUFFIX,0b000eb965.c9d76c57e7.com, DOMAIN-SUFFIX,1106ca2ad4.e230ae5c2b.com, DOMAIN-SUFFIX,1c46639b8d.aff15e203a.com, DOMAIN-SUFFIX,2a4e06fbcf.daa9425b1e.com, DOMAIN-SUFFIX,2b9ce82571.ba69a24a2a.com, DOMAIN-SUFFIX,2be197fc33.57352d918d.com, DOMAIN-SUFFIX,37ccf2671e.95ce9fb0ff.com …
- **reject-malware**：19038 → 19068（+30）
  - 新增：DOMAIN-SUFFIX,1.177.63.18, DOMAIN-SUFFIX,100.10.1.152, DOMAIN-SUFFIX,100.70.57.249, DOMAIN-SUFFIX,101.108.108.42, DOMAIN-SUFFIX,102.23.89.5, DOMAIN-SUFFIX,103.107.97.42, DOMAIN-SUFFIX,103.114.203.217, DOMAIN-SUFFIX,103.159.152.118 …
  - 删除：DOMAIN-SUFFIX,1.171.9.127, DOMAIN-SUFFIX,1.94.221.183, DOMAIN-SUFFIX,101.17.194.207, DOMAIN-SUFFIX,101.255.92.202, DOMAIN-SUFFIX,103.161.17.92, DOMAIN-SUFFIX,103.173.173.98, DOMAIN-SUFFIX,103.90.207.13, DOMAIN-SUFFIX,105.184.150.73 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40153 | 79187 | 98255 |
| overseas | 18064 | 57098 | 76166 |
| overseas-return | 16919 | 55953 | 75021 |
| cn-mainland-lite | 13442 | 52476 | 71544 |

## 2026-11-23

- **cn**：6224 → 6225（+1）
  - 新增：DOMAIN-SUFFIX,icc.link
- **cn-ip**：6219 → 6224（+5）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **cn-ip6**：3444 → 3447（+3）
  - 新增：IP-CIDR6,2001:250::/30, IP-CIDR6,2001:254::/33, IP-CIDR6,2001:255::/32, IP-CIDR6,2001:4510:1480::/41, IP-CIDR6,2001:4510:400::/40, IP-CIDR6,2001:4511:1480::/41, IP-CIDR6,2001:7fa:5::/48, IP-CIDR6,2001:c68::/32 …
  - 删除：IP-CIDR6,2001:250::/30,no-resolve, IP-CIDR6,2001:254::/33,no-resolve, IP-CIDR6,2001:255::/32,no-resolve, IP-CIDR6,2001:4510:1480::/41,no-resolve, IP-CIDR6,2001:4510:400::/40,no-resolve, IP-CIDR6,2001:4511:1480::/41,no-resolve, IP-CIDR6,2001:7fa:5::/48,no-resolve, IP-CIDR6,2001:c68::/32,no-resolve …
- **reject-malware**：18942 → 19038（+96）
  - 新增：DOMAIN-SUFFIX,101.21.11.177, DOMAIN-SUFFIX,101.255.92.202, DOMAIN-SUFFIX,102.217.36.10, DOMAIN-SUFFIX,103.113.106.117, DOMAIN-SUFFIX,103.125.163.10, DOMAIN-SUFFIX,103.164.200.170, DOMAIN-SUFFIX,103.180.241.200, DOMAIN-SUFFIX,103.244.172.36 …
  - 删除：DOMAIN-SUFFIX,1.92.136.152, DOMAIN-SUFFIX,102.23.89.5, DOMAIN-SUFFIX,103.145.31.238, DOMAIN-SUFFIX,103.159.152.118, DOMAIN-SUFFIX,103.159.221.33, DOMAIN-SUFFIX,103.167.175.108, DOMAIN-SUFFIX,103.240.211.121, DOMAIN-SUFFIX,104.199.248.167 …

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40126 | 78516 | 97554 |
| overseas | 18042 | 56432 | 75470 |
| overseas-return | 16897 | 55287 | 74325 |
| cn-mainland-lite | 13420 | 51810 | 70848 |

## 2026-11-21

- **cn-ip**：6223 → 6219（-4）
  - 新增：IP-CIDR,1.0.1.0/24, IP-CIDR,1.0.2.0/23, IP-CIDR,1.0.32.0/19, IP-CIDR,1.0.8.0/21, IP-CIDR,1.1.0.0/24, IP-CIDR,1.1.16.0/20, IP-CIDR,1.1.2.0/23, IP-CIDR,1.1.32.0/19 …
  - 删除：IP-CIDR,1.0.1.0/24,no-resolve, IP-CIDR,1.0.2.0/23,no-resolve, IP-CIDR,1.0.32.0/19,no-resolve, IP-CIDR,1.0.8.0/21,no-resolve, IP-CIDR,1.1.0.0/24,no-resolve, IP-CIDR,1.1.16.0/20,no-resolve, IP-CIDR,1.1.2.0/23,no-resolve, IP-CIDR,1.1.32.0/19,no-resolve …
- **proxy**：18325 → 18331（+6）
  - 新增：DOMAIN-SUFFIX,51papaya.com, DOMAIN-SUFFIX,fanza.jp, DOMAIN-SUFFIX,hkt, DOMAIN-SUFFIX,pccw, DOMAIN-SUFFIX,replit.com, DOMAIN-SUFFIX,tortoisegit.org
- **reject-malware**：18918 → 18942（+24）
  - 新增：DOMAIN-SUFFIX,101.29.21.174, DOMAIN-SUFFIX,105.154.96.249, DOMAIN-SUFFIX,105.224.249.164, DOMAIN-SUFFIX,110.188.42.181, DOMAIN-SUFFIX,110.39.41.202, DOMAIN-SUFFIX,112.248.80.87, DOMAIN-SUFFIX,112.248.97.125, DOMAIN-SUFFIX,115.203.74.234 …
  - 删除：DOMAIN-SUFFIX,101.109.237.184, DOMAIN-SUFFIX,101.29.22.214, DOMAIN-SUFFIX,103.151.43.183, DOMAIN-SUFFIX,103.90.207.13, DOMAIN-SUFFIX,106.15.6.205, DOMAIN-SUFFIX,112.237.148.180, DOMAIN-SUFFIX,112.248.106.88, DOMAIN-SUFFIX,113.229.190.135 …
- **streaming-others**：1587 → 1605（+18）
  - 新增：DOMAIN-SUFFIX,bravotv.com, DOMAIN-SUFFIX,cnbccouncils.com, DOMAIN-SUFFIX,focusfeatures.com, DOMAIN-SUFFIX,hayu.com, DOMAIN-SUFFIX,illumination.com, DOMAIN-SUFFIX,nbcumv.com, DOMAIN-SUFFIX,nbcunicareers.com, DOMAIN-SUFFIX,nbcuniversalprivacy.com …
  - 删除：DOMAIN-SUFFIX,msnbc.com

| 预设 | ads-off | ads-light | ads-strict |
|---|---|---|---|
| cn-mainland | 40117 | 78507 | 97449 |
| overseas | 18033 | 56423 | 75365 |
| overseas-return | 16888 | 55278 | 74220 |
| cn-mainland-lite | 13414 | 51804 | 70746 |
