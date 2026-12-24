# `lu-framework-os` Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 建成一个只输入人名即可串行执行履历、结交、预测、纠错并在一次回答中交付 Micro 与 Macro 的 Markdown 决策框架。

**Architecture:** `AGENTS.md` 是唯一总路由，模块文件通过明确的输入、处理步骤和输出契约协作。所有判断共用证据分级与纠错规则，Python 标准库校验器只负责结构和关键规则检查，不参与实际分析。

**Tech Stack:** Markdown、Git、Python 3（仅标准库，用于校验）

## Global Constraints

- 用户永远不需要选择模式或编写提示词。
- 一次有效回答必须同时包含 Micro 和 Macro。
- 固定执行顺序为底牌 → 档案 → Micro → Macro → 纠错 → 双输出 → 复盘条目。
- 事实、传闻、推断和未知必须分层；时效性事实必须检索并注明截至日期。
- 三情景概率合计 100%，预测必须带时间窗、验证信号和失效条件。
- 不虚构用户简历、目标人经历、来源、互动记录或预测结果。
- 人情与送礼内容必须经过合规闸门，不协助行贿、利益输送、隐私侵犯或隐秘操纵。
- 首版不引入应用、数据库、Web 界面或第三方运行时依赖。
- 默认创建并推送至 `aidenhe318/lu-framework-os` 私有仓库。

---

### Task 1: 校验器、总入口与总路由

**Files:**
- Create: `tests/validate_framework.py`
- Create: `README.md`
- Create: `AGENTS.md`

**Interfaces:**
- Consumes: 设计说明中的目录、单入口双输出和异常降级要求。
- Produces: `python tests/validate_framework.py` 校验命令；`AGENTS.md` 中统一的七阶段路由和六段输出契约。

- [ ] **Step 1: 编写失败的结构校验器**

校验器使用 `pathlib` 和 `re`，至少包含以下断言：任务书中的 12 个文件全部存在；`AGENTS.md` 同时包含 `person-osint.md`、三个 Micro 文件、三个 Macro 文件、`error-correction.md` 和 `predictions.md`；总路由包含“一次回答”“方向一”“方向二”；README 包含“不需要选择模式”；所有本地 Markdown 链接目标存在。

核心实现形式：

```python
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "AGENTS.md", "profile/my-resume.md",
    "01-dossier/person-osint.md", "02-engage/fit-and-leverage.md",
    "02-engage/outreach-and-lobbying.md", "02-engage/gift-and-favor-ledger.md",
    "03-forecast/history-analogies.md", "03-forecast/action-and-policy-forecast.md",
    "03-forecast/sector-landing-map.md", "04-correction/error-correction.md",
    "logs/predictions.md",
]
errors = []
for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        errors.append(f"missing: {relative}")

for source in ROOT.rglob("*.md"):
    text = source.read_text(encoding="utf-8")
    for target in re.findall(r"(?<!!)\[[^]]+\]\(([^)]+)\)", text):
        clean = target.split("#", 1)[0].split("?", 1)[0]
        if not clean or "://" in clean or clean.startswith("mailto:"):
            continue
        if not (source.parent / clean).resolve().exists():
            errors.append(f"broken link: {source.relative_to(ROOT)} -> {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(REQUIRED)} required files; local Markdown links valid")
```

随后补充路由关键词和预测契约的内容断言，避免只验证文件存在。

- [ ] **Step 2: 运行校验器并确认失败**

Run: `python tests/validate_framework.py`

Expected: 退出码为 1，输出以 `missing:` 开头的缺失文件清单。

- [ ] **Step 3: 编写 README 与 AGENTS 总路由**

README 必须给出最简用法 `张三，某公司董事长`，说明一次回答的两个方向、快速开始、目录职责、核心公理、证据与合规边界。AGENTS 必须定义：输入解析、同名消歧、七阶段固定路由、资料不足降级、单次六段输出、概率与来源要求、隐私底牌保护、日志写入条件和最终自检。

总路由使用明确的模块顺序：

```text
profile/my-resume.md
→ 01-dossier/person-osint.md
→ 02-engage/fit-and-leverage.md
→ 02-engage/outreach-and-lobbying.md
→ 02-engage/gift-and-favor-ledger.md
→ 03-forecast/history-analogies.md
→ 03-forecast/action-and-policy-forecast.md
→ 03-forecast/sector-landing-map.md
→ 04-correction/error-correction.md
→ 单次双输出
→ logs/predictions.md（仅真实记录）
```

