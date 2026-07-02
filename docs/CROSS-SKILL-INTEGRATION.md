# CROSS-SKILL-INTEGRATION.md — Finance, Investment & Insurance Cluster

## Purpose

This document defines how `trading-chart-strategy-analyzer` shares sub-skills with sibling skills in the **Finance, Investment & Insurance** cluster, ensuring consistency and avoiding divergence.

## Cluster Members

The Finance cluster includes skills that analyze financial decisions, risk management, and investment strategies:

1. **trading-chart-strategy-analyzer** (this skill) — Trading setup and money management analysis
2. **portfolio-rebalancing-analyzer** — Portfolio allocation and rebalancing decisions
3. **investment-thesis-evaluator** — Investment research and thesis validation
4. **risk-assessment-calculator** — Financial risk exposure and scenario analysis
5. **retirement-planning-validator** — Retirement strategy and sufficiency analysis

## Shared Sub-Skills

### sub-risk-screener (HARD GATE)

**Purpose:** Detect unsafe financial practices and surface appropriate disclaimers/resources

**Shared by:** All Finance cluster skills

**Configuration per skill:**

| Skill | Blocking Conditions | Referrals | Disclaimer Type |
|-------|---------------------|-----------|-----------------|
| trading-chart-strategy-analyzer | Over-leverage (>20% risk), no-stop, revenge trading, gambling patterns | Gamblers Anonymous, trading psychology | Not financial advice + responsible trading |
| portfolio-rebalancing-analyzer | Concentration >50% single asset, drift >10% from target | Diversification resources, risk management | Investment advisory disclaimer |
| investment-thesis-evaluator | No research cited, Ponzi indicators, unrealistic returns | SEC resources, investment education | Not investment advice disclaimer |
| risk-assessment-calculator | Missing critical risk factors, scenario collapse | Risk management frameworks | General financial guidance disclaimer |
| retirement-planning-validator | Withdrawal rate >6%, no longevity risk considered | Longevity insurance, annuity resources | Retirement planning guidance disclaimer |

**Shared Implementation:**
- Common gate behavior: BLOCK/REFER/PASS
- Common audit trail: list of checked conditions
- Common disclaimer issuance flag
- Common referral resource structure

**Reuse Protocol:**
1. Copy `skills/sub-risk-screener.md` template to new skill
2. Customize blocking_conditions list for domain
3. Customize referrals for domain-specific resources
4. Keep gate behavior (BLOCK/REFER/PASS) identical

### sub-profile-intake

**Purpose:** Capture domain-specific inputs required for analysis

**Shared by:** All Finance cluster skills

**Common fields across cluster:**

| Field | Type | Required? | Description |
|-------|------|-----------|-------------|
| account_size | monetary | Yes | Total capital/investment amount |
| time_horizon | duration | Yes | Investment/holding period |
| risk_tolerance | enum | Yes | Conservative/Moderate/Aggressive |
| market_environment | string | No | Bull/bear/sideways, volatility regime |

**Skill-specific extensions:**

| Skill | Additional Fields |
|-------|-------------------|
| trading-chart-strategy-analyzer | market, timeframe, setup_description, entry_price, stop_price, target_price |
| portfolio-rebalancing-analyzer | current_allocation, target_allocation, drift_threshold, rebalance_frequency |
| investment-thesis-evaluator | asset_class, thesis_description, research_sources, expected_return, time_horizon |
| risk-assessment-calculator | risk_factors, scenarios, correlation_matrix, stress_tests |
| retirement-planning-validator | current_age, retirement_age, annual_expenses, income_sources, withdrawal_rate |

**Reuse Protocol:**
1. Start with common fields (account_size, time_horizon, risk_tolerance)
2. Add skill-specific extensions
3. Validate each field before proceeding
4. Emit structured payload for next stage

### sub-scoring-engine

**Purpose:** Multi-dimensional scoring based on domain frameworks

**Shared by:** All Finance cluster skills

**Common dimensions across cluster:**

| Dimension | trading-chart-strategy-analyzer | portfolio-rebalancing-analyzer | investment-thesis-evaluator | risk-assessment-calculator | retirement-planning-validator |
|-----------|-------------------------------|-------------------------------|----------------------------|----------------------------|------------------------------|
| Risk Management | Position sizing | Diversification | Risk-reward | Risk exposure | Longevity risk |
| Structure Quality | Setup structure | Asset allocation | Thesis quality | Factor quality | Plan completeness |
| Process Discipline | Trading discipline | Rebalancing discipline | Research rigor | Assessment rigor | Withdrawal discipline |
| Bias Exposure | Behavioral biases | Home bias, recency | Confirmation bias | Model risk | Recency bias |
| Evidence Quality | Technical validity | Historical support | Research citations | Data quality | Assumption validity |

**Common scoring protocol:**
- Each dimension: 0-100 numeric score
- Each score requires named framework citation
- Composite: weighted mean (sum of weights = 1.0)
- Weights surfaced to user with justification

**Reuse Protocol:**
1. Define 5 dimensions relevant to domain
2. Map each dimension to named framework(s)
3. Specify weight calculation method
4. Produce structured scorecard output

### sub-improvement-roadmap

**Purpose:** Prioritized improvement recommendations (effort × impact)

**Shared by:** All Finance cluster skills

**Common roadmap structure:**

| Field | Type | Values |
|-------|------|--------|
| action | string | Specific, actionable recommendation |
| effort | enum | low/medium/high |
| impact | enum | low/medium/high |
| priority_score | numeric | impact × (1 - effort_penalty) |
| rationale | string | Ties to dimension gap and framework |
| expected_effect | string | Measurable outcome in domain terms |
| owner | enum | trader/user/system/process |

