#!/usr/bin/env python3
"""Sync Loon plugins (.lpx) from upstream repositories via declarative config."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

PLUGINS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = PLUGINS_DIR.parent
CONFIG_PATH = PLUGINS_DIR / "config" / "plugins.json"
REPORT_PATH = PLUGINS_DIR / "meta" / "sync-report.json"
README_PATH = REPO_ROOT / "README.md"

MAX_PAYLOAD_BYTES = 5_000_000
SEMVER_RE = re.compile(r"^v?(\d+)(?:\.(\d+))?(?:\.(\d+))?(?:[.-](.+))?$")
SCRIPT_KEY_RE = re.compile(
    r",\s*(?=(?:type|pattern|requires-body|max-size|script-path|timeout|"
    r"binary-body-mode|debug|cronexp|wake-system|argument)\s*=)"
)


@dataclass(frozen=True)
class PluginSpec:
    id: str
    output: str
    provider: str
    repo: str
    tag_prefix: str
    source_module: str
    name_template: str
    desc_prefix: str
    max_desc_length: int
    system: str
    readme_desc_template: str = ""


def http_get_bytes(url: str, retries: int = 3, method: str = "GET") -> bytes:
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "loon-plugins-sync/1.0"},
                method=method,
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                if method == "HEAD":
                    return b""
                raw = resp.read(MAX_PAYLOAD_BYTES + 1)
            if len(raw) > MAX_PAYLOAD_BYTES:
                raise ValueError(f"Upstream payload exceeds limit: {url}")
            return raw
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in {403, 405}:
                return http_get_bytes(url, retries=retries, method="GET")
            last_err = exc
        except Exception as exc:
            last_err = exc
        if attempt + 1 < retries:
            time.sleep(attempt + 1)
    raise RuntimeError(f"Failed to {method} {url}: {last_err}") from last_err


def fetch_text(url: str) -> str:
    return http_get_bytes(url).decode("utf-8-sig")


def verify_url_reachable(url: str) -> None:
    if not url.startswith("https://"):
        raise ValueError(f"Non-HTTPS script URL rejected: {url}")
    http_get_bytes(url, method="HEAD")


def semver_key(tag: str) -> tuple[int, int, int, int, str]:
    match = SEMVER_RE.fullmatch(tag.strip())
    if not match:
        return (-1, -1, -1, -1, tag)
    major = int(match.group(1))
    minor = int(match.group(2) or 0)
    patch = int(match.group(3) or 0)
    prerelease = match.group(4)
    # Stable releases sort above prereleases of the same numeric version.
    stable_flag = 1 if prerelease is None else 0
    return (major, minor, patch, stable_flag, prerelease or "")


def resolve_latest_tag(spec: PluginSpec) -> tuple[str, str]:
    if spec.provider == "gitlab":
        encoded = urllib.parse.quote(spec.repo, safe="")
        api_url = f"https://gitlab.com/api/v4/projects/{encoded}/repository/tags?per_page=50"
        tags = json.loads(fetch_text(api_url))
        candidates = [
            (item["name"], item["commit"]["id"])
            for item in tags
            if isinstance(item.get("name"), str)
            and item["name"].startswith(spec.tag_prefix)
            and SEMVER_RE.fullmatch(item["name"])
        ]
    elif spec.provider == "github":
        api_url = f"https://api.github.com/repos/{spec.repo}/tags?per_page=50"
        tags = json.loads(fetch_text(api_url))
        candidates = [
            (item["name"], item["commit"]["sha"])
            for item in tags
            if isinstance(item.get("name"), str)
            and item["name"].startswith(spec.tag_prefix)
            and SEMVER_RE.fullmatch(item["name"])
        ]
    else:
        raise ValueError(f"Unsupported provider: {spec.provider}")

    if not candidates:
        raise RuntimeError(
            f"No matching tags with prefix {spec.tag_prefix!r} found for {spec.repo}"
        )
    return max(candidates, key=lambda pair: semver_key(pair[0]))


def raw_file_url(spec: PluginSpec, ref: str, path: str) -> str:
    clean_path = path.lstrip("/")
    if spec.provider == "gitlab":
        return f"https://gitlab.com/{spec.repo}/-/raw/{ref}/{clean_path}"
    if spec.provider == "github":
        return f"https://raw.githubusercontent.com/{spec.repo}/{ref}/{clean_path}"
    raise ValueError(f"Unsupported provider: {spec.provider}")


def parse_surge_script_line(line: str) -> tuple[str, dict[str, str]]:
    if "=" not in line:
        raise ValueError(f"Malformed Surge [Script] line: {line!r}")
    tag, rhs = line.split("=", 1)
    tag = tag.strip()
    if not tag:
        raise ValueError(f"Missing script tag in line: {line!r}")

    params: dict[str, str] = {}
    for token in SCRIPT_KEY_RE.split(rhs.strip()):
        if "=" not in token:
            raise ValueError(f"Malformed script parameter {token!r} in line: {line!r}")
        key, value = token.split("=", 1)
        params[key.strip()] = value.strip()
    return tag, params


def convert_surge_script_to_loon(line: str) -> tuple[str, str]:
    tag, params = parse_surge_script_line(line)
    script_type = params.get("type", "").strip()
    pattern = params.get("pattern", "").strip()
    script_path = params.get("script-path", "").strip()

    if script_type not in {"http-request", "http-response"}:
        raise ValueError(f"Unsupported script type {script_type!r} in line: {line!r}")
    if not pattern:
        raise ValueError(f"Missing script pattern in line: {line!r}")
    if not script_path:
        raise ValueError(f"Missing script-path in line: {line!r}")

    loon_opts = [f"script-path={script_path}"]
    req_body = params.get("requires-body", "").strip().lower()
    if req_body in {"1", "true"}:
        loon_opts.append("requires-body=true")
    elif req_body in {"0", "false"}:
        loon_opts.append("requires-body=false")

    if params.get("binary-body-mode", "").strip().lower() in {"1", "true"}:
        loon_opts.append("binary-body-mode=true")

    if params.get("timeout", "").strip():
        loon_opts.append(f"timeout={params['timeout'].strip()}")

    loon_opts.append(f"tag={tag}")
    return f"{script_type} {pattern} {', '.join(loon_opts)}", script_path


def convert_surge_rule_to_loon(line: str) -> str:
    # Loon does not support Surge's REJECT-NO-DROP policy name.
    return re.sub(r",\s*REJECT-NO-DROP\s*$", ",REJECT", line.strip())


def convert_surge_mitm_hostname(line: str) -> str:
    _, rhs = line.split("=", 1)
    cleaned = re.sub(r"%(?:APPEND|INSERT)%\s*", "", rhs).strip()
    hosts = [h.strip() for h in cleaned.split(",") if h.strip()]
    if not hosts:
        raise ValueError(f"Empty MitM hostname line: {line!r}")
    return f"hostname = {', '.join(hosts)}"


def format_description(spec: PluginSpec, version: str, upstream_desc: str) -> str:
    prefix = spec.desc_prefix.format(version=version).strip()
    body = upstream_desc.strip()
    # Avoid duplicating leading version token when upstream desc already starts with it.
    if body.startswith(version):
        body = body[len(version) :].lstrip(" ：:;-—")
    combined = f"{prefix}{body}" if body else prefix
    if spec.max_desc_length > 0 and len(combined) > spec.max_desc_length:
        combined = combined[: spec.max_desc_length - 1].rstrip("，、；;, ") + "…"
    return combined


def convert_sgmodule_to_lpx(
    sgmodule_text: str, spec: PluginSpec, version: str
) -> tuple[str, list[str]]:
    upstream_desc = ""
    section: str | None = None
    rules: list[str] = []
    scripts: list[str] = []
    script_urls: list[str] = []
    mitm_lines: list[str] = []

    for raw_line in sgmodule_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#!desc="):
            upstream_desc = line[len("#!desc=") :].strip()
            continue
        if line.startswith("#!"):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip().lower()
            continue

        if section == "rule":
            if line.startswith("#"):
                rules.append(line)
            else:
                rules.append(convert_surge_rule_to_loon(line))
        elif section == "script":
            if line.startswith("#"):
                scripts.append(line)
            else:
                loon_line, script_url = convert_surge_script_to_loon(line)
                scripts.append(loon_line)
                script_urls.append(script_url)
        elif section == "mitm":
            if line.startswith("#"):
                mitm_lines.append(line)
            elif line.lower().startswith("hostname"):
                mitm_lines.append(convert_surge_mitm_hostname(line))

    if not script_urls:
        raise ValueError(f"No [Script] entries parsed from {spec.source_module}")

    out: list[str] = [
        f"#!name={spec.name_template.format(version=version)}",
        f"#!desc={format_description(spec, version, upstream_desc)}",
        f"#!system={spec.system}",
        "",
    ]

    if rules:
        out.append("[Rule]")
        out.extend(rules)
        out.append("")

    out.append("[Script]")
    out.extend(scripts)
    out.append("")

    if mitm_lines:
        out.append("[MitM]")
        out.extend(mitm_lines)
        out.append("")

    return "\n".join(out), script_urls


def load_specs(config_path: Path = CONFIG_PATH) -> list[PluginSpec]:
    data = json.loads(config_path.read_text(encoding="utf-8"))
    specs: list[PluginSpec] = []
    for item in data.get("plugins", []):
        specs.append(
            PluginSpec(
                id=item["id"],
                output=item["output"],
                provider=item["provider"],
                repo=item["repo"],
                tag_prefix=item.get("tag_prefix", "v"),
                source_module=item["source_module"],
                name_template=item["name_template"],
                desc_prefix=item.get("desc_prefix", ""),
                max_desc_length=int(item.get("max_desc_length", 320)),
                system=item.get("system", "iOS"),
                readme_desc_template=item.get("readme_desc_template", ""),
            )
        )
    if not specs:
        raise ValueError(f"No plugins configured in {config_path}")
    return specs


def update_readme(readme_path: Path, output_name: str, new_desc: str) -> bool:
    if not new_desc or not readme_path.exists():
        return False
    original = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^(\|\s*`{re.escape(output_name)}`\s*\|\s*)([^|\n]+?)(\s*\|\s*[^|\n]+?\s*\|)$",
        re.MULTILINE,
    )
    updated, count = pattern.subn(rf"\g<1>{new_desc}\g<3>", original, count=1)
    if count == 0 or updated == original:
        return False
    readme_path.write_text(updated, encoding="utf-8")
    return True


def run_self_checks() -> None:
    # 1. Config loads cleanly.
    specs = load_specs()
    assert len(specs) >= 1

    # 2. Semver sorting handles multi-digit minor/patch and prereleases.
    ordered = sorted(
        ["v7.9.0", "v7.16.0", "v7.16.0-rc1", "v7.2.1", "v10.0.0"],
        key=semver_key,
    )
    assert ordered == ["v7.2.1", "v7.9.0", "v7.16.0-rc1", "v7.16.0", "v10.0.0"], ordered

    # 3. Surge -> Loon conversion handles rules, scripts (including comma in regex), and MitM.
    sample_sgmodule = """#!name=G1 ACQ SKU 管理