- [ ] **Step 4: 运行校验并记录当前结果**

Run: `python tests/validate_framework.py`

Expected: 仍因其余模块尚未创建而失败，但不得再报告 `README.md`、`AGENTS.md` 或校验器自身问题。

- [ ] **Step 5: 提交**

```bash
git add tests/validate_framework.py README.md AGENTS.md docs/superpowers/plans/2026-12-24-lu-framework-os.md
git commit -m "feat: add single-entry dual-output router"
```

### Task 2: 用户底牌与人物档案

**Files:**
- Create: `profile/my-resume.md`
- Create: `01-dossier/person-osint.md`

**Interfaces:**
- Consumes: 用户原始输入和公开来源。
- Produces: 内部筹码表、披露边界、目标人身份卡、履历时间线、证据表和待核验问题。

- [ ] **Step 1: 增加内容契约断言**

在校验器中断言底牌文件包含“筹码”“边界”，档案规范包含“身份消歧”“证据等级”“派系”和“隐私”。

- [ ] **Step 2: 运行内容断言并确认失败**

Run: `python tests/validate_framework.py`

Expected: 两个目标文件缺失，断言不通过。

- [ ] **Step 3: 编写可填写底牌和 OSINT 规范**

底牌模板包含：职业定位、可验证案例、行业认知、资源类型、可投入时间、可提供价值、不能提供的资源、披露分级、合规边界。所有字段使用说明性提示或空表，不填造经历。

OSINT 规范包含：身份消歧优先级、来源优先级、至少双源核验规则、履历表、职责与实绩拆分、公开讲话编码、用人偏好证据、关系网络与“派系”假设限制、隐私排除项、证据等级 A–D、研究缺口和输出模板。

- [ ] **Step 4: 运行校验**

Run: `python tests/validate_framework.py`

Expected: 底牌与档案相关断言通过，其余模块缺失仍失败。

- [ ] **Step 5: 提交**

```bash
git add tests/validate_framework.py profile/my-resume.md 01-dossier/person-osint.md
git commit -m "feat: add profile and person dossier protocols"
```

### Task 3: Micro 结交与打交道模块

**Files:**
- Create: `02-engage/fit-and-leverage.md`
- Create: `02-engage/outreach-and-lobbying.md`
- Create: `02-engage/gift-and-favor-ledger.md`

**Interfaces:**
- Consumes: 目标人档案、用户底牌和证据缺口。
- Produces: 筹码匹配矩阵、接近路径、可直接使用的话术、合作切口、合规人情账和退出条件。

- [ ] **Step 1: 增加 Micro 契约断言**

断言三个模块分别包含“痛点”“话术”“合规”，总模块包含“不适配”或“退出”，人情模块包含“现金等价物”和“无法确认合规”。

- [ ] **Step 2: 运行断言并确认失败**

Run: `python tests/validate_framework.py`

Expected: 三个 Micro 文件缺失。

- [ ] **Step 3: 实现三个独立模块**

筹码模块输出“对方任务/痛点—证据—我的筹码—可验证案例—第一步—风险—匹配度”矩阵，并禁止把认识某人直接当成可调动资源。

接触模块输出路径排序、30 秒破冰、首次约见、会后跟进、汇报一页纸和异议处理话术；每句话术必须有适用前提，禁止虚假背书和冒充关系。

人情模块先检查制度、法律、利益冲突、时点、对象、价值和留痕，再决定是否发生往来；设置禁止事项、停止条件和非利益化替代表达，提供真实记录字段而非虚构账目。

- [ ] **Step 4: 运行校验**

Run: `python tests/validate_framework.py`

Expected: Micro 契约断言通过，Macro 等模块缺失仍失败。

- [ ] **Step 5: 提交**

```bash
git add tests/validate_framework.py 02-engage/*.md
git commit -m "feat: add compliant engagement playbooks"
```

### Task 4: Macro 动作、政策与行业预测模块

**Files:**
- Create: `03-forecast/history-analogies.md`
- Create: `03-forecast/action-and-policy-forecast.md`
- Create: `03-forecast/sector-landing-map.md`

**Interfaces:**
- Consumes: 经分级的目标人档案和公开证据。
- Produces: 支持与冲突对标、三情景概率预测、行业落地优先级、验证信号和失效条件。

