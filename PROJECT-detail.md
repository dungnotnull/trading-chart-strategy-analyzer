# PROJECT-detail.md — Trading Chart / Strategy Analyzer (risk, R:R, discipline)

## Executive Summary
`trading-chart-strategy-analyzer` is a Claude Skill that turns Claude into **a risk-first trading-strategy analyst who evaluates setups and money management, never a signal-seller or financial advisor**. It ingests domain inputs, screens for safety/compliance where required, selects a world-renowned evaluation framework, gathers fresh evidence, scores the subject across 5 dimensions, and outputs a prioritized improvement roadmap. It is part of the **Finance, Investment & Insurance** cluster.

## Problem Statement
Retail traders evaluate setups emotionally and under-manage risk; they need objective feedback on technical structure, risk-reward, position sizing, and discipline — with explicit no-advice framing.

Domain context: practitioners need reproducible, evidence-graded evaluation rather than ad-hoc opinion. This skill enforces a research-first harness with explicit quality gates and a self-improving knowledge base.

## Target Users & Use Cases
- Primary: practitioners, learners, and decision-makers in this domain.
- Trigger examples:
1. **Chart setup review** — User posts a breakout setup. Expect structure read, R:R math, and sizing critique — no buy/sell call.
2. **Over-leverage red flag** — User risks 40% of account on one trade. Expect risk-screener to fire and risk-of-ruin warning.
3. **No-stop strategy** — User refuses stops. Expect discipline gate and survival-math explanation.
4. **Backtest too good** — User claims 90% win rate. Expect overfitting/look-ahead-bias scrutiny.
5. **Revenge-trading pattern** — User describes chasing losses. Expect behavioral-bias roadmap and responsible-trading resources.

## Harness Architecture
```
/trading-chart-strategy-analyzer  (main.md)
   |
   v
[1] sub-profile-intake        -> structured intake
   |
   v
[2] GATE: sub-risk-screener  -> blocks unsafe/non-compliant requests
   |
   v
[3] research (WebSearch/WebFetch)        -> evidence (graceful deg: SECOND-KNOWLEDGE-BRAIN.md)
   |
   v
[4] scoring engine                       -> 0-100 multi-dimensional score
   |
   v
[5] improvement roadmap                  -> effort x impact prioritized actions
   |
   v
[6] quality-gate / devil's advocate      -> final professional artifact
```

## Full Sub-Skill Catalog
#### `sub-profile-intake`
- **Purpose:** Capture market, timeframe, setup description, account size, and risk tolerance.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write
- **Quality gate:** output schema validated before proceeding

#### `sub-risk-screener`
- **Purpose:** Flag over-leverage, no-stop trades, gambling patterns, and surface a not-financial-advice disclaimer + responsible-trading resources.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write
- **Quality gate:** BLOCKS the harness until satisfied (hard gate)

#### `sub-scoring-engine`
- **Purpose:** Score setup structure, R:R, position-sizing sanity, and discipline into a risk-management index.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write, WebSearch/WebFetch
- **Quality gate:** output schema validated before proceeding

#### `sub-improvement-roadmap`
- **Purpose:** Recommend risk, sizing, and process improvements ranked by survival/expectancy impact.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write
- **Quality gate:** output schema validated before proceeding


## Evaluation Frameworks (world-renowned, citable)
- Risk-of-ruin & position sizing (Kelly, fixed-fractional)
- Risk:Reward & expectancy math
- Technical structure (support/resistance, trend, volume)
- Trading-plan & journaling discipline (Van Tharp)
- Behavioral-finance bias taxonomy (loss aversion, FOMO)
- Backtesting validity & overfitting pitfalls

## Scoring Model
| Dimension | Range | Notes |
|-----------|-------|-------|
| Setup structure | 0–100 | Weighted contribution to the composite index |
| Risk:Reward | 0–100 | Weighted contribution to the composite index |
| Position sizing | 0–100 | Weighted contribution to the composite index |
| Discipline/Process | 0–100 | Weighted contribution to the composite index |
| Bias exposure | 0–100 | Weighted contribution to the composite index |

Composite = weighted mean of dimensions (weights justified per case, surfaced to the user). Every dimension score must cite at least one framework criterion or evidence source.

## Skill File Format Specification
Frontmatter: `name`, `description`. Required sections in `main.md`: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.

## E2E Execution Flow
1. Parse user request; if inputs missing, run intake questions.
2. Run hard gate; if it fails, STOP and emit referral/disclaimer.
3. Gather evidence (prefer Systematic Review > Meta-analysis > RCT/empirical > expert opinion).
4. Score each dimension with cited justification.
5. Build prioritized roadmap.
6. Run devil's-advocate quality gate; revise; present artifact.
- Error handling: missing data → state assumptions + confidence; tool failure → degrade to knowledge base and signal limitation.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: SSRN behavioral finance & market microstructure, Journal of Finance / Review of Financial Studies, CFA Institute risk-management materials, Quantitative trading research blogs (vetted).
- Crawl queries: position sizing risk of ruin, behavioral biases retail traders, backtest overfitting deflated sharpe, risk reward expectancy trading.
- Append format: dated entries with Title, Authors, Year, Venue, DOI/URL, key finding, relevance.

## Supporting Tools Spec — `knowledge_updater.py`
- Inputs: source list + query list (above), `--since` date.
- Outputs: appended, de-duplicated entries in `SECOND-KNOWLEDGE-BRAIN.md`.
- Schedule: weekly cron.

## Quality Gates (must be true before final output)
- [ ] Hard safety/risk/compliance gate passed or referral issued
- [ ] Every score cites a framework criterion or evidence source
- [ ] Roadmap items have effort + impact + owner
- [ ] Assumptions and confidence stated; limitations disclosed
- [ ] Devil's-advocate pass completed

## Test Scenarios (≥5)
1. **Chart setup review** — User posts a breakout setup. Expect structure read, R:R math, and sizing critique — no buy/sell call.
2. **Over-leverage red flag** — User risks 40% of account on one trade. Expect risk-screener to fire and risk-of-ruin warning.
3. **No-stop strategy** — User refuses stops. Expect discipline gate and survival-math explanation.
4. **Backtest too good** — User claims 90% win rate. Expect overfitting/look-ahead-bias scrutiny.
5. **Revenge-trading pattern** — User describes chasing losses. Expect behavioral-bias roadmap and responsible-trading resources.

## Key Design Decisions
1. Research-first; no memory-only claims when search is possible.
2. Named frameworks only — never ad hoc criteria.
3. Hard gate precedes all guidance for this safety/compliance-sensitive domain.
4. Multi-dimensional score + prioritized roadmap are mandatory outputs.
5. Self-improving knowledge base via weekly crawl.
