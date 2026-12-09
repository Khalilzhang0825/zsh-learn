#!/usr/bin/env python3
"""Zero-dependency Seam 2B Read-Only Sink Preflight utility (Python 3.9+ stdlib).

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
import subprocess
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


LARK_CMD_TIMEOUT_SECONDS = 15


def _run_lark_readonly(
    resolved_bin: str,
    args: List[str],
    timeout: int = LARK_CMD_TIMEOUT_SECONDS,
) -> Dict[str, Any]:
    """Run a single read-only lark-cli command with notifier noise suppressed."""
    env = os.environ.copy()
    env["LARKSUITE_CLI_NO_UPDATE_NOTIFIER"] = "1"
    env["LARKSUITE_CLI_NO_SKILLS_NOTIFIER"] = "1"
    try:
        proc = subprocess.run(
            [resolved_bin, *args],
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": (exc.stdout or "") if isinstance(exc.stdout, str) else "",
            "stderr": f"command timed out after {timeout}s",
            "payload": None,
            "parse_error": None,
            "timed_out": True,
        }
    except OSError as exc:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": str(exc),
            "payload": None,
            "parse_error": None,
            "timed_out": False,
        }

    stdout = proc.stdout or ""
    stderr = proc.stderr or ""
    payload: Optional[Dict[str, Any]] = None
    parse_error: Optional[str] = None
    stripped = stdout.strip()
    if stripped:
        try:
            parsed = json.loads(stripped)
            if isinstance(parsed, dict):
                payload = parsed
            else:
                parse_error = "lark-cli output JSON was not an object"
        except json.JSONDecodeError as exc:
            parse_error = f"non-JSON stdout from lark-cli: {exc}"
    else:
        parse_error = "empty stdout from lark-cli"

    # Contract: check payload["ok"] is True (never rely on code == 0 alone)
    is_ok = (
        proc.returncode == 0
        and payload is not None
        and payload.get("ok") is True
    )
    return {
        "ok": is_ok,
        "returncode": proc.returncode,
        "stdout": stdout,
        "stderr": stderr,
        "payload": payload,
        "parse_error": parse_error,
        "timed_out": False,
    }


def _normalize_space_entry(raw: Dict[str, Any], source: str) -> Dict[str, Any]:
    space_id = str(raw.get("space_id") or ("my_library" if source == "my_library" else "")).strip()
    name = str(raw.get("name") or ("My Library" if source == "my_library" else space_id)).strip()
    raw_open = raw.get("open_sharing")
    if isinstance(raw_open, str) and raw_open.strip():
        open_sharing = raw_open.strip().lower()
    else:
        open_sharing = "unknown"
    return {
        "space_id": space_id,
        "name": name,
        "open_sharing": open_sharing,
        "source": source,
    }


def _extract_spaces_from_list(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
    data = payload.get("data")
    raw_items: Any = None
    if isinstance(data, dict):
        raw_items = data.get("items")
        if raw_items is None:
            raw_items = data.get("spaces")
    elif isinstance(data, list):
        raw_items = data
    if not isinstance(raw_items, list):
        return []
    return [
        _normalize_space_entry(item, "space_list")
        for item in raw_items
        if isinstance(item, dict)
    ]


def _extract_my_library(payload: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    data = payload.get("data")
    if not isinstance(data, dict):
        return None
    space_obj = data.get("space") if isinstance(data.get("space"), dict) else data
    if not isinstance(space_obj, dict):
        return None
    if not space_obj.get("space_id") and not space_obj.get("name") and "open_sharing" not in space_obj:
        return None
    return _normalize_space_entry(space_obj, "my_library")


def _compute_feishu_visibility(
    spaces: List[Dict[str, Any]],
    my_library: Optional[Dict[str, Any]],
    configured_space_id: Optional[str],
) -> Tuple[Optional[str], str, List[str], bool, List[str]]:
    def _format_visibility_warning(subject: str, *, is_open: bool, guidance: str) -> str:
        if is_open:
            impact = (
                " (publicly accessible on the internet — both text and curated embedded images "
                "will be publicly visible)"
            )
        else:
            impact = (
                "; treat as potentially public (both text and curated embedded images "
                "may be publicly visible)"
            )
        return f"{subject}{impact}{guidance} ([INV-NO-PUBLIC-LEAK])."

    all_spaces = list(spaces)
    if my_library is not None and not any(
        s.get("space_id") == my_library.get("space_id") for s in all_spaces
    ):
        all_spaces.append(my_library)

    public_spaces = [
        s["space_id"] for s in all_spaces if s.get("open_sharing") == "open" and s.get("space_id")
    ]
    target_space: Optional[Dict[str, Any]] = None
    if configured_space_id:
        for s in all_spaces:
            if s.get("space_id") == configured_space_id:
                target_space = s
                break
        if target_space is None:
            return (
                configured_space_id,
                "unknown",
                public_spaces,
                True,
                [
                    _format_visibility_warning(
                        f"Configured Feishu space_id '{configured_space_id}' was not found in accessible "
                        "spaces and its open_sharing visibility is unknown",
                        is_open=False,
                        guidance=" and verify target space access before any write",
                    )
                ],
            )
    elif len(all_spaces) == 1:
        target_space = all_spaces[0]

    vis_warnings: List[str] = []
    if target_space is not None:
        target_id = target_space.get("space_id")
        open_sharing = target_space.get("open_sharing") or "unknown"
        if open_sharing == "open":
            vis_warnings.append(
                _format_visibility_warning(
                    f"Target Feishu space '{target_space.get('name')}' ({target_id}) has open_sharing='open'",
                    is_open=True,
                    guidance="; confirm no private code, repo names, local paths, or pixel-baked proprietary labels remain before any write",
                )
            )
        elif open_sharing == "unknown":
            vis_warnings.append(
                _format_visibility_warning(
                    f"Target Feishu space '{target_space.get('name')}' ({target_id}) has unknown open_sharing visibility",
                    is_open=False,
                    guidance=" and review carefully in Dry-Run preview",
                )
            )
        return target_id, open_sharing, public_spaces, open_sharing in ("open", "unknown"), vis_warnings

    # No single matched target space: evaluate across discovered spaces
    target_id = configured_space_id or (all_spaces[0]["space_id"] if all_spaces else None)
    if public_spaces:
        open_sharing = "open"
        vis_warnings.append(
            _format_visibility_warning(
                f"Discovered Feishu space(s) {public_spaces} have open_sharing='open'",
                is_open=True,
                guidance="; always verify target visibility and redact private code and image labels before confirming writes",
            )
        )
    elif any(s.get("open_sharing") == "unknown" for s in all_spaces) or not all_spaces:
        open_sharing = "unknown"
        vis_warnings.append(
            _format_visibility_warning(
                "Target Feishu space visibility is unknown",
                is_open=False,
                guidance=" in Dry-Run preview",
            )
        )
    else:
        open_sharing = "closed"

    return target_id, open_sharing, public_spaces, open_sharing in ("open", "unknown"), vis_warnings


BLOCKED_21001_RE = re.compile(r"\b21001\b|blocked_21001", re.IGNORECASE)
NETWORK_ERROR_RE = re.compile(
    r"(?:sandbox_no_network|no\s+such\s+host|temporary\s+failure\s+in\s+name\s+resolution|"
    r"name\s+or\s+service\s+not\s+known|nodename\s+nor\s+servname|could\s+not\s+resolve\s+host|"
    r"network\s+is\s+unreachable|dial\s+tcp|connection\s+refused|connection\s+reset|"
    r"i/o\s+timeout|tls\s+handshake\s+timeout|context\s+deadline\s+exceeded|"
    r"getaddrinfo|failed\s+to\s+connect|timed\s+out)",
    re.IGNORECASE,
)
AUTH_EXPIRED_RE = re.compile(
    r"(?:auth_expired|token[_\s-]*expired|invalid[_\s-]*token|unauthorized|"
    r"not\s+logged\s+in|login\s+required|re-?auth|lark-cli\s+auth\s+login|"
    r"user_access_token|99991663|99991668|99991677|99991679|20005|20003)",
    re.IGNORECASE,
)


def _collect_error_text(cmd_res: Dict[str, Any]) -> str:
    parts: List[str] = []
    payload = cmd_res.get("payload")
    if isinstance(payload, dict):
        parts.append(json.dumps(payload, ensure_ascii=False))
    if cmd_res.get("stderr"):
        parts.append(str(cmd_res["stderr"]))
    if cmd_res.get("stdout") and not payload:
        parts.append(str(cmd_res["stdout"]))
    if cmd_res.get("parse_error"):
        parts.append(str(cmd_res["parse_error"]))
    return " ".join(parts)


def _classify_lark_failure(
    cmd_results: List[Dict[str, Any]],
) -> Tuple[str, str, str]:
    """Map failed read-only lark-cli results to deterministic status, error, and next_action."""
    if any(r.get("timed_out") for r in cmd_results):
        return (
            "sandbox_no_network",
            "Feishu CLI timed out while contacting remote endpoints (offline or restricted network sandbox).",
            "Check network access or fall back to local Markdown with sync_status: pending and flush once online.",
        )
    combined = " | ".join(_collect_error_text(r) for r in cmd_results)
    if BLOCKED_21001_RE.search(combined):
        return (
            "blocked_21001",
            "Feishu API blocked with error 21001 (personal consumer accounts are restricted).",
            "Create a free Feishu Enterprise Tenant, configure your own user-authorized app (--as user), or fall back to local Markdown with sync_status: pending.",
        )
    if NETWORK_ERROR_RE.search(combined):
        return (
            "sandbox_no_network",
            "Feishu CLI could not reach remote API endpoints (offline or restricted network sandbox).",
            "Check network access or fall back to local Markdown with sync_status: pending and flush once online.",
        )
    if AUTH_EXPIRED_RE.search(combined):
        return (
            "auth_expired",
            "Feishu user OAuth session is missing or expired.",
            "Re-authenticate with lark-cli user OAuth (--as user), or fall back to local Markdown with sync_status: pending.",
        )
    return (
        "feishu_error",
        "lark-cli read-only space discovery failed.",
        "Check lark-cli authentication or fall back to local Markdown with sync_status: pending.",
    )


def inspect_feishu_sink(
    cfg_data: Dict[str, Any],
    lark_bin: str = "lark-cli",
) -> Tuple[bool, str, Dict[str, Any], List[str], List[str], str]:
    """On-demand read-only Feishu sink inspection via lark-cli --as user."""
    resolved_bin = shutil.which(lark_bin)
    feishu_cfg = cfg_data.get("feishu") if isinstance(cfg_data.get("feishu"), dict) else {}
    raw_space_id = feishu_cfg.get("space_id")
    if raw_space_id is None or (isinstance(raw_space_id, str) and not raw_space_id.strip()):
        raw_space_id = cfg_data.get("space_id")
    if isinstance(raw_space_id, str) and raw_space_id.strip():
        configured_space_id: Optional[str] = raw_space_id.strip()
    elif isinstance(raw_space_id, int) and not isinstance(raw_space_id, bool):
        configured_space_id = str(raw_space_id)
    else:
        configured_space_id = None
    kb_spec_raw = feishu_cfg.get("kb_spec_path")
    if not (isinstance(kb_spec_raw, str) and kb_spec_raw.strip()):
        kb_spec_raw = cfg_data.get("kb_spec_path")
    kb_spec_exists: Optional[bool] = None
    if isinstance(kb_spec_raw, str) and kb_spec_raw.strip():
        try:
            kb_spec_exists = Path(kb_spec_raw.strip()).expanduser().is_file()
        except OSError:
            kb_spec_exists = False

    feishu_info: Dict[str, Any] = {
        "lark_bin": lark_bin,
        "cli_found": resolved_bin is not None,
        "cli_path": resolved_bin,
        "spaces": [],
        "my_library": None,
        "target_space_id": configured_space_id,
        "open_sharing": None,
        "public_spaces": [],
        "visibility_warning": False,
        "kb_spec_exists": kb_spec_exists,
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

    list_res = _run_lark_readonly(
        resolved_bin,
        ["wiki", "+space-list", "--as", "user", "--page-all", "--format", "json"],
    )
    if list_res.get("timed_out"):
        status, err_msg, next_act = _classify_lark_failure([list_res])
        return (False, status, feishu_info, [err_msg], [], next_act)

    lib_res = _run_lark_readonly(
        resolved_bin,
        ["wiki", "spaces", "get", "--params", '{"space_id":"my_library"}', "--as", "user"],
    )

    spaces = _extract_spaces_from_list(list_res["payload"]) if list_res["ok"] and list_res["payload"] else []
    my_library = _extract_my_library(lib_res["payload"]) if lib_res["ok"] and lib_res["payload"] else None
    feishu_info["spaces"] = spaces
    feishu_info["my_library"] = my_library

    if list_res["ok"] or lib_res["ok"]:
        if not spaces and my_library is None:
            return (
                False,
                "no_spaces",
                feishu_info,
                ["No accessible Feishu Wiki spaces or personal library (my_library) were found."],
                [],
                "Create or join a Feishu Wiki space (or enable personal library), or fall back to local Markdown with sync_status: pending.",
            )
        target_id, open_sharing, public_spaces, vis_warn, vis_warnings = _compute_feishu_visibility(
            spaces, my_library, configured_space_id
        )
        feishu_info["target_space_id"] = target_id
        feishu_info["open_sharing"] = open_sharing
        feishu_info["public_spaces"] = public_spaces
        feishu_info["visibility_warning"] = vis_warn
        return (True, "ready", feishu_info, [], vis_warnings, "")

    status, err_msg, next_act = _classify_lark_failure([list_res, lib_res])
    return (
        False,
        status,
        feishu_info,
        [err_msg],
        [],
        next_act,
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
    """Run offline self-test suite for Seam 2B Sink Preflight."""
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

        # 3d: Non-writable local directory & non-writable parent -> local_not_writable (skip when running as UID 0)
        is_root_uid = hasattr(os, "geteuid") and os.geteuid() == 0
        if not is_root_uid:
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
        # 4a: CLI --json exits 0 and outputs valid JSON on ready local sink (isolated from host ~/.config)
        cli_local_cfg = root / "cli-local-clean.json"
        cli_local_cfg.write_text(
            json.dumps({"sink": "local-markdown", "local_path": str(kb_dir)}),
            encoding="utf-8",
        )
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                rc = main(
                    [
                        "--sink",
                        "local-markdown",
                        "--config",
                        str(cli_local_cfg),
                        "--local-path",
                        str(kb_dir),
                        "--cwd",
                        str(empty_proj),
                        "--json",
                    ]
                )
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

        # Slice 5: Feishu mock-CLI read-only discovery & deterministic status codes
        def write_mock_lark(name: str, body: str) -> Path:
            script_path = root / name
            script_path.write_text(f"#!{sys.executable}\n{body}", encoding="utf-8")
            script_path.chmod(0o755)
            return script_path

        # 5a: Ready with regular space (open_sharing=open) + my_library + notifier suppression + read-only log
        cmd_log = root / "mock-ready.log"
        mock_ready = write_mock_lark(
            "mock-lark-ready",
            f"""
