# lu-framework-os

[中文](README.md) | English

**A single entry, dual output decision framework for people-focused research and action.** Enter a person's name, optionally with an organization or title. An Agent verifies the public record and returns both an engagement plan and a scenario-based forecast in one response.

The repository contains operating protocols and blank templates. It does not need an application, database, or third-party runtime dependency. Real personal information stays on the user's machine in ignored `.local.md` files.

## The Two Outputs

Every valid run includes both directions:

- **Direction 1 — Engagement (Micro):** one linear four-step chain — (1) Position and Ledger (position-driven KPIs, risk exposure, upward path; comparison; emotional warmth vs real leverage), (2) United Front (core ally / persuadable middle / structural rival mapping), (3) Layered Playbook (upward expectation management via options, peer win-loss logic, downward rules and incentives with scripts), and (4) Redundancy, Information Tiering, and Boundaries (channel diversification, disclosure tiers, legal/personal-guarantee limits, gift compliance).
- **Direction 2 — Action, Policy, and Sector Forecasts (Macro):** supporting and conflicting historical analogies, base/upside/downside scenarios, sector transmission maps, observable validation signals, and explicit invalidation conditions.

The two directions share one identity-checked dossier and one evidence hierarchy. They are not independent essays built on different assumptions.

## Minimal Input

```text
Zhang San, Chair of Example Manufacturing
```

An organization or title is optional and is used only for identity disambiguation. **The user never selects a mode or writes a prompt.** If a name is genuinely ambiguous, the Agent asks only for the minimum company, title, or location detail needed to identify the right person.

See [AGENTS.md](AGENTS.md) for the authoritative execution protocol. All modules run in sequence; limited public data lowers confidence but does not eliminate either output.

## Operating Principles

1. **Identify the person before analyzing the person.** Resolve namesakes, role changes, and conflicting dates first.
2. **One dossier, two decisions.** Micro and Macro use the same verified facts and uncertainty labels.
3. **Separate facts, attributed claims, inference, and unknowns.** A plausible story is not evidence.
4. **Position and ledger before attitude.** A person's position drives their KPIs, risk exposure, and upward path. Separate polite words and warmth (emotional value) from what they can actually sign, fund, endorse, or backstop (real leverage).
5. **Make forecasts falsifiable.** Every important forecast needs probabilities, a time window, observable signals, invalidation conditions, and a review date.
6. **Require correction to change the answer.** Strong counterevidence must reduce confidence, revise an action, or withdraw a conclusion.
7. **Minimize disclosure.** The user's profile is used for internal fit analysis; only information necessary for a specific action may be disclosed.
8. **Keep influence lawful and transparent.** No bribery, kickbacks, cash equivalents, concealed benefits, impersonation, false endorsements, or privacy intrusion.
9. **Record reality, not a better-looking history.** Predictions, interactions, outcomes, refusals, and returns are logged without rewriting old records.

## Execution Flow

```text
Local user profile + verified public career and project record
  ↓
Micro Step 1 — Position and ledger: KPIs, risk exposure, upward path, comparison, real leverage vs warmth
  ↓
Micro Step 2 — United front: core ally / persuadable middle / structural rival tiers + relationship map
  ↓
Micro Step 3 — Layered playbook: upward expectation management, peer trade-offs, downward rules, scripts
  ↓
Micro Step 4 — Redundancy, disclosure tiers, legal and gift boundaries (gift module gates)
  ↓
Micro appendix — Chinese zodiac folklore reference (never enters Macro probabilities)
  ↓
Macro (driven by position ledger): Historical analogies → Three scenarios → Sector landing map
  ↓
Global correction and counterevidence rewrite → One response → Local-only review records
```

## Repository Map

