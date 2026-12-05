#!/usr/bin/env python3
"""Zero-dependency Seam 3B Read-Only Sink Preflight utility (Python 3.9+ stdlib).

Read-only by contract: NEVER creates or modifies config files, directories,
knowledge-base files, or cloud permissions.
"""

from __future__ import annotations

import argparse
from contextlib import redirect_stdout
import io
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_GLOBAL_CONFIG_PATH = Path.home() / ".config" / "zsh-learn" / "config.json"
DEFAULT_LOCAL_KB_PATH = Path.home() / "zsh-learn-kb"

# Non-secret structural identifiers explicitly allowed in config.json
ALLOWED_STRUCTURAL_KEYS = {
    "space_id",
    "node_token",
    "parent_node_token",
    "root_node_token",
    "index_node_token",
    "default_node_token",
    "remote_node_token",
    "kb_spec_path",
    "style_skill",
}
ALLOWED_NODE_TOKEN_RE = re.compile(r"^[a-z0-9_]*_node_token$", re.IGNORECASE)

# Forbidden credential key names (exact or suffix match)
FORBIDDEN_CREDENTIAL_KEY_RE = re.compile(
    r"(?:^|_)(?:app_secret|api_key|access_token|refresh_token|password|passwd|"
    r"client_secret|private_key|secret_key|auth_token|bearer_token|oauth_token|"
    r"user_access_token|tenant_access_token|secret)$",
    re.IGNORECASE,
)

# Forbidden secret-shaped value prefixes (checked across all string values)
FORBIDDEN_VALUE_PREFIXES = (
    "cli_",
    "u-",
    "t-",
    "sk-",
    "ghp_",
    "gho_",
    "github_pat_",
    "AKIA",
)
PRIVATE_KEY_HEADER_RE = re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")
BEARER_PREFIX_RE = re.compile(r"^bearer\s+\S+", re.IGNORECASE)


def _is_allowed_structural_key(key: str) -> bool:
    k = key.strip().lower()
    if k in ALLOWED_STRUCTURAL_KEYS:
        return True
    return bool(ALLOWED_NODE_TOKEN_RE.match(k))


def validate_config_secrets(data: Any, path_prefix: str = "$") -> List[str]:
    """Recursively inspect config JSON for forbidden credential keys or secret-shaped values.

    Never echoes secret values in diagnostic messages.
    """
    issues: List[str] = []
    if isinstance(data, dict):
        for raw_key, val in data.items():
            key = str(raw_key)
            field_path = f"{path_prefix}.{key}"
            if not _is_allowed_structural_key(key) and FORBIDDEN_CREDENTIAL_KEY_RE.search(key):
                issues.append(f"forbidden credential key '{field_path}'")
            issues.extend(validate_config_secrets(val, field_path))
    elif isinstance(data, list):
        for idx, item in enumerate(data):
            issues.extend(validate_config_secrets(item, f"{path_prefix}[{idx}]"))
    elif isinstance(data, str):
        stripped = data.strip()
        for prefix in FORBIDDEN_VALUE_PREFIXES:
            if stripped.startswith(prefix):
                issues.append(
                    f"secret-shaped value prefix '{prefix}' detected at '{path_prefix}'"
                )
                break
        else:
            if BEARER_PREFIX_RE.match(stripped):
                issues.append(f"bearer token value detected at '{path_prefix}'")
            elif PRIVATE_KEY_HEADER_RE.search(stripped):
                issues.append(f"private key material detected at '{path_prefix}'")
    return issues


def _normalize_sink(raw: Optional[str]) -> Optional[str]:
    if not raw or not isinstance(raw, str):
        return None
    s = raw.strip().lower()
    if s in ("local", "local-markdown"):
        return "local-markdown"
    if s == "obsidian":
        return "obsidian"
    if s in ("feishu", "feishu-lark-cli"):
        return "feishu"
    if s == "auto":
        return "auto"
    return s


def _is_inside_git_repo(path: Path) -> bool:
    cur = path.resolve(strict=False)
    for candidate in (cur, *cur.parents):
        try:
            if (candidate / ".git").exists():
                return True
        except OSError:
            continue
    return False