import json, os, sys
if os.environ.get("LARKSUITE_CLI_NO_UPDATE_NOTIFIER") != "1" or os.environ.get("LARKSUITE_CLI_NO_SKILLS_NOTIFIER") != "1":
    print("NOTICE: update available! Please upgrade lark-cli.")
with open({str(cmd_log)!r}, "a", encoding="utf-8") as fh:
    fh.write(json.dumps(sys.argv[1:]) + "\\n")
args = sys.argv[1:]
if args[:2] == ["wiki", "+space-list"] and "--as" in args and "user" in args and "--page-all" in args:
    print(json.dumps({{
        "ok": True,
        "data": {{
            "items": [
                {{"space_id": "71234567890", "name": "Public Engineering KB", "open_sharing": "open"}},
                {{"space_id": "79999999999", "name": "Private Team KB", "open_sharing": "closed"}},
            ]
        }}
    }}))
    sys.exit(0)
if args[:3] == ["wiki", "spaces", "get"] and "--as" in args and "user" in args and any("my_library" in a for a in args):
    print(json.dumps({{
        "ok": True,
        "data": {{
            "space": {{"space_id": "my_library", "name": "My Library", "open_sharing": "closed"}}
        }}
    }}))
    sys.exit(0)
print(json.dumps({{"ok": False, "error": f"unexpected command: {{args}}"}}))
sys.exit(1)
""",
        )
        res_f_ready = run_preflight(
            sink="feishu",
            config_path=feishu_ok_cfg,
            lark_bin=str(mock_ready),
            cwd=empty_proj,
        )
        logged_cmds = (
            [json.loads(line) for line in cmd_log.read_text(encoding="utf-8").splitlines() if line.strip()]
            if cmd_log.exists()
            else []
        )
        check(
            "5a: Feishu ready discovers regular spaces + my_library, suppresses notifiers, surfaces open_sharing=open warning covering text + embedded images, and runs read-only commands",
            res_f_ready["ok"] is True
            and res_f_ready["status"] == "ready"
            and res_f_ready["read_only"] is True
            and res_f_ready["feishu"]["cli_found"] is True
            and len(res_f_ready["feishu"]["spaces"]) == 2
            and res_f_ready["feishu"]["my_library"] is not None
            and res_f_ready["feishu"]["my_library"]["space_id"] == "my_library"
            and res_f_ready["feishu"]["open_sharing"] == "open"
            and res_f_ready["feishu"]["visibility_warning"] is True
            and any(
                ("open_sharing" in w or "public" in w.lower())
                and "text" in w.lower()
                and "embedded images" in w.lower()
                for w in res_f_ready["warnings"]
            )
            and res_f_ready["local"]["pending_sync_count"] == 1
            and len(logged_cmds) == 2
            and all(c[:2] in (["wiki", "+space-list"], ["wiki", "spaces"]) for c in logged_cmds),
            f"res={res_f_ready}, logged={logged_cmds}",
        )

        # 5b(1): Empty +space-list but valid my_library (closed) -> ready with no public warning
        mock_mylib_only = write_mock_lark(
            "mock-lark-mylib-only",
            """
