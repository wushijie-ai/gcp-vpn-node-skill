# VLESS Reality、Hysteria 2 与 BBR

仅部署用户请求的协议；先确认机器架构、已有服务和端口，保留并备份已有配置。官方参考：[Xray 安装项目](https://github.com/XTLS/Xray-install)、[Hysteria 服务端](https://hysteria.network/docs/getting-started/Server/)、[Hysteria 客户端 TLS](https://hysteria.network/docs/getting-started/Client/)、[Mihomo Hysteria2](https://wiki.metacubex.one/config/proxies/hysteria2/)。软件与字段随版本改变，操作前核验当前官方文档。下载可验证官方发行包并验证发布者提供的校验值；先检查安装脚本内容，禁止执行包含递归删除的脚本。

## VLESS Reality

用户要求面板时，使用 GCP 文档中的 3x-UI 流程；否则可以使用 Xray 独立部署。按实际版本生成独立 UUID、X25519 密钥对、short ID，配置 VLESS、Reality、Vision，选择可用的 TLS 目标和 SNI。不得记录或公开私钥、UUID 和订阅 URL。管理面板仅监听回环并经 SSH 隧道访问。实际检查 Xray 配置、systemd 状态和 TCP 443 监听。Reality 客户端字段参考现有渲染器；必要时针对客户端版本测试 `support-x25519mlkem768`，不要将其一概作为所有客户端支持的设置。

## Hysteria 2

安装当前官方发布的 Hysteria 2，确认服务账号能读取证书及私钥。生成独立高强度随机认证密码并使用最小权限保存。按官方服务端配置 UDP 443、TLS 和密码认证；与 TCP 443 的 Xray 可以共存，但 Hysteria 的可选 TCP HTTPS 伪装监听不可占用 Xray 的 TCP 443。别配置不必要的公开状态接口。

优先用受信任 CA 证书及有效域名并验证续期；自签证书应让客户端信任证书，或使用客户端明确支持的 SHA-256 证书指纹固定并检查指纹校验确实生效。不能仅设置跳过证书校验而无有效固定。证书更新后同步客户端指纹。客户端字段和指纹格式以目标 Mihomo 版本为准；伪装和带宽参数按需求选择，不能用猜测的带宽数字。

可用 `openssl x509 -in <证书> -noout -fingerprint -sha256` 在本地或服务器提取证书指纹。凭据和服务器配置使用 0600、受限目录；不要把节点信息放在命令输出、公共转换站、分享文件或技能中。

## BBR

仅在用户需要时检查 `sysctl net.ipv4.tcp_available_congestion_control` 和当前 `net.ipv4.tcp_congestion_control`、`net.core.default_qdisc`。先记录原值；确认内核支持后，可通过单独 sysctl.d 文件持久化 `net.ipv4.tcp_congestion_control=bbr` 和合适的 fq 队列，应用并核对实际值和开机加载。出现故障按原值回滚，避免覆盖其他管理员规则。BBR 是 TCP 拥塞控制；Hysteria 2 的 QUIC 使用 UDP 和自己的拥塞控制，不能宣称开启系统 TCP BBR 就直接加速 Hysteria 2。用同一网络和同一目标多轮前后测试，报告波动和局限。

## 交付多节点配置

合并现有节点前检查源文件内容，保留所需的证书指纹、Reality 字段、规则、用户指定顺序和原来的局域网/公司 VPN 排除设置，检查节点与策略组名字一一对应；不把直连辅助项误当真实节点。命名遵循用户要求，例如地区英文加协议。源文件与输出设置 0600，不覆盖原始文件，不把客户端固定网卡名假定通用于所有设备。

使用当前目标 Mihomo 内核做语法验证，分别走每个新节点发起实际网络请求、确认出口 IP；Hysteria 特别要验证 UDP 路径和真实证书校验。需要移动端订阅链接时，只在授权后部署 HTTPS 服务，检查 YAML 内容与真实可用性。本地 YAML、单节点链接与远程订阅的能力不同，交付时明确说明。导入客户端后还要检查是否已选中配置和策略组；不能把文件写入或导入成功误认为已激活。