def probe_config(
    config_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
    global_config_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Read-only probe for sink configuration.

    Always probes user-level global config first unless an explicit --config path
    is supplied, then falls back to sandbox ./.learn/config.json.
    """
    base_cwd = (cwd or Path.cwd()).resolve(strict=False)
    g_path = (global_config_path or DEFAULT_GLOBAL_CONFIG_PATH).expanduser()
    sb_path = base_cwd / ".learn" / "config.json"

    info: Dict[str, Any] = {
        "found": False,
        "source": "none",
        "path": None,
        "global_probed": False,
        "sandbox_fallback_used": False,
        "secret_issues": [],
        "data": None,
        "error": None,
    }

    target: Optional[Path] = None
    if config_path is not None:
        p = Path(config_path).expanduser()
        if p.exists():
            target = p
            info["source"] = "explicit"
        else:
            info["path"] = str(p)
            info["error"] = f"explicit config file not found: {p}"
            return info
    else:
        info["global_probed"] = True
        try:
            g_exists = g_path.is_file()
        except OSError:
            g_exists = False
        if g_exists:
            target = g_path
            info["source"] = "global"
        else:
            try:
                sb_exists = sb_path.is_file()
            except OSError:
                sb_exists = False
            if sb_exists:
                target = sb_path
                info["source"] = "sandbox"
                info["sandbox_fallback_used"] = True

    if target is None:
        return info

    info["found"] = True
    info["path"] = str(target)
    try:
        raw_text = target.read_text(encoding="utf-8")
        parsed = json.loads(raw_text)
    except (OSError, json.JSONDecodeError) as exc:
        info["error"] = f"invalid config JSON at {target}: {exc}"
        return info

    if not isinstance(parsed, dict):
        info["error"] = f"config root must be a JSON object at {target}"
        return info

    info["data"] = parsed
    info["secret_issues"] = validate_config_secrets(parsed)
    return info


FRONTMATTER_RE = re.compile(r"\A---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|\Z)")
SYNC_PENDING_RE = re.compile(r"(?m)^\s*sync_status\s*:\s*['\"]?pending['\"]?\s*$")
TARGET_FEISHU_RE = re.compile(
    r"(?m)^\s*target_sink\s*:\s*['\"]?feishu(?:-lark-cli)?['\"]?\s*$"
)


def _count_pending_sync(root_dir: Path) -> int:
    """Read-only scan for local Markdown assets tagged sync_status: pending + target_sink: feishu."""
    count = 0
    try:
        for md_file in root_dir.rglob("*.md"):
            # Skip hidden directories such as .obsidian or .git
            if any(part.startswith(".") for part in md_file.relative_to(root_dir).parts):
                continue
            try:
                head = md_file.read_text(encoding="utf-8", errors="ignore")[:4096]
            except OSError:
                continue
            fm = FRONTMATTER_RE.match(head)
            if not fm:
                continue
            fm_text = fm.group(1)
            if SYNC_PENDING_RE.search(fm_text) and TARGET_FEISHU_RE.search(fm_text):
                count += 1
    except OSError:
        return count
    return count


def _resolve_local_target_path(
    sink: str,
    cfg_data: Dict[str, Any],
    local_path: Optional[Path],
) -> Path:
    if local_path is not None:
        return Path(local_path).expanduser()
    local_section = cfg_data.get("local") if isinstance(cfg_data.get("local"), dict) else {}
    obs_section = cfg_data.get("obsidian") if isinstance(cfg_data.get("obsidian"), dict) else {}
    raw: Optional[str] = None
    if sink == "obsidian":
        raw = (
            cfg_data.get("vault_path")
            or obs_section.get("vault_path")
            or cfg_data.get("local_path")
            or local_section.get("path")
        )
    else:
        raw = (
            cfg_data.get("local_path")
            or local_section.get("path")
            or cfg_data.get("vault_path")
        )
    if isinstance(raw, str) and raw.strip():
        return Path(raw.strip()).expanduser()
    return DEFAULT_LOCAL_KB_PATH


def _nearest_existing_ancestor(path: Path) -> Optional[Path]:
    cur = path.resolve(strict=False)
    for ancestor in cur.parents:
        try:
            if ancestor.exists():
                return ancestor
        except OSError:
            continue
    return None


def inspect_local_sink(
    sink: str,
    target_path: Path,
) -> Tuple[bool, str, Dict[str, Any], List[str], List[str], str]:
    """Read-only inspection of a local Markdown directory or Obsidian vault."""
    resolved = target_path.expanduser().resolve(strict=False)
    errors: List[str] = []
    warnings: List[str] = []

    exists = False
    is_dir = False
    writable = False
    parent_writable = False
    is_obsidian_vault = False
    inside_git_repo = _is_inside_git_repo(resolved)
    pending_sync_count = 0

    try:
        exists = resolved.exists()
        is_dir = resolved.is_dir() if exists else False
    except OSError as exc:
        errors.append(f"cannot inspect local path '{resolved}': {exc}")

    if exists and is_dir:
        writable = os.access(str(resolved), os.W_OK | os.X_OK)
        parent_writable = writable
        try:
            is_obsidian_vault = (resolved / ".obsidian").is_dir()
        except OSError:
            is_obsidian_vault = False
        pending_sync_count = _count_pending_sync(resolved)
    elif not exists:
        ancestor = _nearest_existing_ancestor(resolved)
        if ancestor is not None and ancestor.is_dir():
            parent_writable = os.access(str(ancestor), os.W_OK | os.X_OK)

    local_info: Dict[str, Any] = {
        "path": str(resolved),
        "exists": exists,
        "is_dir": is_dir,
        "writable": writable,
        "parent_writable": parent_writable,
        "is_obsidian_vault": is_obsidian_vault,
        "inside_git_repo": inside_git_repo,
        "pending_sync_count": pending_sync_count,
    }

    if inside_git_repo:
        warnings.append(
            f"Local sink path '{resolved}' is inside a Git repository; prefer an out-of-repo path (e.g., ~/zsh-learn-kb/) or add it to .gitignore."
        )

    if exists and not is_dir:
        errors.append(f"local sink path exists but is not a directory: {resolved}")
        return (
            False,
            "local_path_invalid",
            local_info,
            errors,
            warnings,
            "Point the local sink to a directory path rather than an existing file.",
        )

    if sink == "obsidian":
        if not exists:
            errors.append(f"Obsidian vault directory does not exist: {resolved}")
            return (
                False,
                "local_path_missing",
                local_info,
                errors,
                warnings,
                "Provide an existing Obsidian vault path or switch to local-markdown default ~/zsh-learn-kb/.",
            )
        if not writable:
            errors.append(f"Obsidian vault directory is not writable: {resolved}")
            return (
                False,
                "local_not_writable",
                local_info,
                errors,
                warnings,
                "Check directory permissions for the Obsidian vault or fall back to an approved writable path.",
            )
        if not is_obsidian_vault:
            warnings.append(
                f"No '.obsidian' directory found under '{resolved}'; treating as a plain Markdown vault folder."
            )
        return (True, "ready", local_info, errors, warnings, "")

    # local-markdown mode
    if exists:
        if not writable:
            errors.append(f"local Markdown directory is not writable: {resolved}")
            return (
                False,
                "local_not_writable",
                local_info,
                errors,
                warnings,
                "Check directory permissions or fall back to isolated ./.learn/kb/ (with .gitignore).",
            )
        return (True, "ready", local_info, errors, warnings, "")

    # Does not exist yet: ready if nearest existing ancestor is writable (strictly read-only — do NOT create it)
    if not parent_writable:
        errors.append(
            f"local Markdown directory does not exist and parent directory is not writable: {resolved}"
        )
        return (
            False,
            "local_not_writable",
            local_info,
            errors,
            warnings,
            "External writes appear blocked; offer isolated ./.learn/kb/ (with .gitignore reminder) or text-only Quick Mode.",
        )

    return (True, "ready", local_info, errors, warnings, "")


def inspect_feishu_sink(
    cfg_data: Dict[str, Any],
    lark_bin: str = "lark-cli",
) -> Tuple[bool, str, Dict[str, Any], List[str], List[str], str]:
    """Read-only Feishu sink inspection hook (extended with full lark-cli discovery in Ticket 04)."""
    resolved_bin = shutil.which(lark_bin)
    feishu_info: Dict[str, Any] = {
        "lark_bin": lark_bin,
        "cli_found": resolved_bin is not None,
        "cli_path": resolved_bin,
        "spaces": [],
        "my_library": None,
        "open_sharing": None,
    }
    if resolved_bin is None:
        return (
            False,
            "cli_missing",
            feishu_info,
            [f"Feishu CLI '{lark_bin}' was not found in PATH."],
            [],
            "Install and authenticate lark-cli (--as user), or fall back to local Markdown with sync_status: pending.",
        )
    return (
        False,
        "feishu_unverified",
        feishu_info,
        [],
        ["Full lark-cli space/auth inspection is not yet enabled in this build."],
        "Fall back to local Markdown with sync_status: pending until Feishu preflight inspection is available.",
    )


def run_preflight(
    sink: str = "auto",
    config_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
    local_path: Optional[Path] = None,
    lark_bin: str = "lark-cli",
    global_config_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Run read-only sink preflight and return deterministic status payload."""
    base_cwd = (cwd or Path.cwd()).resolve(strict=False)
    cfg = probe_config(
        config_path=config_path,
        cwd=base_cwd,
        global_config_path=global_config_path,
    )

    config_public = {
        "found": cfg["found"],
        "source": cfg["source"],
        "path": cfg["path"],
        "global_probed": cfg["global_probed"],
        "sandbox_fallback_used": cfg["sandbox_fallback_used"],
        "secret_issues": list(cfg["secret_issues"]),
    }

    errors: List[str] = []
    warnings: List[str] = []

    if cfg["sandbox_fallback_used"] and _is_inside_git_repo(base_cwd):
        warnings.append(
            "Using sandbox fallback ./.learn/config.json inside a Git repository; ensure '.learn/' is in .gitignore."
        )

    if cfg["error"] is not None:
        errors.append(cfg["error"])
        return {
            "ok": False,
            "status": "config_invalid",
            "sink": _normalize_sink(sink) or "auto",
            "read_only": True,
            "config": config_public,
            "local": None,
            "feishu": None,
            "errors": errors,
            "warnings": warnings,
            "next_action": "Fix or remove the malformed config.json file and re-run sink preflight.",
        }

    cfg_data: Dict[str, Any] = cfg["data"] or {}
    req_sink = _normalize_sink(sink) or "auto"
    resolved_sink = req_sink
    if resolved_sink == "auto":
        cfg_sink = _normalize_sink(cfg_data.get("sink"))
        if cfg_sink and cfg_sink != "auto":
            resolved_sink = cfg_sink
        elif local_path is not None:
            resolved_sink = "local-markdown"

    # Security gate: secret hygiene ALWAYS runs before adapter checks.
    if cfg["secret_issues"]:
        errors.extend(cfg["secret_issues"])
        return {
            "ok": False,
            "status": "config_has_secret",
            "sink": resolved_sink if resolved_sink != "auto" else "unconfigured",
            "read_only": True,
            "config": config_public,
            "local": None,
            "feishu": None,
            "errors": errors,
            "warnings": warnings,
            "next_action": "Remove credential keys and secret-shaped tokens from config.json; keep only non-secret structural IDs (space_id, *_node_token, kb_spec_path, style_skill).",
        }

    if resolved_sink == "auto":
        return {
            "ok": False,
            "status": "unconfigured",
            "sink": "unconfigured",
            "read_only": True,
            "config": config_public,
            "local": None,
            "feishu": None,
            "errors": [],
            "warnings": warnings,
            "next_action": "Run one-time Sink Binding to choose Feishu Wiki, Obsidian/local Markdown, or default ~/zsh-learn-kb/.",
        }

    if resolved_sink in ("local-markdown", "obsidian"):
        target_dir = _resolve_local_target_path(resolved_sink, cfg_data, local_path)
        ok, status, local_info, l_errs, l_warns, next_act = inspect_local_sink(
            resolved_sink, target_dir
        )
        errors.extend(l_errs)
        warnings.extend(l_warns)
        return {
            "ok": ok,
            "status": status,
            "sink": resolved_sink,
            "read_only": True,
            "config": config_public,
            "local": local_info,
            "feishu": None,
            "errors": errors,
            "warnings": warnings,
            "next_action": next_act,
        }

    if resolved_sink == "feishu":
        ok, status, feishu_info, f_errs, f_warns, next_act = inspect_feishu_sink(
            cfg_data, lark_bin=lark_bin
        )
        errors.extend(f_errs)
        warnings.extend(f_warns)
        # Also include read-only local fallback info so pending_sync_count is visible if present
        fallback_dir = _resolve_local_target_path("local-markdown", cfg_data, local_path)
        _, _, local_info, _, _, _ = inspect_local_sink("local-markdown", fallback_dir)
        return {
            "ok": ok,
            "status": status,
            "sink": resolved_sink,
            "read_only": True,
            "config": config_public,
            "local": local_info,
            "feishu": feishu_info,
            "errors": errors,
            "warnings": warnings,
            "next_action": next_act,
        }

    errors.append(f"unsupported sink type '{resolved_sink}'")
    return {
        "ok": False,
        "status": "config_invalid",
        "sink": resolved_sink,
        "read_only": True,
        "config": config_public,
        "local": None,
        "feishu": None,
        "errors": errors,
        "warnings": warnings,
        "next_action": "Set sink to one of: local-markdown, obsidian, feishu.",
    }


def run_self_test() -> int:
    """Run offline self-test suite for Sink Preflight."""
    passed = 0
    failed = 0

    def check(name: str, condition: bool, detail: str = "") -> None:
        nonlocal passed, failed
        if condition:
            print(f"PASS: {name}")
            passed += 1
        else:
            print(f"FAIL: {name}" + (f" — {detail}" if detail else ""))
            failed += 1

    with tempfile.TemporaryDirectory(prefix="zsh-learn-preflight-") as tmp:
        root = Path(tmp)

        # Slice 1.1: Global config probed read-only first and beats sandbox config
        g_cfg = root / "home" / ".config" / "zsh-learn" / "config.json"
        g_cfg.parent.mkdir(parents=True)
        kb_dir = root / "kb-global"
        kb_dir.mkdir()
        g_cfg.write_text(
            json.dumps({"sink": "local-markdown", "local_path": str(kb_dir)}),
            encoding="utf-8",
        )
        proj = root / "repo"
        (proj / ".learn").mkdir(parents=True)
        (proj / ".learn" / "config.json").write_text(
            json.dumps({"sink": "local-markdown", "local_path": str(root / "kb-sandbox")}),
            encoding="utf-8",
        )
        res = run_preflight(cwd=proj, global_config_path=g_cfg)
        check(
            "1a: global config takes precedence over sandbox config",
            res["config"]["found"] is True
            and res["config"]["source"] == "global"
            and res["config"]["global_probed"] is True
            and res["config"]["sandbox_fallback_used"] is False,
            str(res),
        )

        # Slice 1.2: Sandbox fallback ./.learn/config.json used when global config missing
        missing_global = root / "home2" / ".config" / "zsh-learn" / "config.json"
        (proj / ".git").mkdir()
        res_sb = run_preflight(cwd=proj, global_config_path=missing_global)
        check(
            "1b: sandbox ./.learn/config.json fallback when global missing (+ .gitignore warning in Git repo)",
            res_sb["config"]["found"] is True
            and res_sb["config"]["source"] == "sandbox"
            and res_sb["config"]["global_probed"] is True
            and res_sb["config"]["sandbox_fallback_used"] is True
            and any(".gitignore" in w for w in res_sb["warnings"]),
            str(res_sb),
        )

        # Slice 1.3: Unconfigured when neither global nor sandbox exists (strictly read-only)
        empty_proj = root / "empty-repo"
        empty_proj.mkdir()
        res_unc = run_preflight(cwd=empty_proj, global_config_path=missing_global)
        check(
            "1c: unconfigured returns ok=False and creates nothing on disk",
            res_unc["ok"] is False
            and res_unc["status"] == "unconfigured"
            and res_unc["read_only"] is True
            and not missing_global.exists()
            and not (empty_proj / ".learn").exists(),
            str(res_unc),
        )

        # Slice 1.4: Malformed JSON config returns config_invalid
        bad_cfg = root / "bad-config.json"
        bad_cfg.write_text("{not valid json", encoding="utf-8")
        res_bad = run_preflight(config_path=bad_cfg, cwd=empty_proj)
        check(
            "1d: malformed JSON config returns config_invalid",
            res_bad["ok"] is False and res_bad["status"] == "config_invalid",
            str(res_bad),
        )

        # Slice 2: Precise credential & secret rejection
        # 2a: Non-secret structural keys allowed
        valid_struct_cfg = root / "valid-struct.json"
        valid_struct_cfg.write_text(
            json.dumps(
                {
                    "sink": "local-markdown",
                    "local_path": str(kb_dir),
                    "style_skill": "sepia-write",
                    "feishu": {
                        "space_id": "7123456789012345678",
                        "parent_node_token": "wikcnAbcDef123456789",
                        "root_node_token": "wikcnRoot987654321",
                        "index_node_token": "wikcnIdx11223344",
                        "kb_spec_path": str(root / "SPEC.md"),
                    },
                }
            ),
            encoding="utf-8",
        )
        res_struct = run_preflight(config_path=valid_struct_cfg, cwd=empty_proj)
        check(
            "2a: non-secret structural keys (space_id, *_node_token, kb_spec_path, style_skill) allowed",
            res_struct["ok"] is True
            and res_struct["status"] == "ready"
            and res_struct["config"]["secret_issues"] == [],
            str(res_struct),
        )

        # 2b: Forbidden credential keys rejected
        for bad_key in ("app_secret", "api_key", "access_token", "refresh_token", "password"):
            sec_cfg = root / f"bad-key-{bad_key}.json"
            sec_cfg.write_text(
                json.dumps(
                    {
                        "sink": "local-markdown",
                        "local_path": str(kb_dir),
                        "feishu": {bad_key: "plain-placeholder-value"},
                    }
                ),
                encoding="utf-8",
            )
            res_sec = run_preflight(config_path=sec_cfg, cwd=empty_proj)
            check(
                f"2b({bad_key}): credential key triggers config_has_secret",
                res_sec["ok"] is False
                and res_sec["status"] == "config_has_secret"
                and len(res_sec["config"]["secret_issues"]) >= 1,
                str(res_sec),
            )

        # 2c: Secret-shaped value prefixes rejected even under allowed structural keys
        for idx, (prefix, sample_val) in enumerate(
            [
                ("cli_", "cli_a1b2c3d4e5f67890"),
                ("u-", "u-7a8b9c0d1e2f3a4b5c"),
                ("t-", "t-g104a1b2c3d4e5f6"),
                ("sk-", "sk-proj-1234567890abcdef"),
                ("ghp_", "ghp_1234567890abcdefghij"),
            ]
        ):
            val_cfg = root / f"bad-val-{idx}.json"
            val_cfg.write_text(
                json.dumps(
                    {
                        "sink": "local-markdown",
                        "local_path": str(kb_dir),
                        "feishu": {"parent_node_token": sample_val},
                    }
                ),
                encoding="utf-8",
            )
            res_val = run_preflight(config_path=val_cfg, cwd=empty_proj)
            check(
                f"2c({prefix}): secret-shaped value prefix triggers config_has_secret",
                res_val["ok"] is False
                and res_val["status"] == "config_has_secret"
                and len(res_val["config"]["secret_issues"]) >= 1
                and sample_val not in json.dumps(res_val),
                str(res_val),
            )

        # 2d: Secret-shaped value inside a JSON list is caught without echoing secret
        list_sec_val = "sk-live-secret999999"
        list_sec_cfg = root / "bad-list-val.json"
        list_sec_cfg.write_text(
            json.dumps({"sink": "local-markdown", "local_path": str(kb_dir), "notes": [list_sec_val]}),
            encoding="utf-8",
        )
        res_list_sec = run_preflight(config_path=list_sec_cfg, cwd=empty_proj)
        check(
            "2d: secret-shaped value in list triggers config_has_secret without echoing secret",
            res_list_sec["ok"] is False
            and res_list_sec["status"] == "config_has_secret"
            and list_sec_val not in json.dumps(res_list_sec),
            str(res_list_sec),
        )

        # Slice 3: Local Markdown & Obsidian directory readiness (strictly read-only)
        # 3a: Existing writable local-markdown directory
        res_l_ok = run_preflight(sink="local-markdown", local_path=kb_dir, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3a: existing writable local-markdown directory is ready",
            res_l_ok["ok"] is True
            and res_l_ok["status"] == "ready"
            and res_l_ok["local"] is not None
            and res_l_ok["local"]["exists"] is True
            and res_l_ok["local"]["writable"] is True,
            str(res_l_ok),
        )

        # 3b: Non-existent local-markdown dir with writable parent is ready WITHOUT creating dir
        future_kb = root / "future-zsh-learn-kb"
        res_l_new = run_preflight(sink="local-markdown", local_path=future_kb, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3b: non-existent local-markdown dir with writable parent is ready and NOT created",
            res_l_new["ok"] is True
            and res_l_new["status"] == "ready"
            and res_l_new["local"] is not None
            and res_l_new["local"]["exists"] is False
            and res_l_new["local"]["parent_writable"] is True
            and not future_kb.exists(),
            str(res_l_new),
        )

        # 3c: Target path is a regular file -> local_path_invalid
        file_as_kb = root / "not-a-dir.md"
        file_as_kb.write_text("hi", encoding="utf-8")
        res_l_file = run_preflight(sink="local-markdown", local_path=file_as_kb, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3c: local-markdown path pointing to a regular file returns local_path_invalid",
            res_l_file["ok"] is False and res_l_file["status"] == "local_path_invalid",
            str(res_l_file),
        )

        # 3d: Non-writable local directory & non-writable parent -> local_not_writable
        ro_dir = root / "readonly-kb"
        ro_dir.mkdir()
        try:
            ro_dir.chmod(0o555)
            res_l_ro = run_preflight(sink="local-markdown", local_path=ro_dir, cwd=empty_proj, global_config_path=missing_global)
            check(
                "3d: non-writable local-markdown dir returns local_not_writable",
                res_l_ro["ok"] is False and res_l_ro["status"] == "local_not_writable",
                str(res_l_ro),
            )
            res_l_ro_child = run_preflight(
                sink="local-markdown",
                local_path=ro_dir / "nested-new-kb",
                cwd=empty_proj,
                global_config_path=missing_global,
            )
            check(
                "3h: missing local-markdown dir under read-only parent returns local_not_writable",
                res_l_ro_child["ok"] is False
                and res_l_ro_child["status"] == "local_not_writable"
                and res_l_ro_child["local"]["parent_writable"] is False,
                str(res_l_ro_child),
            )
        finally:
            ro_dir.chmod(0o755)

        # 3e: Obsidian vault readiness (.obsidian present vs absent vs missing vault)
        obs_vault = root / "obsidian-vault"
        (obs_vault / ".obsidian").mkdir(parents=True)
        res_obs_ok = run_preflight(sink="obsidian", local_path=obs_vault, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3e(1): Obsidian vault with .obsidian/ is ready and detected",
            res_obs_ok["ok"] is True
            and res_obs_ok["status"] == "ready"
            and res_obs_ok["local"]["is_obsidian_vault"] is True,
            str(res_obs_ok),
        )

        obs_plain = root / "plain-dir-as-obsidian"
        obs_plain.mkdir()
        res_obs_warn = run_preflight(sink="obsidian", local_path=obs_plain, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3e(2): Obsidian target without .obsidian/ is ready with warning",
            res_obs_warn["ok"] is True
            and res_obs_warn["local"]["is_obsidian_vault"] is False
            and any(".obsidian" in w for w in res_obs_warn["warnings"]),
            str(res_obs_warn),
        )

        obs_missing = root / "missing-obsidian-vault"
        res_obs_miss = run_preflight(sink="obsidian", local_path=obs_missing, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3e(3): missing Obsidian vault returns local_path_missing",
            res_obs_miss["ok"] is False
            and res_obs_miss["status"] == "local_path_missing"
            and not obs_missing.exists(),
            str(res_obs_miss),
        )

        # 3f: Local sink inside a Git repository triggers warning
        git_repo = root / "git-project"
        (git_repo / ".git").mkdir(parents=True)
        in_repo_kb = git_repo / "notes"
        in_repo_kb.mkdir()
        res_git_warn = run_preflight(sink="local-markdown", local_path=in_repo_kb, cwd=git_repo, global_config_path=missing_global)
        check(
            "3f: local sink inside a Git repo emits warning",
            res_git_warn["ok"] is True
            and res_git_warn["local"]["inside_git_repo"] is True
            and any("git" in w.lower() for w in res_git_warn["warnings"]),
            str(res_git_warn),
        )

        # 3g: Pending-sync scan counts pending feishu assets accurately
        pend_kb = root / "pending-kb"
        (pend_kb / "backend").mkdir(parents=True)
        (pend_kb / "backend" / "idempotency.md").write_text(
            "---\nasset_type: concept\ntarget_sink: feishu\nsync_status: pending\n---\n# Test\n",
            encoding="utf-8",
        )
        (pend_kb / "backend" / "retry.md").write_text(
            "---\nasset_type: concept\ntarget_sink: feishu\nsync_status: synced\n---\n# Test\n",
            encoding="utf-8",
        )
        (pend_kb / "backend" / "local-only.md").write_text(
            "---\nasset_type: concept\ntarget_sink: local-markdown\n---\n# Test\n",
            encoding="utf-8",
        )
        res_pend = run_preflight(sink="local-markdown", local_path=pend_kb, cwd=empty_proj, global_config_path=missing_global)
        check(
            "3g: pending_sync_count accurately detects pending feishu fallback assets",
            res_pend["ok"] is True and res_pend["local"]["pending_sync_count"] == 1,
            str(res_pend),
        )

        # Slice 4: CLI JSON contract, exit codes, and extensible Feishu hook
        # 4a: CLI --json exits 0 and outputs valid JSON on ready local sink
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                rc = main(["--sink", "local-markdown", "--local-path", str(kb_dir), "--cwd", str(empty_proj), "--json"])
            cli_payload = json.loads(buf.getvalue())
        except (SystemExit, json.JSONDecodeError) as exc:
            rc = -1
            cli_payload = {"exc": str(exc), "raw": buf.getvalue()}
        check(
            "4a: CLI --json exits 0 with valid JSON payload on ready local sink",
            rc == 0
            and cli_payload.get("ok") is True
            and cli_payload.get("status") == "ready"
            and cli_payload.get("read_only") is True,
            f"rc={rc}, payload={cli_payload}",
        )

        # 4b: CLI --json exits 1 with config_has_secret on secret config (even when --sink feishu & CLI missing)
        feishu_sec_cfg = root / "feishu-secret.json"
        feishu_sec_cfg.write_text(
            json.dumps({"sink": "feishu", "feishu": {"space_id": "123", "app_secret": "not-allowed"}}),
            encoding="utf-8",
        )
        buf2 = io.StringIO()
        try:
            with redirect_stdout(buf2):
                rc2 = main(
                    [
                        "--sink",
                        "feishu",
                        "--config",
                        str(feishu_sec_cfg),
                        "--lark-bin",
                        "/nonexistent/mock-lark-cli",
                        "--json",
                    ]
                )
            cli_payload2 = json.loads(buf2.getvalue())
        except (SystemExit, json.JSONDecodeError) as exc:
            rc2 = -1
            cli_payload2 = {"exc": str(exc), "raw": buf2.getvalue()}
        check(
            "4b: CLI --json enforces config_has_secret before Feishu CLI inspection (exit 1)",
            rc2 == 1
            and cli_payload2.get("ok") is False
            and cli_payload2.get("status") == "config_has_secret",
            f"rc={rc2}, payload={cli_payload2}",
        )

        # 4c: CLI --sink feishu with clean config and missing --lark-bin returns cli_missing (exit 1)
        feishu_ok_cfg = root / "feishu-clean.json"
        feishu_ok_cfg.write_text(
            json.dumps(
                {
                    "sink": "feishu",
                    "local_path": str(pend_kb),
                    "feishu": {"space_id": "71234567890", "parent_node_token": "wikcnCleanNode123"},
                }
            ),
            encoding="utf-8",
        )
        buf3 = io.StringIO()
        try:
            with redirect_stdout(buf3):
                rc3 = main(
                    [
                        "--sink",
                        "feishu",
                        "--config",
                        str(feishu_ok_cfg),
                        "--lark-bin",
                        "/nonexistent/mock-lark-cli",
                        "--json",
                    ]
                )
            cli_payload3 = json.loads(buf3.getvalue())
        except (SystemExit, json.JSONDecodeError) as exc:
            rc3 = -1
            cli_payload3 = {"exc": str(exc), "raw": buf3.getvalue()}
        check(
            "4c: CLI --sink feishu with nonexistent --lark-bin returns cli_missing and surfaces pending_sync_count",
            rc3 == 1
            and cli_payload3.get("ok") is False
            and cli_payload3.get("status") == "cli_missing"
            and cli_payload3.get("feishu", {}).get("cli_found") is False
            and cli_payload3.get("local", {}).get("pending_sync_count") == 1,
            f"rc={rc3}, payload={cli_payload3}",
        )

    print(f"\nSelf-test summary: {passed}/{passed + failed} passed")
    return 0 if failed == 0 else 1


def format_human_report(result: Dict[str, Any]) -> str:
    """Format a concise human-readable summary of preflight status."""
    lines: List[str] = [
        f"Sink Preflight: {'PASS' if result['ok'] else 'FAIL'} "
        f"(status={result['status']}, sink={result['sink']}, read_only={result['read_only']})"
    ]
    cfg = result.get("config") or {}
    lines.append(
        f"Config: source={cfg.get('source')} path={cfg.get('path') or '<none>'} "
        f"(global_probed={cfg.get('global_probed')}, sandbox_fallback={cfg.get('sandbox_fallback_used')})"
    )
    local_info = result.get("local")
    if isinstance(local_info, dict):
        lines.append(
            f"Local: path={local_info.get('path')} exists={local_info.get('exists')} "
            f"writable={local_info.get('writable')} parent_writable={local_info.get('parent_writable')} "
            f"obsidian={local_info.get('is_obsidian_vault')} pending_sync={local_info.get('pending_sync_count')}"
        )
    feishu_info = result.get("feishu")
    if isinstance(feishu_info, dict):
        lines.append(
            f"Feishu: lark_bin={feishu_info.get('lark_bin')} cli_found={feishu_info.get('cli_found')} "
            f"open_sharing={feishu_info.get('open_sharing')}"
        )
    for err in result.get("errors") or []:
        lines.append(f"ERROR: {err}")
    for warn in result.get("warnings") or []:
        lines.append(f"WARN: {warn}")
    if result.get("next_action"):
        lines.append(f"Next: {result['next_action']}")
    return "\n".join(lines)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read-only Sink Preflight utility for zsh-learn (Python 3.9+ stdlib)."
    )
    parser.add_argument(
        "--sink",
        choices=("auto", "local-markdown", "obsidian", "feishu", "feishu-lark-cli"),
        default="auto",
        help="Target sink to inspect (default: auto-resolve from config).",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=None,
        help="Explicit config.json path (overrides default global-then-sandbox probe).",
    )
    parser.add_argument(
        "--cwd",
        type=Path,
        default=None,
        help="Working directory used to check sandbox fallback ./.learn/config.json.",
    )
    parser.add_argument(
        "--local-path",
        type=Path,
        default=None,
        help="Override local Markdown directory or Obsidian vault path to inspect.",
    )
    parser.add_argument(
        "--lark-bin",
        default="lark-cli",
        help="Feishu CLI binary path or command name (default: lark-cli; injectable for offline tests).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON output.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run offline self-test suite.",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test()

    result = run_preflight(
        sink=args.sink,
        config_path=args.config,
        cwd=args.cwd,
        local_path=args.local_path,
        lark_bin=args.lark_bin,
    )
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_human_report(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
