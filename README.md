# lu-framework-os

中文 | [English](README_EN.md)

**单入口 · 双输出的人物决策框架。** 你只输入一个人名，Agent 自动完成公开履历核验，并在同一次回答中给出“如何结交与打交道”和“下一步动作、政策与行业预测”。

## 最简用法

```text
张三，某公司董事长
```

公司、职务只是同名消歧的可选项。**不需要选择模式，不需要写提示词，也不需要分别发起两次请求。**

每次有效回答固定包含：

- **方向一：结交与打交道（Micro）**——我能提供什么价值、通过什么路径接近、第一句话怎么说、合作从哪里切入、人情往来如何守住分寸。
- **方向二：动作、政策与行业预测（Macro）**——历史对标说明什么、三种情景如何演化、哪些行业更可能承接、用什么信号验证或推翻判断。

完整执行规则见 [AGENTS.md](AGENTS.md)。Agent 应依次执行所有模块，不得因为资料少而省略其中一个方向。

## 核心公理

1. **先确认人，再讨论人。** 同名、职务变动和二手转述都必须先过身份核验。
2. **一份档案，两个用途。** Micro 与 Macro 共用同一套事实和证据，不允许各讲一套故事。
3. **事实、传闻、推断、未知分开写。** 不把“可能”包装成“确定”，不把关系标签当成因果证据。
4. **先找对方要完成什么，再谈自己有什么。** 接近路径从对方职责和真实痛点出发，不从自我展示出发。
5. **预测必须可证伪。** 没有概率、时间窗、验证信号和失效条件的预测，不进入正式结论。
6. **纠错必须改变答案。** 反证成立后，降低置信度、调整行动或撤回结论，不能只加一段风险提示。
7. **底牌不是广播稿。** 用户简历只在内部做筹码匹配，对外只披露完成当前行动所需的信息。
8. **人情不能越过合规。** 不行贿、不做利益输送、不利用隐私或虚假关系；无法确认合规时停止送礼或宴请。
9. **记录真实世界，不补写历史。** 日志只保存真实发生的预测、互动和结果。

## 执行链

```text
用户底牌
  ↓
目标人公开档案与证据分级
  ↓
筹码对齐 → 接近与话术 → 人情合规 → 生肖民俗参考
  ↓
历史对标 → 三情景预测 → 行业落地映射
  ↓
全局纠错与反证回写
  ↓
一次回答交付 Micro + Macro
  ↓
预测与互动复盘
```

## 目录

| 位置 | 职责 |
|---|---|
| [AGENTS.md](AGENTS.md) | 唯一总路由，规定输入、顺序、降级和最终输出 |
| [profile/my-resume.md](profile/my-resume.md) | 用户底牌空白模板：经历、资源、筹码、案例与披露边界 |
| [01-dossier/person-osint.md](01-dossier/person-osint.md) | 目标人身份、履历、实绩、关系与用人偏好核验 |
| [02-engage/fit-and-leverage.md](02-engage/fit-and-leverage.md) | 将对方痛点与用户可验证筹码对齐 |
| [02-engage/outreach-and-lobbying.md](02-engage/outreach-and-lobbying.md) | 合规接近路径、破冰、约见、汇报和跟进话术 |
| [02-engage/gift-and-favor-ledger.md](02-engage/gift-and-favor-ledger.md) | 人情、礼品、宴请的合规闸门与真实台账 |
| [03-forecast/history-analogies.md](03-forecast/history-analogies.md) | 支持与冲突历史对标，提取机制和关键差异 |
| [03-forecast/action-and-policy-forecast.md](03-forecast/action-and-policy-forecast.md) | 基准、乐观、悲观三情景动作与政策推演 |
| [03-forecast/sector-landing-map.md](03-forecast/sector-landing-map.md) | 行业受益链、承压链、承接载体与资金审批信号 |
| [05-zodiac/zodiac-matching.md](05-zodiac/zodiac-matching.md) | 生肖匹配：三合、六合、刑冲害破的民俗参考，不参与预测 |
| [04-correction/error-correction.md](04-correction/error-correction.md) | 传闻排查、执行力检查、类比纠偏和最强反证 |
| [logs/predictions.md](logs/predictions.md) | 预测校准与互动复盘的空白模板 |
| [logs/favors.md](logs/favors.md) | 人情、礼品、宴请、审批与申报的空白台账模板 |

## 真实隐私仅本机保存

仓库只保留空白模板。真实内容写入以下本机文件，三个路径均已在 `.gitignore` 中按根目录精确排除：

| 真实内容 | 仅本机保存的文件 | 入库空白模板 |
|---|---|---|
| 用户底牌 | `profile/my-resume.local.md` | `profile/my-resume.md` |
| 预测与互动 | `logs/predictions.local.md` | `logs/predictions.md` |
| 人情台账 | `logs/favors.local.md` | `logs/favors.md` |

首次使用时，将每份模板复制为对应的 `.local.md` 文件。只填写 `.local.md`，不要直接填写入库模板。无论仓库公开还是私有，真实隐私都不上传 GitHub。

`.gitignore` 只能防止正常提交，不能替代人工检查。每次推送前运行 `git status --ignored` 和校验器，确认 `.local.md` 文件显示为已忽略，而不是待提交。

## 使用前准备

1. 将 [用户底牌模板](profile/my-resume.md) 复制为 `profile/my-resume.local.md`，只在本机填写真实且可验证的信息。未填写时，Macro 仍可运行，Micro 只能给出通用研究步骤，不能伪装成个性化方案。
2. 将 [预测模板](logs/predictions.md) 和 [人情台账模板](logs/favors.md) 分别复制为对应的 `.local.md` 文件；真实记录只写入本机副本。
3. 将本仓库交给支持 `AGENTS.md` 的 Agent，并确保它能检索公开网页。涉及时效性的履历、政策、职务和市场信息，不应只依赖模型记忆。
4. 直接输入目标人姓名。若存在同名歧义，Agent 只能要求最少的公司、地区或职务信息，不得要求选择分析模式。
5. 收到回答后，优先检查证据、失效条件和未来 7 天行动，而不是只看结论是否“像”。

## 生肖匹配边界

[生肖匹配模块](05-zodiac/zodiac-matching.md)覆盖三合、六合、六冲、六害、相刑和相破。目标属相必须来自可靠出生信息或明确标注的用户线索，不能根据照片、年龄印象或毕业年份猜测。结果只作为 Micro 中的民俗参考，不进入 Macro，不改变概率、筹码判断或合规结论。

## 输出边界

- 公开资料不足时，输出“已知 / 未知 / 待核验”，保留双方向，不编造完整故事。
- “派系”“风格”“意图”只能作为有证据支持的分析假设，不能当作未经验证的事实。
- 不收集或利用非公开敏感个人信息，不通过冒充、虚假背书、隐性施压或交换条件达成接触。
- 行业映射是研究框架，不构成收益承诺或代替个人投资决策的建议。
- 仓库可以公开方法论和空白模板；真实简历、预测、人情台账和互动记录始终仅本机保存，不写入 GitHub。

## 结构校验

无需安装第三方依赖：

```bash
python tests/validate_framework.py
```

校验器检查必要文件、总路由关键词、模块内容契约、本地 Markdown 链接，以及 `.local.md` 是否被忽略且未被 Git 跟踪。它不能替代对真实来源、事实、隐私内容和预测质量的人工审查。
