# FlClash 覆写配置

纯净、无隐私数据的 FlClash（Concord / Mihomo）扩展覆写脚本：
- 策略组对齐 Loon 配置（含香港、台湾、日本、新加坡、美国 5 个地区组及 Auto/Fallback，兜底组为 `Final`）。
- 规则集 100% 使用 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 原生 `.mrs` 二进制规则，不依赖 Loon 每日构建，在 FlClash 中每 24 小时自动刷新。
- 内置国内/海外 DoH 分流与 `sniffer` 域名嗅探（已排除 `+.ts.net` 兼容 Tailscale MagicDNS）。
- **不含**任何自建节点凭据、机场订阅链接、Tailscale 或个人域名；FlClash v0.9.6+ 的 Tailscale 建议直接通过内置 GUI 配置（`mesh.tailscale`）。

## 覆写脚本导入地址

- **完整版**（含各地区 `Auto` / `Fallback` 自动测速与故障转移组）：

```text
https://raw.githubusercontent.com/ailee945/loon-conf/main/flclash/override.js
```

- **精简版**（无 `Auto` / `Fallback`，各地区分组下直接列出节点，其余规则与 DNS 完全一致）：

```text
https://raw.githubusercontent.com/ailee945/loon-conf/main/flclash/override-simple.js
```

## 在 FlClash 中使用

1. 在 FlClash 的 **脚本管理** 中选择从 URL 导入上述地址并保存。
2. 对你的机场订阅配置（以及手动添加的自建节点本地配置），进入 **扩展 → 扩展模式 → 脚本**，选择该脚本。
3. 核对 **配置 → DNS** 中没有残留的全局覆写条目覆盖脚本 DNS；保持 TUN 设置不变。
4. 以后仅当你修改策略组或 DNS 时才需要重新拉取该 URL；所有分流规则会在 FlClash 内每 24 小时自动更新。

## 本地修改与构建

修改 `flclash/config/override.yaml` 或 `flclash/config/dns.yaml` 后，运行：

```bash
ruby flclash/tools/build.rb --check
ruby flclash/tools/build.rb
node --check flclash/override.js
node --check flclash/override-simple.js
```

推送到 `main` 分支后，`.github/workflows/build-flclash.yml` 也会自动校验并重新生成 `flclash/override.js` 与 `flclash/override-simple.js`。
