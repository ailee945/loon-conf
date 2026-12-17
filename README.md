# loon-conf

个人自用的代理配置仓库，统一维护 Loon 分流规则（`rules/`）与 FlClash 覆写脚本（`flclash/`）。

## 目录结构

```text
loon-conf/
├── .github/workflows/          # GitHub Actions 自动构建（规则每日 06:08、FlClash 按变更构建）
│   ├── update-rules.yml
│   └── build-flclash.yml
├── flclash/                    # FlClash（Mihomo）纯净覆写脚本与构建工具
│   ├── config/                 # 策略组、原生 .mrs 规则集、DNS 与 Sniffer 配置
│   ├── tools/                  # 零依赖 Ruby 构建脚本与合并模板
│   └── override.js             # 自动生成的 FlClash 覆写脚本（可直接通过 URL 导入）
├── plugins/                    # Loon 插件 (.lpx)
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

## FlClash 覆写 (`flclash/`)

对齐 Loon 策略组结构并 100% 使用 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 原生 `.mrs` 规则集，不含任何节点或隐私信息，详细信息见 [flclash/README.md](flclash/README.md)。

| 产物 | 说明 | 导入地址 |
| --- | --- | --- |
| `override.js` | FlClash 完整版覆写脚本（含地区 `Auto` / `Fallback`、`.mrs` 规则集、分流 DNS 与 Sniffer） | `https://raw.githubusercontent.com/ailee945/loon-conf/main/flclash/override.js` |
| `override-simple.js` | FlClash 精简版覆写脚本（无 `Auto` / `Fallback`，地区组下直接选节点，其余与完整版一致） | `https://raw.githubusercontent.com/ailee945/loon-conf/main/flclash/override-simple.js` |

### 本地构建 FlClash 覆写

```bash
ruby flclash/tools/build.rb --check
ruby flclash/tools/build.rb
node --check flclash/override.js
```