**Priority calculation:**
```python
effort_penalty = {"low": 0.0, "medium": 0.25, "high": 0.5}
priority_score = impact_weight × (1 - effort_penalty[effort])
# impact_weight: high=1.0, medium=0.6, low=0.3
```

**Reuse Protocol:**
1. Generate recommendations from scorecard gaps
2. Assign effort and impact per domain knowledge
3. Calculate priority_score consistently across cluster
4. Sort by priority_score descending
5. Output top N recommendations (typically 5-10)

## Alignment Standards

### Scoring Scale Alignment

All cluster skills use identical scoring conventions:

| Score Range | Label | Meaning |
|-------------|-------|---------|
| 0-20 | Critical | Immediate action required; unsustainable practice |
| 20-40 | Poor | Major gaps; high risk of negative outcome |
| 40-60 | Fair | Moderate gaps; room for improvement |
| 60-80 | Good | Solid approach; minor optimizations possible |
| 80-100 | Excellent | Best practice; minimal gaps |

### Evidence Tier Hierarchy

All cluster skills cite evidence using this hierarchy:

| Tier | Label | Examples |
|------|-------|----------|
| 6 | systematic_review | Cochrane-style reviews, meta-analyses of primary studies |
| 5 | meta_analysis | Statistical synthesis of multiple studies |
| 4 | rct_empirical | Randomized controlled trials, empirical research |
| 3 | cohort | Observational studies, longitudinal data |
| 2 | expert_opinion | Expert consensus, professional guidelines |
| 1 | blog | Industry blogs, anecdotal evidence |

**Protocol:** Always cite the highest evidence tier available for each claim.

### Framework Citations

All cluster skills ground scores in named frameworks:

**Common frameworks across cluster:**
- Modern Portfolio Theory (diversification, efficient frontier)
- Risk-of-Ruin formulas (survival probability)
- Kelly Criterion (optimal sizing)
- Prospect Theory (behavioral biases)
- Dow Theory (technical analysis foundation)
- Efficient Market Hypothesis (market efficiency)

**Skill-specific frameworks:**
- trading-chart-strategy-analyzer: Van Tharp position sizing, technical analysis patterns
- portfolio-rebalancing-analyzer: Target-date strategies, glide paths
- investment-thesis-evaluator: Value investing principles, factor investing
- risk-assessment-calculator: VaR, stress testing, scenario analysis
- retirement-planning-validator: Safe withdrawal rates, longevity insurance

## Integration Protocol

### Adding a New Skill to Cluster

When adding a new Finance cluster skill:

1. **Copy shared sub-skills:**
   - sub-risk-screener.md (template)
   - sub-profile-intake.md (add common fields + extensions)
   - sub-scoring-engine.md (define 5 dimensions)
   - sub-improvement-roadmap.md (use common structure)

2. **Customize for domain:**
   - Add domain-specific blocking conditions to gate
   - Add domain-specific intake fields
   - Map dimensions to domain frameworks
   - Generate domain-appropriate roadmap items

3. **Align with standards:**
   - Use 0-100 scoring scale consistently
   - Cite evidence using tier hierarchy
   - Name frameworks in citations
   - Calculate priority_score identically

4. **Test cross-skill consistency:**
   - Run regression tests on shared components
   - Verify output schemas validate
   - Check terminology alignment
   - Confirm disclaimers appropriate

### Updating Shared Sub-Skills

When updating a shared sub-skill:

1. **Propagate changes to all skills:**
   - List all cluster skills using the sub-skill
   - Update each skill's version sequentially
   - Test each skill after update

2. **Version control:**
   - Document breaking changes
   - Maintain backward compatibility where possible
   - Update cluster integration document

3. **Quality gate:**
   - All cluster skills must pass regression tests
   - Output schemas must validate
   - Terminology must remain aligned

## Cluster Coordination

### Terminology Alignment

| Term | Definition | Used In |
|------|------------|---------|
| Position sizing | Allocation of capital to single trade | trading-chart-strategy-analyzer, risk-assessment-calculator |
| Risk-reward ratio | Expected gain divided by expected loss | trading-chart-strategy-analyzer, investment-thesis-evaluator |
| Diversification | Spreading capital across uncorrelated assets | portfolio-rebalancing-analyzer, risk-assessment-calculator |
| Drawdown | Peak-to-trough decline in account value | All skills |
| Expectancy | Mathematical expected value per decision | All skills |
| Risk of ruin | Probability of account depletion to threshold | trading-chart-strategy-analyzer, risk-assessment-calculator |

### Cross-References

Skills should reference each other when relevant:

**trading-chart-strategy-analyzer cross-references:**
- "For portfolio-level position sizing, see `portfolio-rebalancing-analyzer`"
- "For systematic risk assessment, see `risk-assessment-calculator`"
- "For investment research validation, see `investment-thesis-evaluator`"

**Incoming references:**
- portfolio-rebalancing-analyzer references trading-chart-strategy-analyzer for single-position sizing
- risk-assessment-calculator references trading-chart-strategy-analyzer for trading-specific risks
- investment-thesis-evaluator references trading-chart-strategy-analyzer for active vs passive decision framework

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-02 | Initial cluster integration document created |

---

**Version:** 1.0
**Last Updated:** 2026-07-02
**Maintainer:** trading-chart-strategy-analyzer (skill 119)
