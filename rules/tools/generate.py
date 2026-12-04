#!/usr/bin/env python3
"""Generate deduplicated Loon rule lists from declarative config/rules.json."""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import ipaddress
import json
import os
import re
import sys
import time
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT_DIR / "config" / "rules.json"
OVERRIDES_DIR = ROOT_DIR / "overrides"
OUTPUT_DIR = ROOT_DIR / "rules"
REPORT_PATH = ROOT_DIR / "meta" / "build-report.json"

DOMAIN_RE = re.compile(r"^[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)*$")
MAX_PAYLOAD_BYTES = 20_000_000
MAX_DROP_RATIO = 0.20

HTTP_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


@dataclass(frozen=True)
class RuleSpec:
    name: str
    geosite: list[str] = field(default_factory=list)
    geoip: list[str] = field(default_factory=list)
    exclude_geosite: list[str] = field(default_factory=list)
    required_domains: list[str] = field(default_factory=list)


class RuleIndex:
    """Tracks domain/suffix and literal coverage for deduplication and exclusion."""

    def __init__(self) -> None:
        self._exact_domains: set[str] = set()
        self._suffixes: set[str] = set()
        self._literals: set[str] = set()

    def add(self, entry: str) -> None:
        self._literals.add(entry)
        kind, value = entry.split(",", 1)
        if kind == "DOMAIN-SUFFIX":
            self._suffixes.add(value)
        elif kind == "DOMAIN":
            self._exact_domains.add(value)

    def covers(self, entry: str) -> bool:
        if entry in self._literals:
            return True
        parts = entry.split(",")
        kind, target = parts[0], parts[1]
        if kind not in {"DOMAIN", "DOMAIN-SUFFIX"}:
            return False
        if kind == "DOMAIN" and target in self._exact_domains:
            return True
        labels = target.split(".")
        return any(".".join(labels[i:]) in self._suffixes for i in range(len(labels)))


def fetch_text(url: str, retries: int = 3) -> str:
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "loon-rules-generator/1.0"})
            with HTTP_OPENER.open(req, timeout=45) as resp:
                raw = resp.read(MAX_PAYLOAD_BYTES + 1)
            if len(raw) > MAX_PAYLOAD_BYTES:
                raise ValueError(f"Upstream payload exceeds limit: {url}")
            return raw.decode("utf-8-sig")
        except Exception as exc:
            last_err = exc
            if attempt + 1 < retries:
                time.sleep(attempt + 1)
    raise RuntimeError(f"Failed to fetch {url}: {last_err}") from last_err