- [ ] **Step 1: 增加 Macro 契约断言**

断言历史模块包含“关键差异”，预测模块同时包含“基准”“乐观”“悲观”“100%”“失效条件”，板块模块包含“受益链”“承接载体”“资金”“审批”“验证信号”。

- [ ] **Step 2: 运行断言并确认失败**

Run: `python tests/validate_framework.py`

Expected: 三个 Macro 文件缺失。

- [ ] **Step 3: 实现三个预测模块**

历史模块要求至少一个支持类比和一个冲突类比，用机制、约束、资源、时间环境拆解，不以人物标签直接推结论。

预测模块给出预测卡格式：可判定命题、基准/乐观/悲观、概率、时间窗、触发因素、先行信号、失效条件、置信度和复盘日期；明确三情景概率合计 100%。

板块模块使用“动作 → 政策工具 → 受益/承压链 → 承接载体 → 资金/审批信号 → 证伪信号”的映射，禁止只列热门行业，不输出收益承诺。

- [ ] **Step 4: 运行校验**

Run: `python tests/validate_framework.py`

Expected: Macro 契约断言通过，纠错和日志缺失仍失败。

- [ ] **Step 5: 提交**

```bash
git add tests/validate_framework.py 03-forecast/*.md
git commit -m "feat: add scenario and sector forecasting protocols"
```

### Task 5: 全局纠错、日志与最终验收

**Files:**
- Create: `04-correction/error-correction.md`
- Create: `logs/predictions.md`

**Interfaces:**
- Consumes: Micro 与 Macro 的完整草案及证据表。
- Produces: 回写后的双输出结论、最强反证、可追加的预测日志和互动复盘模板。

- [ ] **Step 1: 增加最终契约断言**

断言纠错文件包含“事实”“传闻”“草台班子”“刻舟求剑”“最强反证”“回写”；日志包含“预测编号”“概率”“时间窗”“复盘”“互动”。

- [ ] **Step 2: 运行断言并确认失败**

Run: `python tests/validate_framework.py`

Expected: 纠错和日志文件缺失。

- [ ] **Step 3: 编写纠错和空白日志**

纠错模块必须输出“原结论—问题—证据—修正—对 Micro/Macro 的影响”，并规定重大反证出现时降低概率、撤回建议或停止行动。日志只保留字段说明和空白模板，不生成虚构条目。

- [ ] **Step 4: 执行全量校验和 dry-run**

Run: `python tests/validate_framework.py`

Expected: 退出码 0，输出 `OK:`，无缺失文件和断链。

Dry-run 使用明确标注的虚拟人物“林某，某智能制造公司董事长”，只检查路由能否生成六段双输出；不得编造真实履历或来源，不得写入 `logs/predictions.md`。

- [ ] **Step 5: 检查仓库状态并提交**

Run: `git diff --check` 与 `git status --short`

Expected: `git diff --check` 无输出；状态仅显示本任务文件。

```bash
git add tests/validate_framework.py 04-correction/error-correction.md logs/predictions.md
git commit -m "feat: add correction loop and review logs"
```

### Task 6: GitHub 发布与远端核验

**Files:**
- Modify: 无；仅发布已提交文件。

**Interfaces:**
- Consumes: 本地 `main` 分支和 GitHub 账号 `aidenhe318`。
- Produces: 私有远端仓库及与本地一致的默认分支。

- [ ] **Step 1: 核验 GitHub 身份与仓库状态**

Run: `gh auth status` 和 `gh repo view aidenhe318/lu-framework-os --json name,visibility,url`

Expected: 已认证为有权访问该账号的用户；若仓库不存在，仅进入创建步骤。

- [ ] **Step 2: 创建私有仓库或连接已有仓库**

不存在时运行：

```bash
gh repo create aidenhe318/lu-framework-os --private --source . --remote origin --push
```

存在时先读取远端文件和分支，确认不会覆盖已有内容，再设置 `origin` 并推送。若远端已有非本任务提交，停止自动推送并报告冲突。

- [ ] **Step 3: 核验远端**

Run: `gh repo view aidenhe318/lu-framework-os --json name,visibility,url,defaultBranchRef` 与 `git status --short --branch`

Expected: 可见性为 `PRIVATE`，默认分支为 `main`，本地工作区干净且与 `origin/main` 对齐。
