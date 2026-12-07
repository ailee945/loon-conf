#!/usr/bin/env ruby
# 零依赖构建脚本（macOS / Ubuntu 自带 Ruby 即可运行）。
# 用法：
#   ruby flclash/tools/build.rb          # 校验并生成 flclash/override.js
#   ruby flclash/tools/build.rb --check  # 仅校验配置，不写入文件
require 'yaml'
require 'json'

check_only = ARGV.include?('--check')
root = File.expand_path('..', __dir__)

documents = {}
%w[override dns].each do |name|
  path = File.join(root, 'config', "#{name}.yaml")
  documents[name] = YAML.safe_load(File.read(path), permitted_classes: [], aliases: false)
  abort "#{path} 顶层必须是映射" unless documents[name].is_a?(Hash)
end

override = documents.fetch('override')
dns_doc = documents.fetch('dns')
dns = dns_doc.fetch('dns')
sniffer = dns_doc.fetch('sniffer')

groups = override.fetch('proxy-groups')
group_names = groups.map { |g| g.fetch('name') }
abort '策略组名称重复' unless group_names.uniq == group_names

targets = group_names + %w[DIRECT REJECT]
groups.each do |group|
  Array(group['proxies']).each do |target|
    abort "#{group['name']} 引用了不存在的策略：#{target}" unless targets.include?(target)
  end
end

providers = override.fetch('rule-providers')
rules = override.fetch('rules')
rules.each do |rule|
  fields = rule.split(',').map(&:strip)
  fields.pop if fields.last == 'no-resolve'
  abort "规则目标不存在：#{rule}" unless targets.include?(fields.last)
  if fields.first == 'RULE-SET' && !providers.key?(fields[1])
    abort "规则集未定义：#{fields[1]}"
  end
end

abort 'DNS 过滤列表必须使用 blacklist 模式' unless dns['fake-ip-filter-mode'] == 'blacklist'
abort 'sniffer 必须包含 enable 字段' unless sniffer.key?('enable')

template_path = File.join(root, 'tools', 'merge.template.js')
script = File.read(template_path)
{ '__OVERRIDE__' => 'override', '__DNS__' => 'dns' }.each do |token, name|
  abort "模板缺少占位符：#{token}" unless script.include?(token)
  script = script.sub(token) { JSON.pretty_generate(documents.fetch(name)) }
end

script = "// 自动生成：请修改 flclash/config/*.yaml 后运行 ruby flclash/tools/build.rb，勿直接编辑本文件。
" + script

if check_only
  puts "校验通过：#{groups.size} 个策略组，#{providers.size} 个规则集，#{rules.size} 条规则。"
  exit 0
end

out_path = File.join(root, 'override.js')
File.write(out_path, script)
puts "已生成 #{out_path}"
puts "校验通过：#{groups.size} 个策略组，#{providers.size} 个规则集，#{rules.size} 条规则。"