import json, sys
args = sys.argv[1:]
if args[:2] == ["wiki", "+space-list"]:
    print(json.dumps({"ok": True, "data": {"items": []}}))
    sys.exit(0)
if args[:3] == ["wiki", "spaces", "get"]:
    print(json.dumps({"ok": True, "data": {"space": {"space_id": "my_library", "name": "Personal Library", "open_sharing": "closed"}}}))
    sys.exit(0)
sys.exit(1)
""",
        )
        feishu_no_space_cfg = root / "feishu-no-space.json"
        feishu_no_space_cfg.write_text(json.dumps({"sink": "feishu"}), encoding="utf-8")
        res_f_mylib = run_preflight(
            sink="feishu",
            config_path=feishu_no_space_cfg,
            lark_bin=str(mock_mylib_only),
            cwd=empty_proj,
        )
        check(
            "5b(1): empty +space-list still succeeds via personal my_library (closed visibility, no warning)",
            res_f_mylib["ok"] is True
            and res_f_mylib["status"] == "ready"
            and res_f_mylib["feishu"]["spaces"] == []
            and res_f_mylib["feishu"]["my_library"]["space_id"] == "my_library"
            and res_f_mylib["feishu"]["open_sharing"] == "closed"
            and res_f_mylib["feishu"]["visibility_warning"] is False
            and res_f_mylib["warnings"] == [],
            str(res_f_mylib),
        )

        # 5b(2): Missing open_sharing field surfaces unknown visibility warning
        mock_unknown_vis = write_mock_lark(
            "mock-lark-unknown-vis",
            """