| Location | Responsibility |
|---|---|
| [AGENTS.md](AGENTS.md) | Single router for input, sequencing, fallback behavior, and final output |
| [profile/my-resume.md](profile/my-resume.md) | Blank user-profile template: experience, resources, proof, leverage, and disclosure boundaries |
| [01-dossier/person-osint.md](01-dossier/person-osint.md) | Identity, career, outcomes, public statements, networks, and hiring-preference verification |
| [02-engage/fit-and-leverage.md](02-engage/fit-and-leverage.md) | Micro steps 1–2: Position and ledger (KPIs, risk exposure, upward path, comparison, real leverage) and United Front tiers |
| [02-engage/outreach-and-lobbying.md](02-engage/outreach-and-lobbying.md) | Micro steps 3–4: Upward/peer/downward playbooks and scripts, relationship redundancy, information tiers, boundaries |
| [02-engage/gift-and-favor-ledger.md](02-engage/gift-and-favor-ledger.md) | Seven compliance gates for gifts, hospitality, favors, and recordkeeping (used in step 4) |
| [03-forecast/history-analogies.md](03-forecast/history-analogies.md) | Supporting and conflicting analogies, mechanisms, base-rate limits, and key differences |
| [03-forecast/action-and-policy-forecast.md](03-forecast/action-and-policy-forecast.md) | Base, upside, and downside scenarios derived from position-ledger constraints |
| [03-forecast/sector-landing-map.md](03-forecast/sector-landing-map.md) | Beneficiary and pressure chains, implementation carriers, funding, approvals, and disproof |
| [04-correction/error-correction.md](04-correction/error-correction.md) | Rumor checks, execution-capacity checks, analogy correction, and strongest counterevidence |
| [05-zodiac/zodiac-matching.md](05-zodiac/zodiac-matching.md) | Chinese zodiac matching: folk references for triads, harmonies, clashes, and related relationships |
| [logs/predictions.md](logs/predictions.md) | Blank template for prediction calibration and interaction reviews |
| [logs/favors.md](logs/favors.md) | Blank template for hospitality, gifts, approvals, declarations, refusals, and returns |

The operational module documents are currently written in Chinese. File names and contracts are stable, and this English introduction covers the complete workflow and privacy model.

## Local-Only Privacy

Only blank templates belong in the repository. Real information is written to the following local-only files, each explicitly excluded by `.gitignore`:

| Real information | Local-only file | Blank tracked template |
|---|---|---|
| User profile | `profile/my-resume.local.md` | `profile/my-resume.md` |
| Predictions and interactions | `logs/predictions.local.md` | `logs/predictions.md` |
| Gift, hospitality, and favor ledger | `logs/favors.local.md` | `logs/favors.md` |

On first use, copy each tracked template to its corresponding `.local.md` file. Fill only the local copy. This applies whether the repository is public or private: real profiles, predictions, interactions, and favor records are never uploaded to GitHub.

`.gitignore` reduces accidental commits but does not replace review. Before every push, run `git status --ignored` and the validator. Confirm that every `.local.md` file appears as ignored and none appears as tracked or pending.

## Getting Started

1. Copy [the profile template](profile/my-resume.md) to `profile/my-resume.local.md` and fill it only on your machine with accurate, verifiable information. Without it, Macro can still run, but Micro must remain generic.
2. Copy [the prediction template](logs/predictions.md) and [the favor-ledger template](logs/favors.md) to their corresponding `.local.md` files.
3. Give the repository to an Agent that honors `AGENTS.md` and can research current public sources. Time-sensitive roles, policies, statements, and market facts should not rely on model memory alone.
4. Enter a name. The Agent handles the rest without presenting a mode menu.
5. Review evidence, invalidation conditions, and the seven-day action list before acting on a compelling narrative.

## Chinese Zodiac Boundary

The [zodiac module](05-zodiac/zodiac-matching.md) covers triad groups, six harmonies, six clashes, six harms, and punishment and break relationships. A target's zodiac sign must come from reliable birth information or a clearly labeled user-supplied lead. It is never inferred from photographs, rough age impressions, or graduation dates. The result is a cultural-folklore reference within Micro only and never enters Macro.

## Evidence and Conduct Boundaries

- Sparse public information produces explicit unknowns and conditional hypotheses, not fabricated detail.
- Faction, style, intent, and preference claims remain evidence-weighted hypotheses; school, hometown, or prior employment alone does not establish a faction.
- Do not collect or exploit non-public sensitive personal information, impersonate others, invent relationships, or apply concealed pressure.
- Gifts, hospitality, and favors require all seven compliance gates. If compliance cannot be confirmed, do not proceed.
- Sector maps are research hypotheses, not return promises or personalized investment decisions.
- The public repository is for reusable methods and blank templates only. Real private data remains local-only.

## Validation

No third-party packages are required:

```bash
python tests/validate_framework.py
```

The validator checks required files, router coverage, module content contracts, bilingual introductions, local Markdown links, and whether each `.local.md` path is ignored and untracked. It does not replace human review of sources, facts, privacy, compliance, or forecast quality.
