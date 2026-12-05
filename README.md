# 云服务器节点部署 Skill

协助在 Google Cloud、AWS Lightsail 上部署和排查 VLESS Reality / Hysteria 2 节点，生成 Clash/Mihomo 配置并验证连接。

## 安装到 Codex

macOS / Linux（需要 Git；目标目录不能已存在）：

```bash
git clone https://github.com/wushijie-ai/gcp-vpn-node-skill.git ~/.codex/skills/gcp-vpn-node
```

Windows PowerShell：

```powershell
git clone https://github.com/wushijie-ai/gcp-vpn-node-skill.git "$env:USERPROFILE\.codex\skills\gcp-vpn-node"
```

重启 Codex 或开始新会话后输入：

```text
$gcp-vpn-node 帮我在 Google Cloud 或 AWS Lightsail 搭建节点。
```

## 说明

- 包含 GCP、Lightsail、VLESS Reality、Hysteria 2、按需 BBR、多节点配置和真实连接验证指引。
- 自带脚本用于生成单个 VLESS 基础配置；其他配置由助手根据文档处理。
- 需要自己的云账号及预算，云资源、网络流量和快照可能产生费用。
- AWS 和 Hysteria 2 新增指南尚未在另一台新服务器完整独立演练；实际行为以当前软件版本为准。
- 不包含现成节点、账号或订阅凭据。
