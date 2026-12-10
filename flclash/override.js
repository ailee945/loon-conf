// 自动生成：请修改 flclash/config/*.yaml 后运行 ruby flclash/tools/build.rb，勿直接编辑本文件。
// 本文件只维护合并逻辑。YAML 数据由 tools/build.rb 填入占位符。
const main = (config) => {
    const override = {
  "proxy-groups": [
    {
      "name": "香港",
      "type": "select",
      "proxies": [
        "香港-Auto",
        "香港-Fallback"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Hong_Kong.png",
      "include-all": true,
      "filter": "(?i)🇭🇰|香港|\\b(HK|HKG|Hong)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "台湾",
      "type": "select",
      "proxies": [
        "台湾-Auto",
        "台湾-Fallback"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Taiwan.png",
      "include-all": true,
      "filter": "(?i)🇹🇼|台湾|\\b(TW|TWN|Tai|Taiwan)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "日本",
      "type": "select",
      "proxies": [
        "日本-Auto",
        "日本-Fallback"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Japan.png",
      "include-all": true,
      "filter": "(?i)🇯🇵|日本|川日|东京|大阪|泉日|埼玉|\\b(JP|JPN|Japan)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "韩国",
      "type": "select",
      "proxies": [
        "韩国-Auto",
        "韩国-Fallback"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Korea.png",
      "include-all": true,
      "filter": "(?i)🇰🇷|韩国|韓|首尔|\\b(KR|KOR|Korea)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "新加坡",
      "type": "select",
      "proxies": [
        "新加坡-Auto",
        "新加坡-Fallback"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Singapore.png",
      "include-all": true,
      "filter": "(?i)🇸🇬|新加坡|狮|\\b(SG|SGP|Singapore)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "美国",
      "type": "select",
      "proxies": [
        "美国-Auto",
        "美国-Fallback"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/United_States.png",
      "include-all": true,
      "filter": "(?i)🇺🇸|美国|波特兰|达拉斯|俄勒冈|凤凰城|费利蒙|硅谷|拉斯维加斯|洛杉矶|圣何塞|圣克拉拉|西雅图|芝加哥|\\b(US|USA|United States)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "默认代理",
      "type": "select",
      "proxies": [
        "Proxy",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Final.png"
    },
    {
      "name": "Proxy",
      "type": "select",
      "proxies": [
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡",
        "美国",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Proxy.png"
    },
    {
      "name": "AI",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡"
      ],
      "icon": "https://raw.githubusercontent.com/lobehub/lobe-icons/refs/heads/master/packages/static-png/light/anthropic.png"
    },
    {
      "name": "Grok",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡"
      ],
      "icon": "https://raw.githubusercontent.com/lobehub/lobe-icons/refs/heads/master/packages/static-png/light/grok.png"
    },
    {
      "name": "YouTube",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/YouTube.png"
    },
    {
      "name": "Crypto",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Cryptocurrency_1.png"
    },
    {
      "name": "Telegram",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Telegram.png"
    },
    {
      "name": "Apple",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Apple.png"
    },
    {
      "name": "Google",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Google.png"
    },
    {
      "name": "PayPal",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/PayPal.png"
    },
    {
      "name": "X",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/X.png"
    },
    {
      "name": "Meta",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Facebook.png"
    },
    {
      "name": "Speedtest",
      "type": "select",
      "proxies": [
        "Proxy",
        "美国",
        "香港",
        "台湾",
        "日本",
        "韩国",
        "新加坡",
        "DIRECT"
      ],
      "icon": "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/Speedtest.png"
    },
    {
      "name": "香港-Auto",
      "type": "url-test",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "tolerance": 40,
      "include-all": true,
      "filter": "(?i)🇭🇰|香港|\\b(HK|HKG|Hong)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "香港-Fallback",
      "type": "fallback",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "timeout": 3000,
      "include-all": true,
      "filter": "(?i)🇭🇰|香港|\\b(HK|HKG|Hong)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "台湾-Auto",
      "type": "url-test",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "tolerance": 40,
      "include-all": true,
      "filter": "(?i)🇹🇼|台湾|\\b(TW|TWN|Tai|Taiwan)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "台湾-Fallback",
      "type": "fallback",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "timeout": 3000,
      "include-all": true,
      "filter": "(?i)🇹🇼|台湾|\\b(TW|TWN|Tai|Taiwan)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "日本-Auto",
      "type": "url-test",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "tolerance": 40,
      "include-all": true,
      "filter": "(?i)🇯🇵|日本|川日|东京|大阪|泉日|埼玉|\\b(JP|JPN|Japan)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "日本-Fallback",
      "type": "fallback",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "timeout": 3000,
      "include-all": true,
      "filter": "(?i)🇯🇵|日本|川日|东京|大阪|泉日|埼玉|\\b(JP|JPN|Japan)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "韩国-Auto",
      "type": "url-test",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "tolerance": 40,
      "include-all": true,
      "filter": "(?i)🇰🇷|韩国|韓|首尔|\\b(KR|KOR|Korea)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "韩国-Fallback",
      "type": "fallback",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "timeout": 3000,
      "include-all": true,
      "filter": "(?i)🇰🇷|韩国|韓|首尔|\\b(KR|KOR|Korea)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "新加坡-Auto",
      "type": "url-test",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "tolerance": 40,
      "include-all": true,
      "filter": "(?i)🇸🇬|新加坡|狮|\\b(SG|SGP|Singapore)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "新加坡-Fallback",
      "type": "fallback",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "timeout": 3000,
      "include-all": true,
      "filter": "(?i)🇸🇬|新加坡|狮|\\b(SG|SGP|Singapore)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "美国-Auto",
      "type": "url-test",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "tolerance": 40,
      "include-all": true,
      "filter": "(?i)🇺🇸|美国|波特兰|达拉斯|俄勒冈|凤凰城|费利蒙|硅谷|拉斯维加斯|洛杉矶|圣何塞|圣克拉拉|西雅图|芝加哥|\\b(US|USA|United States)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    },
    {
      "name": "美国-Fallback",
      "type": "fallback",
      "url": "http://www.gstatic.com/generate_204",
      "interval": 300,
      "timeout": 3000,
      "include-all": true,
      "filter": "(?i)🇺🇸|美国|波特兰|达拉斯|俄勒冈|凤凰城|费利蒙|硅谷|拉斯维加斯|洛杉矶|圣何塞|圣克拉拉|西雅图|芝加哥|\\b(US|USA|United States)\\d*\\b",
      "exclude-filter": "(?i)回国|校园|游戏|🎮|\\bGAME\\b",
      "empty-fallback": "DIRECT"
    }
  ],
  "rule-providers": {
    "Grok": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/xai.mrs",
      "path": "./ruleset/meta/xai.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "AI": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-ai-!cn.mrs",
      "path": "./ruleset/meta/category-ai-!cn.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Meta": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/meta.mrs",
      "path": "./ruleset/meta/meta.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Meta_IP": {
      "type": "http",
      "behavior": "ipcidr",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/facebook.mrs",
      "path": "./ruleset/meta/facebook-ip.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "X": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/x.mrs",
      "path": "./ruleset/meta/x.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Twitter": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/twitter.mrs",
      "path": "./ruleset/meta/twitter.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "X_IP": {
      "type": "http",
      "behavior": "ipcidr",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/twitter.mrs",
      "path": "./ruleset/meta/twitter-ip.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "YouTube": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/youtube.mrs",
      "path": "./ruleset/meta/youtube.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Google": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/google.mrs",
      "path": "./ruleset/meta/google.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "AppleCN": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/apple-cn.mrs",
      "path": "./ruleset/meta/apple-cn.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "AppleAtCN": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/apple@cn.mrs",
      "path": "./ruleset/meta/apple@cn.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Apple": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/apple.mrs",
      "path": "./ruleset/meta/apple.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "AppleIntelligence": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/apple-intelligence.mrs",
      "path": "./ruleset/meta/apple-intelligence.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Telegram": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/telegram.mrs",
      "path": "./ruleset/meta/telegram.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Telegram_IP": {
      "type": "http",
      "behavior": "ipcidr",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/telegram.mrs",
      "path": "./ruleset/meta/telegram-ip.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Crypto": {
      "type": "http",
      "behavior": "classical",
      "format": "text",
      "url": "https://raw.githubusercontent.com/ailee945/loon-conf/main/rules/rules/Crypto.list",
      "path": "./ruleset/loon-conf/Crypto.list",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "PayPal": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/paypal.mrs",
      "path": "./ruleset/meta/paypal.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "Speedtest": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/ookla-speedtest.mrs",
      "path": "./ruleset/meta/ookla-speedtest.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "LAN": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/private.mrs",
      "path": "./ruleset/meta/private.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "LAN_IP": {
      "type": "http",
      "behavior": "ipcidr",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/private.mrs",
      "path": "./ruleset/meta/private-ip.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "CN": {
      "type": "http",
      "behavior": "domain",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/cn.mrs",
      "path": "./ruleset/meta/cn.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    },
    "CN_IP": {
      "type": "http",
      "behavior": "ipcidr",
      "format": "mrs",
      "url": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/cn.mrs",
      "path": "./ruleset/meta/cn-ip.mrs",
      "interval": 86400,
      "proxy": "Proxy"
    }
  },
  "rules": [
    "RULE-SET,Grok,Grok",
    "RULE-SET,AI,AI",
    "RULE-SET,Meta,Meta",
    "RULE-SET,Meta_IP,Meta,no-resolve",
    "RULE-SET,X,X",
    "RULE-SET,Twitter,X",
    "RULE-SET,X_IP,X,no-resolve",
    "RULE-SET,YouTube,YouTube",
    "RULE-SET,Google,Google",
    "RULE-SET,AppleCN,DIRECT",
    "RULE-SET,AppleAtCN,DIRECT",
    "RULE-SET,Apple,Apple",
    "RULE-SET,AppleIntelligence,Apple",
    "RULE-SET,Telegram,Telegram",
    "RULE-SET,Telegram_IP,Telegram,no-resolve",
    "RULE-SET,Crypto,Crypto",
    "RULE-SET,PayPal,PayPal",
    "RULE-SET,Speedtest,Speedtest",
    "RULE-SET,LAN,DIRECT",
    "RULE-SET,LAN_IP,DIRECT,no-resolve",
    "RULE-SET,CN,DIRECT",
    "RULE-SET,CN_IP,DIRECT",
    "MATCH,默认代理"
  ]
};
    const dnsConfig = {
  "dns": {
    "enable": true,
    "ipv6": true,
    "prefer-h3": false,
    "ipv6-timeout": 100,
    "enhanced-mode": "fake-ip",
    "fake-ip-range": "198.18.0.1/16",
    "fake-ip-filter-mode": "blacklist",
    "fake-ip-ttl": 1,
    "fake-ip-filter": [
      "+.lan",
      "+.local",
      "time.*.com",
      "ntp.*.com",
      "+.market.xiaomi.com",
      "localhost.ptlogin2.qq.com",
      "localhost.sec.qq.com",
      "geosite:private",
      "dns.msftnsci.com",
      "www.msftnsci.com",
      "www.msftconnecttest.com"
    ],
    "use-hosts": true,
    "use-system-hosts": true,
    "default-nameserver": [
      "223.5.5.5",
      "119.29.29.29"
    ],
    "nameserver": [
      "https://1.1.1.1/dns-query#Proxy",
      "https://8.8.8.8/dns-query#Proxy"
    ],
    "proxy-server-nameserver": [
      "https://223.5.5.5/dns-query#DIRECT",
      "https://1.12.12.12/dns-query#DIRECT"
    ],
    "direct-nameserver": [
      "https://dns.alidns.com/dns-query#DIRECT",
      "https://doh.pub/dns-query#DIRECT"
    ],
    "direct-nameserver-follow-policy": true,
    "nameserver-policy": {
      "geosite:private": [
        "system"
      ],
      "geosite:cn": [
        "https://dns.alidns.com/dns-query#DIRECT",
        "https://doh.pub/dns-query#DIRECT"
      ]
    },
    "respect-rules": true,
    "fallback": []
  },
  "sniffer": {
    "enable": true,
    "force-dns-mapping": true,
    "parse-pure-ip": true,
    "override-destination": false,
    "sniff": {
      "HTTP": {
        "ports": [
          80,
          "8080-8880"
        ],
        "override-destination": true
      },
      "TLS": {
        "ports": [
          443,
          8443
        ]
      },
      "QUIC": {
        "ports": [
          443,
          8443
        ]
      }
    },
    "skip-domain": [
      "Mijia Cloud",
      "+.push.apple.com"
    ]
  }
};

    // 保留当前所选订阅（或手动添加的本地自建节点配置）的节点。
    config["proxy-groups"] = override["proxy-groups"];
    config["rule-providers"] = override["rule-providers"];
    config.rules = override.rules;

    // 整体替换 DNS 与 Sniffer，避免继承订阅的旧 fallback。
    config.dns = { ...dnsConfig.dns };
    config.sniffer = { ...dnsConfig.sniffer };

    return config;
};