import json, sys
args = sys.argv[1:]
if args[:2] == ["wiki", "+space-list"]:
    print(json.dumps({"ok": True, "data": {"items": [{"space_id": "71234567890", "name": "Unlabeled Space"}]}}))
    sys.exit(0)
if args[:3] == ["wiki", "spaces", "get"]:
    print(json.dumps({"ok": False, "error": "not found"}))
    sys.exit(1)
sys.exit(1)
""",
        )
        res_f_unk = run_preflight(
            sink="feishu",
            config_path=feishu_ok_cfg,
            lark_bin=str(mock_unknown_vis),
            cwd=empty_proj,
        )
        check(
            "5b(2): omitted open_sharing surfaces unknown visibility warning covering text + embedded images",
            res_f_unk["ok"] is True
            and res_f_unk["status"] == "ready"
            and res_f_unk["feishu"]["open_sharing"] == "unknown"
            and res_f_unk["feishu"]["visibility_warning"] is True
            and any(
                "unknown" in w.lower()
                and "text" in w.lower()
                and "embedded images" in w.lower()
                for w in res_f_unk["warnings"]
            ),
            str(res_f_unk),
        )

        # 5b(3): Both +space-list empty and my_library unavailable -> no_spaces (not ready)
        mock_no_spaces = write_mock_lark(
            "mock-lark-no-spaces",
            """
