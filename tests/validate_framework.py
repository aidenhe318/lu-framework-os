from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCAL_ONLY = [
    "profile/my-resume.local.md",
    "logs/predictions.local.md",
    "logs/favors.local.md",
]
REQUIRED = [
    "README.md",
    "README_EN.md",
    "AGENTS.md",
    "profile/my-resume.md",
    "01-dossier/person-osint.md",
    "02-engage/fit-and-leverage.md",
    "02-engage/outreach-and-lobbying.md",
    "02-engage/gift-and-favor-ledger.md",
    "03-forecast/history-analogies.md",
    "03-forecast/action-and-policy-forecast.md",
    "03-forecast/sector-landing-map.md",
    "05-zodiac/zodiac-matching.md",
    "04-correction/error-correction.md",
    "logs/predictions.md",
    "logs/favors.md",
]
ROUTED_MODULES = [
    path
    for path in REQUIRED
    if path not in {"README.md", "README_EN.md", "AGENTS.md"}
]

errors = []
for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        errors.append(f"missing: {relative}")

for source in ROOT.rglob("*.md"):
    if ".worktrees" in source.parts:
        continue
    text = source.read_text(encoding="utf-8")
    for target in re.findall(r"(?<!!)\[[^]]+\]\(([^)]+)\)", text):
        clean = target.split("#", 1)[0].split("?", 1)[0]
        if not clean or "://" in clean or clean.startswith("mailto:"):
            continue
        if not (source.parent / clean).resolve().exists():
            errors.append(
                f"broken link: {source.relative_to(ROOT)} -> {target}"
            )

agents_path = ROOT / "AGENTS.md"
if agents_path.is_file():
    agents = agents_path.read_text(encoding="utf-8")
    for module in ROUTED_MODULES:
        if module not in agents:
            errors.append(f"router missing module: {module}")
    for phrase in ("一次回答", "方向一", "方向二"):
        if phrase not in agents:
            errors.append(f"router missing phrase: {phrase}")

readme_path = ROOT / "README.md"
if readme_path.is_file():
    readme = readme_path.read_text(encoding="utf-8")
    if "不需要选择模式" not in readme:
        errors.append("README missing phrase: 不需要选择模式")

def require_terms(relative, terms):
    path = ROOT / relative
    if not path.is_file():
        return
    text = path.read_text(encoding="utf-8")
    for term in terms:
        if term not in text:
            errors.append(f"content missing: {relative} -> {term}")


require_terms("profile/my-resume.md", ("筹码", "边界"))
require_terms(
    "01-dossier/person-osint.md",
    ("身份消歧", "证据等级", "派系", "隐私"),
)
require_terms("02-engage/fit-and-leverage.md", ("痛点", "不适配", "退出"))
require_terms("02-engage/outreach-and-lobbying.md", ("话术", "合规"))
require_terms(
    "02-engage/gift-and-favor-ledger.md",
    ("合规", "现金等价物", "无法确认合规"),
)
require_terms("03-forecast/history-analogies.md", ("支持类比", "冲突类比", "关键差异"))
require_terms(
    "03-forecast/action-and-policy-forecast.md",
    ("基准", "乐观", "悲观", "100%", "失效条件"),
)
require_terms(
    "03-forecast/sector-landing-map.md",
    ("受益链", "承接载体", "资金", "审批", "验证信号"),
)
require_terms(
    "04-correction/error-correction.md",
    ("事实", "传闻", "草台班子", "刻舟求剑", "最强反证", "回写"),
)
require_terms(
    "logs/predictions.md",
    ("预测编号", "概率", "时间窗", "复盘", "互动"),
)

ignore_path = ROOT / ".gitignore"
ignore_rules = (
    ignore_path.read_text(encoding="utf-8").splitlines()
    if ignore_path.is_file()
    else []
)
for relative in LOCAL_ONLY:
    if f"/{relative}" not in ignore_rules:
        errors.append(f"local-only file is not ignored: {relative}")
    tracked = subprocess.run(
        ["git", "ls-files", "--error-unmatch", "--", relative],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if tracked.returncode == 0:
        errors.append(f"local-only file must not be tracked: {relative}")

require_terms("AGENTS.md", LOCAL_ONLY)
require_terms(
    "README.md",
    LOCAL_ONLY + ["仅本机保存", "[English](README_EN.md)"],
)
require_terms(
    "README_EN.md",
    (
        "[中文](README.md)",
        "single entry",
        "dual output",
        "my-resume.local.md",
        "predictions.local.md",
        "favors.local.md",
        "local-only",
    ),
)
require_terms("profile/my-resume.md", ("不要直接填写", "my-resume.local.md"))
require_terms("logs/predictions.md", ("不要直接填写", "predictions.local.md"))
require_terms(
    "05-zodiac/zodiac-matching.md",
    (
        "三合",
        "六合",
        "六冲",
        "六害",
        "相刑",
        "相破",
        "正月初一",
        "立春",
        "民俗参考",
        "不得进入 Macro",
        "出生年份",
    ),
)
require_terms("AGENTS.md", ("zodiac-matching.md", "民俗参考"))
require_terms("README.md", ("05-zodiac/zodiac-matching.md", "生肖匹配"))
require_terms("README_EN.md", ("05-zodiac/zodiac-matching.md", "Chinese zodiac"))
if "/local/" not in ignore_rules:
    errors.append("private research directory is not ignored: /local/")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(REQUIRED)} required files; local Markdown links valid")
