# loon-conf

个人自用的代理配置仓库，统一维护 Loon 分流规则（`rules/`）、Loon 插件（`plugins/`）与 FlClash 覆写脚本（`flclash/`）。

## 目录结构

```text
loon-conf/
├── .github/workflows/          # GitHub Actions 自动构建（规则每日 06:08、插件每日 06:18、FlClash 按变更构建）
│   ├── update-rules.yml
│   ├── update-plugins.yml
│   └── build-flclash.yml
├── flclash/                    # FlClash（Mihomo）纯净覆写脚本与构建工具
│   ├── config/                 # 策略组、原生 .mrs 规则集、DNS 与 Sniffer 配置
│   ├── tools/                  # 零依赖 Ruby 构建脚本与合并模板
│   └── override.js             # 自动生成的 FlClash 覆写脚本（可直接通过 URL 导入）
├── plugins/                    # Loon 插件 (.lpx) 与自动同步流水线
│   ├── config/plugins.json     # 声明式插件同步清单
│   ├── tools/sync.py           # 零依赖 Python 同步与 Surge→Loon 转换脚本
│   ├── meta/sync-report.json   # 上游标签、提交 SHA 与产物校验记录
│   └── g1-acq-plus.lpx
├── rules/                      # 分流规则项目与自动生成产物
│   ├── config/rules.json       # 声明式规则清单
│   ├── overrides/              # 可选的本地补充规则
│   ├── tools/generate.py       # 零依赖 Python 构建与校验脚本
│   ├── meta/build-report.json  # 上游校验值与条数统计
│   └── rules/                  # 自动生成的 Loon 规则文件 (*.list)
├── .gitignore
└── README.md
```

## 分流规则 (`rules/rules/`)

所有规则均基于 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 自动生成与去重，详细信息见 [rules/README.md](rules/README.md)。

| 规则 | 订阅地址 |
| --- | --- |
| `AppleCN` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/AppleCN.list` |
| `AppleProxy` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/AppleProxy.list` |
| `Gemini` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Gemini.list` |
| `Claude` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Claude.list` |
| `Grok` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Grok.list` |
| `OpenAI` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/OpenAI.list` |
| `Meta` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Meta.list` |
| `X` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/X.list` |
| `YouTube` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/YouTube.list` |
| `AI` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/AI.list` |
| `Google` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Google.list` |
| `Telegram` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Telegram.list` |
| `Crypto` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Crypto.list` |
| `PayPal` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/PayPal.list` |
| `Speedtest` | `https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Speedtest.list` |

> 在 Loon 中使用时，建议将 `AppleCN`（直连）排在 `AppleProxy`（代理）之前。

### 本地更新规则

```bash
python3 rules/tools/generate.py --check
python3 rules/tools/generate.py
```

## 插件 (`plugins/`)

| 插件 | 说明 | 订阅地址 |
| --- | --- | --- |
| `g1-acq-plus.lpx` | G1 ACQ v7.16.0（Google One SKU 管理，自动同步自 `crhywun/g1-acq`） | `https://raw.githubusercontent.com/ailee945/loon-conf/main/plugins/g1-acq-plus.lpx` |

### 本地同步插件

```bash
python3 plugins/tools/sync.py --check
python3 plugins/tools/sync.py
```

## FlClash 覆写 (`flclash/`)

对齐 Loon 策略组结构并全面使用 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 原生 `.mrs` 规则集（`Crypto` 同步本仓库 `rules/rules/Crypto.list`），不含任何节点或隐私信息，详细信息见 [flclash/README.md](flclash/README.md)。

| 产物 | 说明 | 导入地址 |
| --- | --- | --- |
| `override.js` | FlClash 扩展覆写脚本（策略组、`.mrs` 规则集、分流 DNS 与 Sniffer） | `https://raw.githubusercontent.com/ailee945/loon-conf/main/flclash/override.js` |

### 本地构建 FlClash 覆写

```bash
ruby flclash/tools/build.rb --check
ruby flclash/tools/build.rb
node --check flclash/override.js
```