import json, sys
args = sys.argv[1:]
if args[:2] == ["wiki", "+space-list"]:
    print(json.dumps({"ok": True, "data": {"items": []}}))
    sys.exit(0)
if args[:3] == ["wiki", "spaces", "get"]:
    print(json.dumps({"ok": False, "code": 131002, "error": "space not found"}))
    sys.exit(1)
sys.exit(1)
""",
        )
        res_f_empty = run_preflight(
            sink="feishu",
            config_path=feishu_no_space_cfg,
            lark_bin=str(mock_no_spaces),
            cwd=empty_proj,
        )
        check(
            "5b(3): zero spaces and unavailable my_library returns ok=False (no_spaces)",
            res_f_empty["ok"] is False and res_f_empty["status"] == "no_spaces",
            str(res_f_empty),
        )

        # 5b(4): Configured space_id not found in accessible spaces MUST report unknown visibility + warning ([INV-NO-PUBLIC-LEAK])
        feishu_unmatched_cfg = root / "feishu-unmatched-space.json"
        feishu_unmatched_cfg.write_text(
            json.dumps({"sink": "feishu", "feishu": {"space_id": "79990001111"}}),
            encoding="utf-8",
        )
        res_f_unmatched = run_preflight(
            sink="feishu",
            config_path=feishu_unmatched_cfg,
            lark_bin=str(mock_mylib_only),
            cwd=empty_proj,
        )
        check(
            "5b(4): unmatched configured space_id returns open_sharing=unknown with warning covering text + embedded images",
            res_f_unmatched["ok"] is True
            and res_f_unmatched["status"] == "ready"
            and res_f_unmatched["feishu"]["target_space_id"] == "79990001111"
            and res_f_unmatched["feishu"]["open_sharing"] == "unknown"
            and res_f_unmatched["feishu"]["visibility_warning"] is True
            and any(
                "79990001111" in w
                and "unknown" in w.lower()
                and "text" in w.lower()
                and "embedded images" in w.lower()
                for w in res_f_unmatched["warnings"]
            ),
            str(res_f_unmatched),
        )

        # 5b(5): Flat top-level integer space_id and kb_spec_path keys are supported
        kb_spec_file = root / "kb-spec.md"
        kb_spec_file.write_text("# KB Spec\n", encoding="utf-8")
        feishu_flat_cfg = root / "feishu-flat.json"
        feishu_flat_cfg.write_text(
            json.dumps(
                {
                    "sink": "feishu",
                    "space_id": 79999999999,
                    "kb_spec_path": str(kb_spec_file),
                }
            ),
            encoding="utf-8",
        )
        res_f_flat = run_preflight(
            sink="feishu",
            config_path=feishu_flat_cfg,
            lark_bin=str(mock_ready),
            cwd=empty_proj,
        )
        check(
            "5b(5): flat top-level integer space_id and kb_spec_path match closed target space & kb_spec_exists",
            res_f_flat["ok"] is True
            and res_f_flat["status"] == "ready"
            and res_f_flat["feishu"]["target_space_id"] == "79999999999"
            and res_f_flat["feishu"]["open_sharing"] == "closed"
            and res_f_flat["feishu"]["visibility_warning"] is False
            and res_f_flat["feishu"]["kb_spec_exists"] is True,
            str(res_f_flat),
        )

        # 5b(6): Unspecified space_id across multiple spaces with an open space warns on text + embedded images
        res_f_multi_open = run_preflight(
            sink="feishu",
            config_path=feishu_no_space_cfg,
            lark_bin=str(mock_ready),
            cwd=empty_proj,
        )
        check(
            "5b(6): multi-space discovery without space_id surfaces public warning covering text + embedded images",
            res_f_multi_open["ok"] is True
            and res_f_multi_open["status"] == "ready"
            and res_f_multi_open["feishu"]["open_sharing"] == "open"
            and res_f_multi_open["feishu"]["visibility_warning"] is True
            and any(
                "open_sharing" in w
                and "text" in w.lower()
                and "embedded images" in w.lower()
                for w in res_f_multi_open["warnings"]
            ),
            str(res_f_multi_open),
        )

        # 5b(7): Unspecified space_id across multiple spaces with unknown visibility warns on text + embedded images
        mock_multi_unknown = write_mock_lark(
            "mock-lark-multi-unknown",
            """
