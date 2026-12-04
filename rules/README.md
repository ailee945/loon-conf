# My Loon Rules

个人自用的 Loon 分流规则仓库。基于声明式配置 `config/rules.json`，通过零依赖 Python 脚本从 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 自动拉取、差集计算、去重校验并生成 `rules/*.list`。

## 规则列表 (`rules/`)

| 规则文件 | 说明 | 上游构成 |
| --- | --- | --- |
| `rules/Gemini.list` | Google Gemini | `geosite/google-gemini` |
| `rules/Claude.list` | Anthropic Claude | `geosite/anthropic` |
| `rules/Grok.list` | xAI Grok | `geosite/xai` |
| `rules/OpenAI.list` | OpenAI / ChatGPT | `geosite/openai` |
| `rules/Meta.list` | Meta 全系（Meta AI、Muse AI、Instagram、Facebook、Threads、WhatsApp、Oculus 等） | `geosite/meta` + `geoip/facebook` |
| `rules/X.list` | X / Twitter 域名与 IP 段 | `geosite/x` + `geosite/twitter` + `geoip/twitter` |
| `rules/YouTube.list` | YouTube 服务 | `geosite/youtube` |
| `rules/AI.list` | 通用海外 AI 服务 | `geosite/category-ai-!cn` |
| `rules/Google.list` | Google 服务 | `geosite/google` |
| `rules/AppleCN.list` | Apple 国内直连 / CDN 服务 | `geosite/apple-cn` + `geosite/apple@cn` |
| `rules/AppleProxy.list` | Apple 代理服务（含 Apple Intelligence，排除国内项） | `geosite/apple` + `geosite/apple-intelligence` − `AppleCN` |
| `rules/Telegram.list` | Telegram 域名与 IP 段 | `geosite/telegram` + `geoip/telegram` |
| `rules/Crypto.list` | 加密货币交易所（覆盖 OKX、Binance、Bybit、Bitget、Coinbase、Kraken 等） | `geosite/category-cryptocurrency` + `overrides/Crypto.list` |
| `rules/PayPal.list` | PayPal | `geosite/paypal` |
| `rules/Speedtest.list` | Ookla Speedtest | `geosite/ookla-speedtest` |

## 在 Loon 中使用

将需要的规则添加到 Loon 的 `[Remote Rule]`（将 `<USER>/<REPO>` 替换为你的 GitHub 仓库路径，策略名按需修改）：

```ini
[Remote Rule]
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/AppleCN.list, policy=DIRECT, tag=AppleCN, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/AppleProxy.list, policy=PROXY, tag=AppleProxy, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Gemini.list, policy=PROXY, tag=Gemini, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Claude.list, policy=PROXY, tag=Claude, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Grok.list, policy=PROXY, tag=Grok, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/OpenAI.list, policy=PROXY, tag=OpenAI, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Meta.list, policy=PROXY, tag=Meta, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/X.list, policy=PROXY, tag=X, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/YouTube.list, policy=PROXY, tag=YouTube, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/AI.list, policy=PROXY, tag=AI, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Google.list, policy=PROXY, tag=Google, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Telegram.list, policy=PROXY, tag=Telegram, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Crypto.list, policy=PROXY, tag=Crypto, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/PayPal.list, policy=PROXY, tag=PayPal, enabled=true
https://raw.githubusercontent.com/<USER>/<REPO>/main/rules/Speedtest.list, policy=PROXY, tag=Speedtest, enabled=true
```

> 建议将 `AppleCN.list` 排在 `AppleProxy.list` 之前，确保国内 Apple CDN 优先直连。

## 目录结构

```text
rules/
├── config/rules.json          # 声明式规则清单（新增/调整分类改这里）
├── overrides/                 # 可选的本地补充规则（按 <分类名>.list 命名）
├── tools/generate.py          # 零依赖 Python 构建与校验脚本
├── meta/build-report.json     # 上游 URL、SHA-256 与条数统计
└── rules/                     # 自动生成的 Loon 规则产物
```

## 本地使用

```bash
# 运行内置单元测试与配置校验
python3 tools/generate.py --check

# 生成全部规则
python3 tools/generate.py

# 仅调试某个分类（不写入文件）
python3 tools/generate.py --only AppleProxy,Crypto --dry-run
```

## 维护方式

- **新增或修改规则分类**：直接编辑 `config/rules.json`，支持 `geosite`、`geoip`、`exclude_geosite` 与 `required_domains` 字段。
- **手动补充域名**：在 `overrides/<分类名>.list` 中添加标准 Loon 规则即可；若不需要某个补充文件，直接删除即可恢复纯上游构建。
- **自动更新**：仓库根目录的 `.github/workflows/update-rules.yml` 每天北京时间 `06:08`（`22:08 UTC`）及 `main` 分支有新 `push` 时自动同步上游规则并提交变更，也支持手动触发。
