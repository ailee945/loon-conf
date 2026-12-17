#!/usr/bin/env ruby
# 零依赖构建脚本（macOS / Ubuntu 自带 Ruby 即可运行）。
# 用法：
#   ruby flclash/tools/build.rb          # 校验并生成 flclash/override.js 与 flclash/override-simple.js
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

def validate_override(doc, label)
  groups = doc.fetch('proxy-groups')
  group_names = groups.map { |g| g.fetch('name') }
  abort "#{label}：策略组名称重复" unless group_names.uniq == group_names

  targets = group_names + %w[DIRECT REJECT]
  groups.each do |group|
    Array(group['proxies']).each do |target|
      abort "#{label}：#{group['name']} 引用了不存在的策略：#{target}" unless targets.include?(target)
    end
  end

  providers = doc.fetch('rule-providers')
  rules = doc.fetch('rules')
  rules.each do |rule|
    fields = rule.split(',').map(&:strip)
    fields.pop if fields.last == 'no-resolve'
    abort "#{label}：规则目标不存在：#{rule}" unless targets.include?(fields.last)
    if fields.first == 'RULE-SET' && !providers.key?(fields[1])
      abort "#{label}：规则集未定义：#{fields[1]}"
    end
  end

  [groups.size, providers.size, rules.size]
end

def build_simple_override(override)
  removed = override.fetch('proxy-groups')
                    .select { |g| %w[url-test fallback].include?(g['type']) }
                    .map { |g| g.fetch('name') }

  simple_groups = override.fetch('proxy-groups')
                          .reject { |g| removed.include?(g.fetch('name')) }
                          .map do |group|
                            copy = group.dup
                            if copy.key?('proxies')
                              filtered = Array(copy['proxies']).reject { |p| removed.include?(p) }
                              if filtered.empty?
                                copy.delete('proxies')
                              else
                                copy['proxies'] = filtered
                              end
                            end
                            copy
                          end

  override.merge('proxy-groups' => simple_groups)
end

abort 'DNS 过滤列表必须使用 blacklist 模式' unless dns['fake-ip-filter-mode'] == 'blacklist'
abort 'sniffer 必须包含 enable 字段' unless sniffer.key?('enable')

simple_override = build_simple_override(override)

variants = [
  { filename: 'override.js', doc: override, label: 'override.js' },
  { filename: 'override-simple.js', doc: simple_override, label: 'override-simple.js' }
]

template_path = File.join(root, 'tools', 'merge.template.js')
template = File.read(template_path)
%w[__OVERRIDE__ __DNS__].each do |token|
  abort "模板缺少占位符：#{token}" unless template.include?(token)
end

header = "// 自动生成：请修改 flclash/config/*.yaml 后运行 ruby flclash/tools/build.rb，勿直接编辑本文件。\n"

variants.each do |variant|
  g_count, p_count, r_count = validate_override(variant[:doc], variant[:label])

  if check_only
    puts "校验通过 [#{variant[:label]}]：#{g_count} 个策略组，#{p_count} 个规则集，#{r_count} 条规则。"
    next
  end

  script = template
           .sub('__OVERRIDE__') { JSON.pretty_generate(variant[:doc]) }
           .sub('__DNS__') { JSON.pretty_generate(dns_doc) }
  out_path = File.join(root, variant[:filename])
  File.write(out_path, header + script)
  puts "已生成 #{out_path}"
  puts "校验通过 [#{variant[:label]}]：#{g_count} 个策略组，#{p_count} 个规则集，#{r_count} 条规则。"
end