import json, sys
args = sys.argv[1:]
if args[:2] == ["wiki", "+space-list"]:
    print(json.dumps({
        "ok": True,
        "data": {
            "items": [
                {"space_id": "71111111111", "name": "Space A", "open_sharing": "closed"},
                {"space_id": "72222222222", "name": "Space B"},
            ]
        }
    }))
    sys.exit(0)
if args[:3] == ["wiki", "spaces", "get"]:
    print(json.dumps({"ok": False, "error": "not found"}))
    sys.exit(1)
sys.exit(1)
""",
        )
        res_f_multi_unk = run_preflight(
            sink="feishu",
            config_path=feishu_no_space_cfg,
            lark_bin=str(mock_multi_unknown),
            cwd=empty_proj,
        )
        check(
            "5b(7): multi-space discovery without space_id surfaces unknown warning covering text + embedded images",
            res_f_multi_unk["ok"] is True
            and res_f_multi_unk["status"] == "ready"
            and res_f_multi_unk["feishu"]["open_sharing"] == "unknown"
            and res_f_multi_unk["feishu"]["visibility_warning"] is True
            and any(
                "unknown" in w.lower()
                and "text" in w.lower()
                and "embedded images" in w.lower()
                for w in res_f_multi_unk["warnings"]
            ),
            str(res_f_multi_unk),
        )

        # 5b(8): Seam 2B naming contract (no stale Seam 3B references)
        check(
            "5b(8): module and parser metadata identify Seam 2B (not stale Seam 3B)",
            "Seam 2B" in (__doc__ or "")
            and "Seam 3B" not in (__doc__ or "")
            and "Seam 2B" in (build_arg_parser().description or ""),
            f"doc={__doc__!r}, desc={build_arg_parser().description!r}",
        )

        # 5c: auth_expired (even when exit 0 and code == 0, ok: false MUST fail with auth_expired)
        mock_auth_exp = write_mock_lark(
            "mock-lark-auth-expired",
            """
