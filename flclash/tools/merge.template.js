// 本文件只维护合并逻辑。YAML 数据由 tools/build.rb 填入占位符。
const main = (config) => {
    const override = __OVERRIDE__;
    const dnsConfig = __DNS__;

    // 保留当前所选订阅（或手动添加的本地自建节点配置）的节点。
    config["proxy-groups"] = override["proxy-groups"];
    config["rule-providers"] = override["rule-providers"];
    config.rules = override.rules;

    // 整体替换 DNS 与 Sniffer，避免继承订阅的旧 fallback。
    config.dns = { ...dnsConfig.dns };
    config.sniffer = { ...dnsConfig.sniffer };

    return config;
};