def parse_lines(content: str) -> list[str]:
    return [
        line.strip()
        for line in content.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def to_loon_domain(raw_item: str) -> str:
    if raw_item.startswith("+."):
        kind, host = "DOMAIN-SUFFIX", raw_item[2:]
    else:
        kind, host = "DOMAIN", raw_item
    host = host.lower()
    if not DOMAIN_RE.fullmatch(host):
        raise ValueError(f"Invalid domain entry: {raw_item!r}")
    return f"{kind},{host}"


def to_loon_cidr(raw_cidr: str, no_resolve: bool = True) -> str:
    net = ipaddress.ip_network(raw_cidr, strict=False)
    prefix = "IP-CIDR6" if net.version == 6 else "IP-CIDR"
    suffix = ",no-resolve" if no_resolve else ""
    return f"{prefix},{net}{suffix}"


def validate_loon_rule(entry: str) -> str:
    parts = entry.split(",")
    kind = parts[0]
    if kind in {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"} and len(parts) == 2:
        if not parts[1] or re.search(r"[\s,]", parts[1]):
            raise ValueError(f"Malformed domain rule: {entry!r}")
        return entry
    if kind == "USER-AGENT" and len(parts) == 2:
        if not parts[1] or "," in parts[1]:
            raise ValueError(f"Malformed user-agent rule: {entry!r}")
        return entry
    if kind in {"IP-CIDR", "IP-CIDR6"} and len(parts) in {2, 3}:
        no_resolve = len(parts) == 3
        if no_resolve and parts[2] != "no-resolve":
            raise ValueError(f"Unsupported CIDR option: {entry!r}")
        canonical = to_loon_cidr(parts[1], no_resolve=no_resolve)
        if canonical != entry:
            raise ValueError(f"Non-canonical CIDR rule: {entry!r} (expected {canonical!r})")
        return entry
    raise ValueError(f"Unsupported Loon rule: {entry!r}")


def deduplicate(entries: list[str]) -> list[str]:
    # Sort broader suffixes first so narrower redundant entries are dropped safely.
    ranked = sorted(
        set(entries),
        key=lambda r: (
            0 if r.startswith("DOMAIN-SUFFIX,") else 1,
            r.split(",", 2)[1].count("."),
            r,
        ),
    )
    index = RuleIndex()
    result: list[str] = []
    for entry in ranked:
        validate_loon_rule(entry)
        if not index.covers(entry):
            result.append(entry)
            index.add(entry)
    return result


def load_manifest(path: Path) -> tuple[str, list[RuleSpec]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    base = payload["upstream_base"].rstrip("/") + "/"
    specs = [
        RuleSpec(
            name=item["name"],
            geosite=item.get("geosite", []),
            geoip=item.get("geoip", []),
            exclude_geosite=item.get("exclude_geosite", []),
            required_domains=item.get("required_domains", []),
        )
        for item in payload["rules"]
    ]
    return base, specs


def collect_urls(base: str, specs: list[RuleSpec]) -> dict[str, str]:
    urls: dict[str, str] = {}
    for spec in specs:
        for name in spec.geosite + spec.exclude_geosite:
            urls[f"geosite/{name}"] = f"{base}geosite/{name}.list"
        for name in spec.geoip:
            urls[f"geoip/{name}"] = f"{base}geoip/{name}.list"
    return urls


def render_rule_file(spec: RuleSpec, rules: list[str]) -> str:
    sources = [f"geosite/{s}" for s in spec.geosite] + [f"geoip/{s}" for s in spec.geoip]
    header = [
        f"# Rule: {spec.name}",
        f"# Upstream: {', '.join(sources)}",
        f"# Count: {len(rules)}",
        f"# Local additions: overrides/{spec.name}.list",
    ]
    if spec.exclude_geosite:
        header.insert(2, f"# Excluded: {', '.join('geosite/' + s for s in spec.exclude_geosite)}")
    return "\n".join(header + rules) + "\n"


def run_self_tests() -> None:
    assert deduplicate(["DOMAIN-SUFFIX,example.com", "DOMAIN,sub.example.com"]) == [
        "DOMAIN-SUFFIX,example.com"
    ]
    idx = RuleIndex()
    idx.add("DOMAIN-SUFFIX,api.example.com")
    assert idx.covers("DOMAIN,v1.api.example.com")
    assert not idx.covers("DOMAIN-SUFFIX,example.com")
    assert not idx.covers("DOMAIN,notexample.com")
    assert to_loon_cidr("2001:db8::/32", no_resolve=True) == "IP-CIDR6,2001:db8::/32,no-resolve"
    _, specs = load_manifest(CONFIG_PATH)
    assert len(specs) > 0
    assert len({s.name for s in specs}) == len(specs), "Duplicate rule names in config/rules.json"


def build(only: set[str] | None = None, dry_run: bool = False) -> None:
    base, all_specs = load_manifest(CONFIG_PATH)
    specs = [s for s in all_specs if not only or s.name in only]
    if not specs:
        raise ValueError(f"No matching rules for filter: {sorted(only or [])}")

    urls = collect_urls(base, specs)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        fetched = dict(zip(urls.keys(), pool.map(fetch_text, urls.values())))

    prev_report = {}
    if REPORT_PATH.exists():
        prev_report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    report_rules: dict[str, dict[str, int]] = {}
    rendered_files: dict[Path, str] = {}

    for spec in specs:
        entries: list[str] = []
        for gs in spec.geosite:
            entries.extend(to_loon_domain(x) for x in parse_lines(fetched[f"geosite/{gs}"]))
        for gi in spec.geoip:
            entries.extend(to_loon_cidr(x, no_resolve=True) for x in parse_lines(fetched[f"geoip/{gi}"]))

        if spec.exclude_geosite:
            excluded = RuleIndex()
            for ex in spec.exclude_geosite:
                for x in parse_lines(fetched[f"geosite/{ex}"]):
                    excluded.add(to_loon_domain(x))
            entries = [e for e in entries if not excluded.covers(e)]

        override_file = OVERRIDES_DIR / f"{spec.name}.list"
        if override_file.exists():
            entries.extend(validate_loon_rule(x) for x in parse_lines(override_file.read_text(encoding="utf-8-sig")))

        if not entries:
            raise ValueError(f"Rule set {spec.name!r} resolved to 0 entries")

        prev_raw = prev_report.get("rules", {}).get(spec.name, {}).get("raw_count", 0)
        if prev_raw and len(entries) < prev_raw * (1.0 - MAX_DROP_RATIO):
            raise ValueError(
                f"Rule set {spec.name!r} dropped more than {int(MAX_DROP_RATIO * 100)}%: {prev_raw} -> {len(entries)}"
            )

        compacted = deduplicate(entries)

        if spec.required_domains:
            idx = RuleIndex()
            for r in compacted:
                idx.add(r)
            missing = [d for d in spec.required_domains if not idx.covers(f"DOMAIN,{d}")]
            if missing:
                raise ValueError(f"Rule set {spec.name!r} missing required domains: {missing}")

        report_rules[spec.name] = {
            "raw_count": len(entries),
            "final_count": len(compacted),
            "deduplicated": len(entries) - len(compacted),
        }
        rendered_files[OUTPUT_DIR / f"{spec.name}.list"] = render_rule_file(spec, compacted)

    if not dry_run:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        for path, text in rendered_files.items():
            path.write_text(text, encoding="utf-8", newline="\n")

        if not only:
            REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
            report_payload = {
                "upstream_base": base,
                "rules": report_rules,
                "upstream_urls": urls,
                "upstream_sha256": {
                    k: hashlib.sha256(v.encode("utf-8")).hexdigest() for k, v in sorted(fetched.items())
                },
            }
            REPORT_PATH.write_text(
                json.dumps(report_payload, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
                newline="\n",
            )

    summary_lines = [
        f"{spec.name:<12} {report_rules[spec.name]['raw_count']:>5} -> {report_rules[spec.name]['final_count']:<5}"
        for spec in specs
    ]
    summary = "\n".join(summary_lines)
    print(summary)

    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary and not dry_run:
        Path(step_summary).write_text(
            "## Loon Rules Build Report\n\n```\n" + summary + "\n```\n",
            encoding="utf-8",
        )


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build Loon rule lists from config/rules.json.")
    parser.add_argument("--check", action="store_true", help="Run built-in unit checks and exit.")
    parser.add_argument("--dry-run", action="store_true", help="Fetch and validate without writing files.")
    parser.add_argument("--only", type=str, default="", help="Comma-separated list of rule names to build.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    if args.check:
        run_self_tests()
        print("Self-checks passed.")
        return 0
    only = {s.strip() for s in args.only.split(",") if s.strip()} or None
    build(only=only, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