import json, sys
print(json.dumps({
    "ok": False,
    "code": 0,
    "error": {"code": 99991663, "type": "auth_expired", "message": "user_access_token expired; run lark-cli auth login"}
}))
sys.exit(0)
""",
        )
        res_f_auth = run_preflight(
            sink="feishu",
            config_path=feishu_ok_cfg,
            lark_bin=str(mock_auth_exp),
            cwd=empty_proj,
        )
        check(
            "5c: ok=false with auth error returns auth_expired (never fooled by code==0)",
            res_f_auth["ok"] is False
            and res_f_auth["status"] == "auth_expired"
            and res_f_auth["feishu"]["cli_found"] is True,
            str(res_f_auth),
        )

        # 5d: blocked_21001 (personal account / non-enterprise tenant block takes priority over generic auth)
        mock_21001 = write_mock_lark(
            "mock-lark-21001",
            """
import json, sys
print(json.dumps({
    "ok": False,
    "error": {"code": 21001, "message": "unauthorized: personal account blocked (21001); enterprise tenant required"}
}))
sys.exit(1)
""",
        )
        res_f_21001 = run_preflight(
            sink="feishu",
            config_path=feishu_ok_cfg,
            lark_bin=str(mock_21001),
            cwd=empty_proj,
        )
        check(
            "5d: Feishu error 21001 maps deterministically to blocked_21001",
            res_f_21001["ok"] is False
            and res_f_21001["status"] == "blocked_21001"
            and "enterprise" in res_f_21001["next_action"].lower(),
            str(res_f_21001),
        )

        # 5e: sandbox_no_network (DNS / dial / unreachable network errors)
        mock_no_net = write_mock_lark(
            "mock-lark-no-network",
            """
