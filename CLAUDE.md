# CLAUDE.md — Trading Chart / Strategy Analyzer (risk, R:R, discipline) (idea 119)

## Skill Identity
- **Name / slug:** `trading-chart-strategy-analyzer`
- **Tagline:** Trading Chart / Strategy Analyzer (risk, R:R, discipline)
- **Source idea:** #119 (`ideas.md`)
- **Cluster:** Finance, Investment & Insurance (`finance-insurance`)
- **Current phase:** Phase 4 — Testing & Validation (initial build complete)

## Problem This Skill Solves
Retail traders evaluate setups emotionally and under-manage risk; they need objective feedback on technical structure, risk-reward, position sizing, and discipline — with explicit no-advice framing.

This skill becomes **a risk-first trading-strategy analyst who evaluates setups and money management, never a signal-seller or financial advisor**. It is research-first, grounds every score in named world-renowned frameworks, challenges its own assumptions before concluding, and produces a professional artifact: a multi-dimensional score plus a prioritized improvement roadmap.

## Harness Flow Summary
1. **Intake** → `sub-profile-intake` gathers structured inputs.
2. **Gate / framework** → safety/risk/compliance gate runs, then the correct evaluation framework is selected.
3. **Research** → WebSearch/WebFetch enrich evidence from authoritative sources (graceful degradation to SECOND-KNOWLEDGE-BRAIN.md if unavailable).
4. **Scoring** → `sub-scoring-engine` produces a 0–100 multi-dimensional score.
5. **Roadmap** → prioritized improvement plan (effort × impact).
6. **Quality gate** → devil's-advocate review before final output.

**RISK GATE:** `sub-risk-screener` MUST run before scoring; emits a not-advice disclaimer.

## Sub-skills
- `skills/sub-profile-intake.md` — Capture market, timeframe, setup description, account size, and risk tolerance.
- `skills/sub-risk-screener.md` — Flag over-leverage, no-stop trades, gambling patterns, and surface a not-financial-advice disclaimer + responsible-trading resources.
- `skills/sub-scoring-engine.md` — Score setup structure, R:R, position-sizing sanity, and discipline into a risk-management index.
- `skills/sub-improvement-roadmap.md` — Recommend risk, sizing, and process improvements ranked by survival/expectancy impact.

## Tools Required
- `WebSearch`, `WebFetch` — live evidence gathering
- `Read`, `Write` — artifact production
- `Bash`/`python` — run `tools/knowledge_updater.py`

## Knowledge Sources (crawl targets)
- SSRN behavioral finance & market microstructure
- Journal of Finance / Review of Financial Studies
- CFA Institute risk-management materials
- Quantitative trading research blogs (vetted)

## Supporting Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that grows `SECOND-KNOWLEDGE-BRAIN.md` (weekly cron recommended).

## Active Development Tasks
- [x] Scaffold all required deliverables
- [x] Author main harness + 4 sub-skills
- [x] Define scoring dimensions: Setup structure, Risk:Reward, Position sizing, Discipline/Process, Bias exposure
- [ ] Expand SECOND-KNOWLEDGE-BRAIN with first live crawl
- [ ] Add 5+ more regression scenarios

## Related Root Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — living knowledge base
