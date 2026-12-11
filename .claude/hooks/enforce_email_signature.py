#!/usr/bin/env python3
"""PreToolUse フック: AI が作るメール（下書き）の署名を固定する。

2026-12-11 片山さん決定。AI が作るメールはすべて、末尾に
email/signature.txt の署名をそのまま付ける。

- 署名が入っていない下書きは作らせない（deny）。
- 「▼HAWK 媒体資料 (Google Slide)」の行やそのリンクが入っていたら作らせない。
- Gmail コネクタの create_draft は includeSignature=true でもよい
  （Gmail 側の署名設定も同じ内容にしてある）。

対象: Gmail コネクタの create_draft / update_draft / reply / send_message と、
Bash での gog / gws による Gmail の下書き作成・更新・送信。
本文を読めない渡し方（$(...) の中身など）は確認できないので止める。
"""
import base64
import html
import json
import os
import re
import shlex
import sys

BANNED = ["媒体資料 (Google Slide)", "媒体資料（Google Slide）", "x.gd/VEXzp"]
ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIG_PATH = os.path.join(ROOT, "email", "signature.txt")


def norm(s):
    s = re.sub(r"(?i)<br\s*/?>|</div>|</p>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", "", s)


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}, ensure_ascii=False))
    sys.exit(0)


def check(text, what):
    for b in BANNED:
        if norm(b) in norm(text):
            deny(f"{what}: 署名に「▼HAWK 媒体資料 (Google Slide)」の行・リンクは絶対に付けない"
                 f"（2026-12-11 片山さん決定）。{SIG_PATH} の署名に差し替えてやり直す。")
    try:
        sig_lines = [l for l in open(SIG_PATH, encoding="utf-8").read().splitlines() if l.strip()]
    except OSError:
        return  # 署名ファイルが無い環境では禁止行のチェックだけ
    n = norm(text)
    missing = [l for l in sig_lines if norm(l) not in n]
    if missing:
        deny(f"{what}: 固定の署名が入っていない（足りない行: {missing[0]} ほか）。"
             f"本文の末尾に {SIG_PATH} の内容を一字一句そのまま付けてやり直す"
             "（2026-12-11 片山さん決定。AI が作るメールはすべてこの署名で固定）。"
             "gog は --body-file で本文ファイルを渡すと確認できる。")


try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
tool = data.get("tool_name", "")
inp = data.get("tool_input") or {}

if tool == "Bash":
    cmd = str(inp.get("command", ""))
    if not re.search(r"\b(gog|gws)\b", cmd) or "gmail" not in cmd:
        sys.exit(0)
    if not re.search(r"drafts?\s+(create|add|new|update|edit|set)\b|gmail\s+(\S+\s+)*send\b|\+send\b|\+reply\b", cmd):
        sys.exit(0)
    if re.search(r"(^|\s)(-n|--dry-run|--help|-h)(\s|$)", cmd):
        sys.exit(0)
    texts = [cmd]
    try:
        tokens = shlex.split(cmd)
    except ValueError:
        tokens = cmd.split()
    tokens += re.findall(r"cat\s+([^\s\"')]+)", cmd)
    cwd = data.get("cwd") or os.getcwd()
    for t in tokens:
        p = t if os.path.isabs(t) else os.path.join(cwd, t)
        if len(t) < 300 and os.path.isfile(p) and os.path.getsize(p) < 2_000_000:
            try:
                texts.append(open(p, encoding="utf-8", errors="replace").read())
            except OSError:
                pass
        for m in re.findall(r"[A-Za-z0-9_\-+/]{200,}={0,2}", t):  # gws の raw (base64)
            try:
                texts.append(base64.urlsafe_b64decode(m + "=" * (-len(m) % 4)).decode("utf-8", "replace"))
            except Exception:
                pass
    check("\n".join(texts), "Gmail の下書き")
    sys.exit(0)

name = tool.rsplit("__", 1)[-1]
if name not in ("create_draft", "update_draft", "reply", "send_message"):
    sys.exit(0)
if "channel_id" in inp or "channel" in inp:  # Slack の send_message は対象外
    sys.exit(0)
body = "\n".join(str(inp.get(k) or "") for k in ("body", "htmlBody", "html_body", "text"))
if not body.strip():
    sys.exit(0)  # 本文を変えない update_draft など
if inp.get("includeSignature") is True:
    for b in BANNED:
        if norm(b) in norm(body):
            check(body, "Gmail の下書き")
    sys.exit(0)
check(body, "Gmail の下書き")
sys.exit(0)
