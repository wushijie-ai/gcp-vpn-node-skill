---
name: gcp-vpn-node
description: Deploy and troubleshoot personal VLESS Reality and Hysteria 2 nodes on Google Cloud VMs or AWS Lightsail, create Clash/Mihomo configurations, verify real traffic, and compare network performance. Not for site-to-site cloud VPN.
---

# 云服务器节点部署

用中文按用户要求完成 Google Cloud 或 AWS Lightsail 建机、VLESS Reality 和/或 Hysteria 2 部署、Clash 配置及实际流量验证。继承当前会话授权；技能本身不构成变更授权。“整理技能”不触发建机。

## 范围与操作约束

- 先辨别新建、给已有机器加节点、故障排查或只测延迟。检查当前系统、项目、结算状态、同名实例和本地配置；不要编造 IP、用户名、密钥路径、凭据或面板路径。
- 优先使用足够完成任务的专用连接器/已认证 CLI，否则用 CUA 并遵守当时工具的确认要求。创建超时先查任务和列表，不重复创建收费资源。
- SSH 信息缺失时请用户选 A 私钥（用户名、IPv4、完整路径）或 B 密码（用户名、IPv4、密码）。不索要私钥内容；IP 带端口时提取验证 IPv4，非默认 SSH 端口另行确认。已有信息可复用但要核对现状。
- 每次 SSH/scp 命令重新定义 `User/Ip/Key` 或 `Pass`，不依赖跨命令变量。远程每条命令做一件事，读取结果再继续，报错先排查。
- 不批量/递归/通配符删除，不把列表或循环输出传给删除命令。不执行含这些操作的上游安装脚本。使用检查过的官方发布包手动安装；已有安装先备份和核对，不能覆盖重置。
- 不修改既有节点、全局 ISP 覆写、客户端 TUN 或服务端路由，除非请求覆盖这些变更。不自动升级结算账号、购买附加产品或接受额外协议。
- 凭据、订阅令牌、节点配置和二维码都是敏感数据；文件 0600、目录 0700，不打印秘密、不上传公共转换/二维码服务、不写入技能。账号密码若尚未明确提供，设置前必须停下索要；已有适用凭据不重复索要。

## 建机与服务

Google Cloud 建机与 3x-UI VLESS 操作读取 [references/deployment.md](references/deployment.md)；AWS Lightsail 建机读取 [references/lightsail.md](references/lightsail.md)。Hysteria 2、独立 Xray 及 BBR 读取 [references/protocols.md](references/protocols.md)。具体价格、可用性和版本以执行时官方资料/控制台为准，不把历史报价当作当前报价。

区域示例：台湾 `asia-east1`、香港 `asia-east2`、新加坡 `asia-southeast1`。按用户选择，不承诺离得近就更快。显示估价，说明备份和公网 IP 类型；IP、流量、快照可能另计，预算提醒不是费用上限，不默认“永久免费”。

GCP 实例使用独立网络标记。VLESS 通常使用 TCP 443，Hysteria 2 通常使用 UDP 443；根据所需协议只开放必要端口。若使用 3x-UI，管理面板监听 `127.0.0.1:2053`，经 SSH 隧道访问。绑定公钥和开放端口按当前工具规则处理；同一动作已经授权时不重复询问。80/2096 订阅端口和2053公网面板必须有明确需求及授权，不顺带开放。

每个 VLESS 节点生成独立 UUID、Reality 密钥和 short ID；每个 Hysteria 2 节点使用独立随机认证密码和可靠 TLS 校验。通过 SSH 隧道使用面板 API。先保存待应用配置，再提交；超时后先查已有入站，避免重复创建。API 成功不等于节点连通。用户请求 BBR 时检查支持、记录并可回滚原值、持久化并复核；不要声称其直接控制 UDP。

## 配置与交付

读取 [references/verification.md](references/verification.md)。`scripts/render_clash.py` 可从安全保存的节点 JSON 生成单个 VLESS 基础配置和可选 URI；Hysteria 2 与多节点配置按协议文档及客户端当前格式生成，不能误称此脚本已支持它们。脚本不连接服务器、不更改客户端。

明确区分：

- 本地 YAML：完整基础配置，可离线导入；需要分流时只为指定配置添加用户确认的规则。
- 单节点二维码：编码 VLESS URI，仅含节点，不含完整分流或自动更新。
- HTTPS YAML 订阅二维码：编码远程订阅地址，需要额外服务和证书配置；用户要求后才部署。先核对当前 3x-UI 是否原生输出 Clash/Mihomo YAML，不能把 Base64/VLESS 链接改名当 YAML。

二维码在本机生成并独立解码核对；不把本机回环地址当手机可用订阅。没有实际导入结果，不声称客户端导入成功。

## 完成条件

交付配置必须通过 Mihomo 语法检查，并由目标节点实际承载请求、出口 IP 正确。远程订阅需真实下载并验证内容、非空节点/可达 provider 和真实代理请求，不能只查 HTTP 200。ChatGPT 首页200只代表首页可达，不保证登录/对话或平台地区支持；地区支持问题核对官方现行资料。

最后给出区域、节点名、配置/二维码类型、实际测试结果、面板访问方法及费用局限。失败时说明阻塞步骤及是否已经存在收费资源。终止临时测试进程和安装隧道，不通过递归删除清理。

只测延迟时用验证参考中的物理接口方法，分开报告 TCP 连接耗时和 HTTPS 请求耗时，避免将 TUN 的本地0毫秒响应误判成节点延迟。