import sys
sys.stderr.write("Post https://open.feishu.cn/open-apis/wiki/v2/spaces: dial tcp: lookup open.feishu.cn: no such host\\n")
sys.exit(1)
""",
        )
        res_f_net = run_preflight(
            sink="feishu",
            config_path=feishu_ok_cfg,
            lark_bin=str(mock_no_net),
            cwd=empty_proj,
        )
        check(
            "5e: DNS / dial network failure maps deterministically to sandbox_no_network",
            res_f_net["ok"] is False and res_f_net["status"] == "sandbox_no_network",
            str(res_f_net),
        )

        # 5f: End-to-end CLI --json contract across all 6 deterministic Feishu status codes
        cli_matrix = [
            ("ready", feishu_ok_cfg, str(mock_ready), 0),
            ("cli_missing", feishu_ok_cfg, "/nonexistent/mock-lark-cli", 1),
            ("auth_expired", feishu_ok_cfg, str(mock_auth_exp), 1),
            ("blocked_21001", feishu_ok_cfg, str(mock_21001), 1),
            ("sandbox_no_network", feishu_ok_cfg, str(mock_no_net), 1),
            ("config_has_secret", feishu_sec_cfg, str(mock_ready), 1),
        ]
        for expected_status, cfg_file, bin_path, expected_rc in cli_matrix:
            cbuf = io.StringIO()
            try:
                with redirect_stdout(cbuf):
                    crc = main(
                        [
                            "--sink",
                            "feishu",
                            "--config",
                            str(cfg_file),
                            "--lark-bin",
                            bin_path,
                            "--json",
                        ]
                    )
                cpayload = json.loads(cbuf.getvalue())
            except (SystemExit, json.JSONDecodeError) as exc:
                crc = -1
                cpayload = {"exc": str(exc), "raw": cbuf.getvalue()}
            check(
                f"5f({expected_status}): CLI --sink feishu --json exits {expected_rc} with status={expected_status}",
                crc == expected_rc
                and cpayload.get("status") == expected_status
                and cpayload.get("ok") is (expected_rc == 0)
                and cpayload.get("read_only") is True,
                f"rc={crc}, payload={cpayload}",
            )

    print(f"\nSEAM 2B Self-test summary: {passed}/{passed + failed} passed")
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
            f"spaces={len(feishu_info.get('spaces') or [])} "
            f"my_library={'yes' if feishu_info.get('my_library') else 'no'} "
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
        description="Seam 2B read-only Sink Preflight utility for zsh-learn (Python 3.9+ stdlib)."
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
