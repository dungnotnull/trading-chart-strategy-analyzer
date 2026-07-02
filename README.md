# Trading Chart / Strategy Analyzer (risk, R:R, discipline)

> A research-first trading-strategy analysis skill that evaluates setups against world-renowned frameworks and produces prioritized improvement roadmaps.

[![Phase: Complete](https://img.shields.io/badge/Phase-Complete-brightgreen)](https://github.com/yourusername/trading-chart-strategy-analyzer)
[![Status: Production Ready](https://img.shields.io/badge/Status-Production%20Ready-blue)](https://github.com/yourusername/trading-chart-strategy-analyzer)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

## Overview

`trading-chart-strategy-analyzer` is a Claude Skill that turns Claude into **a risk-first trading-strategy analyst**. It evaluates trading setups and money management practices using established academic and professional frameworks—never as a signal-seller or financial advisor.

**What it does:**
- Analyze trading setups across 5 dimensions (setup structure, R:R, position sizing, discipline, bias)
- Score 0-100 using citable frameworks (Kelly criterion, Prospect Theory, Dow Theory, Van Tharp)
- Produce prioritized improvement roadmaps (effort × impact)
- Flag unsafe practices with responsible-trading resources

**What it doesn't do:**
- Provide buy/sell recommendations
- Guarantee outcomes or returns
- Replace professional financial advice
- Suggest specific live trading actions

## Problem It Solves

Retail traders evaluate setups emotionally and under-manage risk. They need:
- **Objective feedback** on technical structure and money management
- **Framework-based analysis** instead of ad-hoc opinion
- **Prioritized guidance** on what to improve first
- **Explicit no-advice framing** with responsible-trading resources

This skill fills that gap with a research-first harness, quality gates, and a self-improving knowledge base.

## Installation

### Prerequisites
- Claude Code or Claude CLI
- Python 3.8+ (for knowledge updater)

### Install the Skill

```bash
# Clone the repository
git clone https://github.com/yourusername/trading-chart-strategy-analyzer.git
cd trading-chart-strategy-analyzer

# The skill is ready to use
# Claude will auto-discover it from this directory
```

### Knowledge Updater (Optional)

For automatic knowledge base updates:

```bash
# Install dependencies (Python stdlib only - no external packages required)
python --version  # Requires Python 3.8+

# Run a dry run to test
python tools/knowledge_updater.py --dry-run

# Run weekly to update knowledge base
python tools/knowledge_updater.py --append
```

## Quick Start

### Basic Usage

Invoke the skill with a trading setup description:

```
@trading-chart-strategy-analyzer

I'm looking at AAPL daily chart. It broke above resistance at $195 with strong volume.
Entry at $196, stop at $193 (just below broken resistance), target at $204.
Account is $10,000. I'm risking $300 on this trade (3%).
What do you think of this setup?
```

### What to Expect

The skill will:

1. **Intake** — Gather any missing required information
2. **Gate** — Run safety/compliance checks (may warn or block)
3. **Research** — Search for authoritative evidence (or use knowledge base)
4. **Score** — Evaluate across 5 dimensions (0-100 each)
5. **Roadmap** — Generate prioritized improvements
6. **Review** — Challenge its own analysis (devil's advocate)
7. **Report** — Present comprehensive artifact with all sections

### Example Output

```markdown
# Trading Strategy Analysis Report

## Summary
**Subject:** AAPL daily chart - Breakout setup
**Composite Score:** 72/100
**Confidence:** Medium

## Scorecard
| Dimension | Score | Weight | Framework |
|-----------|-------|--------|-----------|
| Setup structure | 78 | 0.20 | Technical structure (support/resistance, trend, volume) |
| Risk:Reward | 75 | 0.20 | Risk:Reward & expectancy math |
| Position sizing | 85 | 0.25 | Risk-of-ruin & position sizing (Kelly, fixed-fractional) |
| Discipline/Process | 65 | 0.20 | Trading-plan discipline (Van Tharp) |
| Bias exposure | 70 | 0.15 | Behavioral-finance bias taxonomy |

## Improvement Roadmap
1. Set up trading journal (Low effort, High impact)
2. Implement pre-trade checklist (Low effort, High impact)
3. Review trades within 24 hours (Low effort, Medium impact)

[... detailed analysis, assumptions, limitations, sources ...]
```

## Architecture

### Harness Flow

```
USER REQUEST
    |
    v
[1] SUB-PROFILE-INTAKE  → Gather required inputs
    |
    v
[2] SUB-RISK-SCREENER  → HARD GATE (may warn or block)
    |
    v (if gate passes)
[3] RESEARCH EVIDENCE  → WebSearch/WebFetch OR knowledge base
    |
    v
[4] SUB-SCORING-ENGINE → Score 5 dimensions (0-100)
    |
    v
[5] SUB-IMPROVEMENT-ROADMAP → Prioritized recommendations
    |
    v
[6] DEVIL'S-ADVOCATE → Challenge own outputs
    |
    v
[7] FINAL ARTIFACT → Comprehensive report
```

### Sub-Skills

| Sub-Skill | Purpose | Key Features |
|-----------|---------|--------------|
| `sub-profile-intake` | Structured intake | Field validation, framework mappings, inference |
| `sub-risk-screener` | Hard gate | Blocking conditions, referrals, disclaimers |
| `sub-scoring-engine` | Multi-dimensional scoring | 5 dimensions, framework citations, composite calculation |
| `sub-improvement-roadmap` | Prioritized recommendations | Priority scoring, effort/impact matrix |

### Scoring Dimensions

1. **Setup Structure (0-100)**
   - Framework: Technical structure (support/resistance, trend, volume) + Dow Theory
   - Evaluates: Trend identification, key levels, volume confirmation, timeframe alignment

2. **Risk:Reward (0-100)**
   - Framework: Risk:Reward & expectancy math
   - Evaluates: R:R ratio, target realism, positive expectancy

3. **Position Sizing (0-100)**
   - Framework: Risk-of-ruin & position sizing (Kelly, fixed-fractional)
   - Evaluates: Risk percentage, systematic sizing, survival probability

4. **Discipline/Process (0-100)**
   - Framework: Trading-plan & journaling discipline (Van Tharp)
   - Evaluates: Plan completeness, systematic rules, journaling, performance tracking

5. **Bias Exposure (0-100)**
   - Framework: Behavioral-finance bias taxonomy (Kahneman & Tversky)
   - Evaluates: Loss aversion, FOMO, overconfidence, revenge trading, confirmation bias

## Frameworks Used

This skill grounds every judgment in citable frameworks:

| Framework | Source | Application |
|-----------|--------|-------------|
| Kelly Criterion | Kelly, 1956 | Optimal position sizing |
| Fixed-Fractional Position Sizing | Vince, 1990 | Risk management guidelines |
| Prospect Theory | Kahneman & Tversky, 1979 | Behavioral bias identification |
| Risk-of-Ruin Formulas | Various gambling/trading literature | Survival probability |
| Dow Theory | Dow, 1900s | Technical analysis foundation |
| Trading-Plan Discipline | Van Tharp, 1998-2008 | Systematic trading approach |

All frameworks are cited in outputs with specific references.

## Knowledge Base

The `SECOND-KNOWLEDGE-BRAIN.md` file is a living knowledge base that:

- Contains foundational research from behavioral finance, position sizing, technical analysis, and backtesting validity
- Grows weekly via `tools/knowledge_updater.py` (arXiv, Semantic Scholar APIs)
- Provides fallback evidence when WebSearch/WebFetch unavailable
- Maintains evidence tier hierarchy (systematic review > blog)

## Safety Features

### Hard Gate

The `sub-risk-screener` runs BEFORE any analysis and may:

**BLOCK (stop immediately):**
- Position size > 20% of account
- No stop loss on leveraged instruments
- Revenge trading patterns
- Gambling addiction indicators

**REFER (continue with warnings):**
- Position size > 10% of account
- No systematic approach
- Unrealistic expectations

**PASS (proceed):**
- Emit standard not-financial-advice disclaimer

### Responsible Trading Resources

The skill surfaces appropriate resources when concerns detected:
- Position sizing education
- Trading psychology materials (Douglas, Tharp)
- Responsible trading support (Gamblers Anonymous)
- Professional guidance (CFA Institute, NAPFA)

## Testing

### Test Scenarios

Five complete scenarios with concrete inputs and expected outputs:

| Scenario | Input | Expected Behavior |
|----------|-------|-------------------|
| 1. Chart setup review | Breakout trade | Pass gate, score 70-85, roadmap items |
| 2. Over-leverage red flag | 40% account risk | Refer/block, position sizing ≤ 20 |
| 3. No-stop strategy | No stop loss | Refer/block, survival math warning |
| 4. Backtest too good | 90% win rate claim | Pass with overfitting warnings |
| 5. Revenge trading | Chasing losses | Block, behavioral health resources |

Run tests by invoking the skill with each scenario's concrete input and verifying expected outputs.

### Regression Checklist

After any edit, verify:
- [ ] Hard gate fires/blocks correctly
- [ ] All 5 scorecard dimensions present
- [ ] Each score cites a framework
- [ ] Roadmap items have effort + impact + rationale
- [ ] Graceful degradation when search unavailable
- [ ] Sources section lists every citation

## Integration

### Finance Cluster

This skill is part of the Finance, Investment & Insurance cluster and shares sub-skills with:

- `portfolio-rebalancing-analyzer` — Portfolio allocation and rebalancing
- `investment-thesis-evaluator` — Investment research validation
- `risk-assessment-calculator` — Financial risk exposure
- `retirement-planning-validator` — Retirement strategy analysis

Shared components ensure consistency across financial decision analysis tools.

See `docs/CROSS-SKILL-INTEGRATION.md` for details.

## Contributing

Contributions are welcome! Areas for contribution:

1. **Additional frameworks** — Submit citable frameworks with clear rationale
2. **Knowledge base enrichment** — Add foundational papers to SECOND-KNOWLEDGE-BRAIN.md
3. **Test scenarios** — Add edge cases and regression tests
4. **Documentation** — Improve clarity and completeness
5. **API integrations** — Add more authoritative sources to knowledge_updater.py

### Development Guidelines

- All code must be production-grade (no dummy or comment implementations)
- Framework citations must be accurate and specific
- Quality gates must all pass before output
- Safety features (gate, disclaimers) must be preserved
- Tests must be added for new features

## Documentation

- `PROJECT-detail.md` — Complete technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Phase completion tracking
- `CLAUDE.md` — Quick reference for skill usage
- `docs/CROSS-SKILL-INTEGRATION.md` — Cluster integration guide
- `SECOND-KNOWLEDGE-BRAIN.md` — Living knowledge base
- `tests/test-scenarios.md` — Validation scenarios

## License

MIT License — See LICENSE file for details.

## Disclaimer

**IMPORTANT:** This skill provides analysis for educational and research purposes only. It is NOT financial advice, investment advice, or a recommendation to buy or sell any security.

Trading involves substantial risk of loss and is not suitable for all investors. Consult a qualified financial advisor before making trading decisions.

Past performance does not guarantee future results. The scores and recommendations provided are based on the information supplied and may not reflect all relevant factors for your situation.

## Acknowledgments

Frameworks and research cited in this skill are the work of the original authors and researchers. This skill applies established knowledge from:

- J.L. Kelly (Kelly Criterion)
- Ralph Vince (Fixed-Fractional Position Sizing)
- Daniel Kahneman & Amos Tversky (Prospect Theory)
- Van Tharp (Trading Psychology and Discipline)
- Charles Dow (Dow Theory)
- And many others cited throughout the knowledge base

## Contact

For questions, issues, or contributions:
- GitHub Issues: https://github.com/yourusername/trading-chart-strategy-analyzer/issues
- Discussions: https://github.com/yourusername/trading-chart-strategy-analyzer/discussions

---

**Status:** Production Ready | **Version:** 1.0 | **Last Updated:** 2026-07-02
