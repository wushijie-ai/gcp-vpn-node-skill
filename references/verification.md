# 配置、订阅与测试

## 本地配置助手

```bash
python3 scripts/render_clash.py --node /绝对路径/node.json --output /绝对路径/GCP-Taiwan.yaml --uri-output /绝对路径/node-uri.txt
```

输入JSON字段：name、server（IPv4）、uuid、public_key（X25519 Base64URL）、short_id、servername；可选port默认443、fingerprint默认chrome。用JSON库生成并以0600保存，不把真实值输出到日志。脚本不覆盖已有文件。

输出采用JSON语法，是合法YAML1.2，Mihomo支持。基础配置含一个节点、PROXY组和MATCH规则，未包含国内直连等用户分流。只对指定配置添加已确认规则，不默认全局覆写。

2026-11-21 排查中，当前 Mihomo 使用 chrome 指纹连接本次 Xray Reality 节点时，需要在 reality-opts 中启用 `support-x25519mlkem768: true`；未启用时会出现 REALITY authentication failed。当前脚本默认启用该选项，仍需按实际版本和目标客户端测试，不应假设所有客户端都支持。

可选URI含节点访问凭据，可在本机用可信库或macOS CoreImage生成二维码，用独立解码器核对还原值。单节点二维码无完整分流和自动更新；Clash Mi实际是否接受需以导入结果确认，不能把二维码生成成功当导入成功。不上传公共二维码网站。

## HTTPS订阅按需配置

先分清用户要单节点扫码还是自动刷新订阅。只有明确需求和授权后才配置订阅服务、证书和80/2096规则。检查证书覆盖实际域名/IP、有效期及自动续期，不默认当前版本会自动签IP证书，不关闭证书校验。

核对当前3x-UI是否原生支持Clash/Mihomo YAML；不能只把Base64/VLESS改扩展名。缺少能力时准备用户同意的本机转换/静态发布方案，不把节点交给公共转换站。

实际下载URL，解析YAML/JSON，检查proxies非空，或proxy-providers可达且能获取有效节点，核对凭据、策略组/rules引用。Mihomo -t通过后还要通过目标节点真实请求。空壳文件、HTTP200或HTML登录页均不算成功。HTTPS订阅二维码编码完整远程URL，不能用127.0.0.1；日志不打印令牌URL。

## 实际连接

1. 服务器systemctl、Xray脱敏日志、ss核对443及管理回环监听。
2. 本地TCP443可达、交付配置用Mihomo -t。两者不足以证明节点能转发。
3. 启动独立临时Mihomo：随机回环mixed-port、allow-lan=false、不启用TUN/外部控制器、MATCH指定节点、绑定实际物理接口。不修改当前Clash配置/选择组，不共用可写状态目录造成锁冲突；可使用既有geodata的只读副本或链接。
4. 等到成功监听后，用curl --noproxy '' --proxy http://127.0.0.1:<端口>请求api.ipify.org，出口应等于服务器IP；Cloudflare trace检查ip/loc，再测Google204/YouTube等相关目标，日志核对使用指定节点。必要时检查本地NO_PROXY是否绕过代理。
5. ChatGPT首页200只说明首页可达，不代表登录、对话或账号地区资格。平台支持问题核对官方现行资料。
6. 完成终止临时进程和安装隧道，记录时间、当前网络、失败率和局限。用户要管理面板时交付其自己的隧道命令，不一直留下安装隧道。

核心路径应实际发现，例如macOS Clash Party应用内可能有sidecar/mihomo；Windows使用可用核心。不要假定固定路径。

## 延迟比较与TUN

TUN可能立即接受本地TCP，普通socket.connect测得0毫秒不是服务器延迟。不要因此排名，也不为了测量关闭用户TUN。

发现实际出网接口后绑定物理接口：macOS Python socket可用IP_BOUND_IF（macOS常量25，IPPROTO_IP，值socket.if_nametoindex(实际接口)）；SSH -B、curl --interface同样先检查平台支持。不假定接口总是en0。Windows采用其支持的绑定方式，无法绕开时明确结果经过现有代理。

同一网络用同一测试地址，交替采样（如每节点6次），记录超时而非只保留成功，报告成功/失败数、中位数、范围。TCP握手耗时近似网络往返加处理，不是ICMP ping；HTTPS首字节/总耗时含多轮握手和目标网站处理，不混为RTT或带宽。

用户切到热点/家宽后才重复同组测试；公司网结果不能代表广州联通晚高峰。出口错时只读检查全局覆写、dialer-proxy、SOCKS5链和服务端出口，未获授权不改ISP或服务器。
