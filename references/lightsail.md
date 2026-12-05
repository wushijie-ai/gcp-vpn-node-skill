# AWS Lightsail 建机

用于创建或维护 Lightsail 实例；先查看实际账户、区域、现有实例和账单计划，再决定下一步。官方参考：[创建 Linux 实例](https://docs.aws.amazon.com/lightsail/latest/userguide/getting-started-with-amazon-lightsail.html)、[账单](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-frequently-asked-questions-faq-billing-and-account-management.html)、[静态 IP](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-static-ip-addresses-in-amazon-lightsail.html)。

1. 确认用户选择的区域和可用区、Ubuntu/Debian Linux 镜像、套餐、双栈或 IPv6-only、实例数量和名称。优先使用带 IPv4 的套餐，除非客户端可用 IPv6。显示当时控制台的套餐价和流量额度；流量超额、快照和其他资源可能另计，不保证赠金覆盖全部费用。
2. 免费计划的期限、赠金余额、账户状态和升级影响以用户账户和 AWS 当时政策为准。高级功能与付费升级不是同一操作，均不得在未获授权时触发。网页要求验证身份、信用卡、验证码或接受协议时，遵守当前工具的交互与确认规则，不索取私钥或验证码。
3. 创建前检查目标名称是否已存在；请求超时先查实例状态，避免重复产生费用。选合适 SSH 公钥，或使用 Lightsail 区域默认密钥，私钥保存到本机受限路径并设 0600；首次 SSH 核验主机密钥。控制台浏览器 SSH 与自行下载私钥是不同方式，选择可用方式，不泄露密钥。
4. 检查实例 Running、系统检查、IP、SSH 和主机系统。停止再启动可能变更动态公网 IPv4；静态 IP 是否需要取决于用户需求与当前价格，未附加的静态 IP 可能计费。停止实例不等于停止套餐计费；不再使用的资源处理须依据用户明确授权。
5. 在 Networking 防火墙针对该实例配置实际需要的 IPv4/IPv6 入站规则。VLESS 使用 TCP 443、Hysteria 2 使用 UDP 443 可共用数字端口；每种协议分别验证。不要把管理面板、数据库或服务端监控暴露公网。按当前工具的安全确认规则执行。
