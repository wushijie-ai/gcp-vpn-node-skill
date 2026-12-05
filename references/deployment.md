# 建机、SSH 与安装

## Google Cloud

先检查当前项目/试用结算状态、同名实例与配额。建机选用户区域、唯一名称、适用机型，检查 Ubuntu 架构，注意列表有 ARM/Minimal。每台机器使用独立标记，例如 vpn-tw-node。按需决定备份和监控，保持合理安全默认；个人节点通常不需要服务账号，不授予额外 Cloud API 权限。

绑定已确认适用的本机 SSH 公钥，仅作用于目标实例，不上传私钥或改项目级密钥。需要新密钥时另存，不能覆盖旧文件。

防火墙示例：vpn-tw-allow-443、default 网络、入站允许、来源0.0.0.0/0、TCP443、目标标记vpn-tw-node。创建前核对并遵守工具确认规则。已有默认 SSH 规则不扩宽，不额外开放所有端口。

创建页面超时或转圈先查看通知和实例列表，不重复点击创建。确认运行后获取实际IP、区域和配置，记录费用估算及未含IP/流量等局限。没有请求时不预留静态IP或升级结算。

## SSH

先判断 Windows/macOS。macOS 私钥形式（每条重新定义变量）：

```bash
User='<用户>'; Ip='<纯IPv4>'; Key='<私钥完整路径>'; chmod 600 "$Key"
User='<用户>'; Ip='<纯IPv4>'; Key='<私钥完整路径>'; ssh -i "$Key" -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=10 "$User@$Ip" 'cat /etc/os-release'
```

Windows 用 icacls 检查/收紧私钥ACL，授予当前用户读取并合理处理继承，保留必要系统权限。密码方式Windows可用PuTTY plink/pscp，macOS可用sshpass或交互SSH，缺失从官方来源安装。密码不能输出或持久写入脚本。plink -batch首次未知主机可能拒绝连接，核实指纹再建立信任；已知指纹改变时排查，不删除known_hosts盲连。

macOS TUN可能影响连接；发现实际物理接口后可用ssh -B绑定，不假定总是en0。

## 官方发布包

核对远端OS/架构与官方仓库 https://github.com/MHSanaei/3x-ui 的所选稳定版本、资产、校验信息及命令帮助。2026-11-20实际验证过v3.11.0，但以后不强制或宣称这是最新版。

以下是Ubuntu/Debian amd64的远程payload，每次用重新定义变量的SSH包装，逐条看输出：

```bash
sudo DEBIAN_FRONTEND=noninteractive apt-get update -y
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y curl sudo
curl -fLs https://github.com/MHSanaei/3x-ui/releases/download/<核对过的版本>/x-ui-linux-amd64.tar.gz -o /tmp/x-ui-node.tar.gz
tar -tzf /tmp/x-ui-node.tar.gz
```

确认归档无绝对路径/路径穿越、只含合理x-ui目录，且目标/usr/local/x-ui没有既有安装再解包。已有服务先检查配置和备份，不能清空重装。

```bash
sudo tar -xzf /tmp/x-ui-node.tar.gz -C /usr/local
sudo install -d -m 700 /etc/x-ui
cat /usr/local/x-ui/x-ui.service.debian
sudo install -m 644 /usr/local/x-ui/x-ui.service.debian /etc/systemd/system/x-ui.service
sudo chmod +x /usr/local/x-ui/x-ui /usr/local/x-ui/bin/xray-linux-amd64
sudo systemctl daemon-reload
sudo systemctl enable --now x-ui
```

一键安装脚本可能含递归删除，不直接执行。bash进程替换在SSH+sudo环境也可能报/dev/fd/63；下载到文件只解决该问题，不代表其内容可直接执行。

设置用二进制 `/usr/local/x-ui/x-ui`，不是可能只显示菜单的包装脚本。凭据未提供必须先停下索要。用安全参数传递或正确shell quoting处理空格、引号、美元符和反引号，禁止原文插值执行：

```text
sudo /usr/local/x-ui/x-ui setting -username <安全传递的账号> -password <安全传递的密码> -port 2053
sudo /usr/local/x-ui/x-ui setting -listenIP 127.0.0.1
sudo systemctl restart x-ui
sudo ss -ltnp
```

初始化期间云防火墙不能放行默认管理/订阅端口。检查最终2053只监听回环；默认2096若监听公网，检查当前版本设置停用或绑定回环，并验证云防火墙阻止外部访问；不为此扩大访问范围。

## 面板与API

本机选择空闲端口，检查未连接到另一台机器的隧道：

```bash
User='<用户>'; Ip='<IPv4>'; Key='<私钥路径>'; ssh -i "$Key" -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ExitOnForwardFailure=yes -L 127.0.0.1:18554:127.0.0.1:2053 -N "$User@$Ip"
```

访问http://127.0.0.1:18554/<实际路径>。路径从实际设置核对，手动安装不保证随机路径。SSH隧道内的HTTP不是公网HTTPS。用户访问时需保持终端连接，手机不能直接使用Mac回环地址。

v3.11.0已验证API：同一cookie会话GET /csrf-token（obj字符串），POST /login表单username/password并带X-CSRF-Token，GET /panel/api/inbounds/list，POST /panel/api/inbounds/add JSON。自定义面板路径作为所有API的前缀；版本变化先核对官方实现，不循环猜路径。

新增前生成uuid4、随机8字节short ID、独立subId，并在远端运行xray-linux-amd64 x25519捕获密钥，不打印私钥。公钥标签可能为Password (PublicKey)，按当前版本解析。

VLESS Reality/TCP/Vision字段：enable、remark、listen、port443、protocol=vless、实际shareAddr；settings.clients.id/flow/email/enable/subId和decryption=none；streamSettings.network=tcp、security=reality、realitySettings的target/serverNames/privateKey/shortIds及面板嵌套publicKey/fingerprint/serverName/spiderX。检查目标SNI在服务器上的TLS兼容，www.microsoft.com:443是本次已用示例，不保证永久可用。不要从模板复制密钥、流量上限、过期时间或服务器出口规则。

API在该版本要求settings、streamSettings、sniffing为JSON字符串字段；本地对象需先序列化。先保存0600待应用文件再POST，超时查列表防止重复新增，核对客户端公钥/UUID/short ID与服务端匹配。