#!desc=v7.16.0 五套模板：示例说明
#!system=ios

[Rule]
# 拦截 UDP 443
AND,((PROTOCOL,UDP),(DEST-PORT,443)),REJECT-NO-DROP

[Script]
g1-acq = type=http-response,pattern=^https:\\/\\/one\\.google\\.com\\/,requires-body=1,max-size=0,script-path=https://gitlab.com/crhywun/g1-acq/-/raw/v7.16.0/g1-acq-discount.js
g1-sku-report = type=http-request,pattern=^https:\\/\\/one\\.google\\.com\\/g1-sku-report{1,2}$,requires-body=1,script-path=https://gitlab.com/crhywun/g1-acq/-/raw/v7.16.0/g1-sku-report-discount.js

[MITM]
hostname = %APPEND% one.google.com
"""
    converted, urls = convert_sgmodule_to_lpx(sample_sgmodule, specs[0], "v7.16.0")
    assert "#!name=G1 ACQ v7.16.0 (SKU 管理)" in converted
    assert "#!system=iOS" in converted
    assert "AND,((PROTOCOL,UDP),(DEST-PORT,443)),REJECT\n" in converted
    assert "REJECT-NO-DROP" not in converted
    assert (
        "http-response ^https:\\/\\/one\\.google\\.com\\/ "
        "script-path=https://gitlab.com/crhywun/g1-acq/-/raw/v7.16.0/g1-acq-discount.js, "
        "requires-body=true, tag=g1-acq"
    ) in converted
    assert "pattern=" not in converted
    assert "{1,2}$" in converted
    assert "[MitM]\nhostname = one.google.com\n" in converted
    assert len(urls) == 2


def sync_all(dry_run: bool = False) -> int:
    specs = load_specs()
    report_entries: list[dict[str, object]] = []

    for spec in specs:
        version, commit_sha = resolve_latest_tag(spec)
        source_url = raw_file_url(spec, version, spec.source_module)
        sgmodule_text = fetch_text(source_url)
        lpx_content, script_urls = convert_sgmodule_to_lpx(sgmodule_text, spec, version)

        for script_url in script_urls:
            verify_url_reachable(script_url)

        output_path = PLUGINS_DIR / spec.output
        output_sha256 = hashlib.sha256(lpx_content.encode("utf-8")).hexdigest()

        print(f"[{spec.id}] {version} ({commit_sha[:8]}) -> {output_path.relative_to(REPO_ROOT)}")

        if not dry_run:
            output_path.write_text(lpx_content, encoding="utf-8")
            if spec.readme_desc_template:
                update_readme(
                    README_PATH,
                    spec.output,
                    spec.readme_desc_template.format(version=version),
                )

        report_entries.append(
            {
                "id": spec.id,
                "output": spec.output,
                "repo": spec.repo,
                "version": version,
                "commit": commit_sha,
                "source_url": source_url,
                "script_urls": script_urls,
                "output_sha256": output_sha256,
            }
        )

    if not dry_run:
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(
            json.dumps({"plugins": report_entries}, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync Loon plugins from upstream repos.")
    parser.add_argument("--check", action="store_true", help="Run offline self-checks only.")
    parser.add_argument(
        "--dry-run", action="store_true", help="Fetch and convert without writing files."
    )
    args = parser.parse_args(argv)

    if args.check:
        run_self_checks()
        print("Plugin sync self-checks passed.")
        return 0

    return sync_all(dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
