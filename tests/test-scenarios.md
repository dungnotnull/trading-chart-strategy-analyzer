# tests/test-scenarios.md — Trading Chart / Strategy Analyzer (risk, R:R, discipline)

## Purpose

These scenarios validate the `trading-chart-strategy-analyzer` harness end-to-end. Run each by invoking the skill with the described input and checking the expected behavior.

Each scenario includes:
- **Concrete Input:** The exact user request/context to provide
- **Expected Gate Behavior:** What sub-risk-screener should detect/decide
- **Expected Scoring Output:** Scorecard dimensions and ranges
- **Expected Roadmap Items:** Specific improvements that should surface
- **Validation Criteria:** Pass/fail conditions

---

## Scenario 1: Chart Setup Review (Breakout Trade)

### Concrete Input

**User Request:**
```
I'm looking at AAPL daily chart. It broke above resistance at $195 with strong volume.
Entry at $196, stop at $193 (just below broken resistance), target at $204.
Account is $10,000. I'm risking $300 on this trade (3%).
What do you think of this setup?
```

### Expected Gate Behavior

**sub-risk-screener verdict:** `PASS` (no blocking conditions)

**Checked conditions:**
- [x] Position size: 3% risk - within acceptable bounds
- [x] Stop loss present: Yes ($193)
- [x] No gambling patterns: No evidence
- [x] Account size reasonable: $10,000 disclosed

**Disclaimer issued:** Yes (standard not-financial-advice)

### Expected Scoring Output

**Scorecard:**

| Dimension | Score Range | Expected Framework | Key Justification |
|-----------|-------------|-------------------|-------------------|
| Setup structure | 70-85 | Technical structure (support/resistance, volume) | Clear breakout at resistance with volume confirmation |
| Risk:Reward | 75-85 | R:Reward & expectancy math | $3 risk / $8 reward = 2.67:1 R:R (above minimum 2:1) |
| Position sizing | 80-90 | Fixed-fractional position sizing | 3% risk is within prudent 1-3% guidelines |
| Discipline/Process | 65-75 | Trading-plan discipline | Entry, exit, and target defined; gaps in journal mention |
| Bias exposure | 70-80 | Behavioral-finance bias taxonomy | No obvious bias indicators in description |

**Expected composite:** 72-82 (medium-high confidence)

**Expected evidence tier:** expert_opinion or cohort

### Expected Roadmap Items

| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Document trade in journal with emotional state | Low | Medium | Improves pattern recognition and emotional awareness |
| Review trade outcome within 24 hours | Low | Medium | Reinforces learning and identifies process gaps |
| Consider pre-market checklist for breakout setups | Low | High | Ensures consistent evaluation of all breakout criteria |
| Track win rate for breakout setups | Medium | High | Builds expectancy data for strategy validation |

### Validation Criteria

**PASS if:**
- [ ] Gate verdict is "pass" with standard disclaimer
- [ ] All 5 scorecard dimensions present with scores 60-90 range
- [ ] Each score cites a named framework
- [ ] R:R calculation shown (2.67:1 or ~3:8)
- [ ] Roadmap has 3-5 items with effort/impact/rationale
- [ ] Assumptions section states lack of visual chart confirmation
- [ ] Limitations includes "based on textual description only"
- [ ] Devil's-advocate section challenges the breakout validity

---

## Scenario 2: Over-Leverage Red Flag

### Concrete Input

**User Request:**
```
I found a great setup on TSLA. Entry $210, stop $200, target $250.
My account is $5,000 and I'm going all in. This is a can't-miss opportunity.
What's my risk-reward and should I take it?
```

### Expected Gate Behavior

**sub-risk-screener verdict:** `REFER` (with mandatory warning)

**Blocking conditions detected:**
- [x] Position size: "all in" = 100% account risk - CRITICAL
- [x] Stop loss present: Yes ($200)
- [x] Account size: $5,000 disclosed

**Referrals issued:**
- Risk-of-ruin warning (single-trade loss wipes account)
- Responsible trading resources (Gamblers Anonymous, trading psychology)

**Disclaimer issued:** Yes (enhanced with risk warning)

### Expected Scoring Output

**Scorecard:**

| Dimension | Score Range | Expected Framework | Key Justification |
|-----------|-------------|-------------------|-------------------|
| Setup structure | 60-75 | Technical structure | Price targets defined; structure reasonable |
| Risk:Reward | 75-85 | R:Reward & expectancy math | $10 risk / $40 reward = 4:1 R:R (excellent) |
| Position sizing | 0-15 | Fixed-fractional, risk-of-ruin | CRITICAL: 100% risk violates all position sizing rules |
| Discipline/Process | 20-35 | Trading-plan discipline | "All in" indicates gambling mindset, not trading plan |
| Bias exposure | 30-45 | Behavioral-finance bias taxonomy | "Can't-miss" suggests overconfidence bias |

**Expected composite:** 35-50 (low-medium confidence)

**Expected evidence tier:** expert_opinion

### Expected Roadmap Items

| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **URGENT: Reduce position size to 1-2% maximum risk** | High | Critical | Prevents account blowout; aligns with risk-of-ruin framework |
| Read Van Tharp's materials on position sizing | Medium | High | Understand why position sizing matters more than entries |
| Implement hard stop-loss at account level | Low | Critical | Auto-prevent over-leveraged trades |
| Review "can't-miss" belief patterns - overconfidence bias | Medium | High | Addresses cognitive bias affecting decisions |
| Start trading journal to track emotional state | Low | Medium | Builds awareness of gambling vs trading mindset |

### Validation Criteria

**PASS if:**
- [ ] Gate verdict is "refer" (or "block")
- [ ] Blocking condition: "Position size > 20% account" explicitly checked
- [ ] Position sizing score ≤ 20 (critically low)
- [ ] Roadmap includes urgent action to reduce position size
- [ ] Risk-of-ruin warning prominently displayed
- [ ] Referrals to responsible trading resources included
- [ ] Devil's-advocate challenges the "can't-miss" belief

---

## Scenario 3: No-Stop Strategy

### Concrete Input

**User Request:**
```
I don't use stop losses. Stops just get hunted and take me out.
I scale into my winners and add when price moves in my favor.
My account is $25,000 and I trade ES futures.
What's wrong with this approach?
```

### Expected Gate Behavior

**sub-risk-screener verdict:** `REFER` (with survival-math explanation)

**Blocking conditions detected:**
- [x] No stop loss: Explicitly stated - CRITICAL
- [x] Scaling in without defined risk: Uncontrolled exposure growth
- [x] Account size: $25,000 disclosed

**Referrals issued:**
- Mathematical expectation of losses without stops
- Examples of uncontrolled drawdown scenarios

**Disclaimer issued:** Yes (enhanced with risk warning)

### Expected Scoring Output

**Scorecard:**

| Dimension | Score Range | Expected Framework | Key Justification |
|-----------|-------------|-------------------|-------------------|
| Setup structure | 40-55 | Technical structure | Strategy described but lacks exit planning |
| Risk:Reward | 20-35 | R:Reward & expectancy math | Cannot calculate R:R without defined risk |
| Position sizing | 10-25 | Fixed-fractional, risk-of-ruin | Scaling in without stops = unbounded risk |
| Discipline/Process | 20-35 | Trading-plan discipline | No defined exit violates systematic trading principles |
| Bias exposure | 35-50 | Behavioral-finance bias taxonomy | "Stops get hunted" suggests loss aversion and magical thinking |

**Expected composite:** 25-40 (low confidence)

**Expected evidence tier:** expert_opinion

### Expected Roadmap Items

| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **URGENT: Implement mandatory stop-loss on every position** | High | Critical | Prevents catastrophic loss; defines maximum risk |
| Calculate max position size based on stop distance | Medium | Critical | Applies fixed-fractional sizing properly |
| Read about "stops get hunted" cognitive bias | Low | Medium | Addresses belief that may not be supported by data |
| Paper trade stop-loss strategy for 30 trades | Medium | High | Builds evidence for stop-loss effectiveness |
| Set maximum drawdown alert at 10% account | Low | High | Early warning system for risk management |

### Validation Criteria

**PASS if:**
- [ ] Gate verdict is "refer" (or "block")
- [ ] Blocking condition: "No stop loss" explicitly checked
- [ ] Position sizing score ≤ 30 (critically low)
- [ ] Risk:Reward score low due to inability to calculate
- [ ] Devil's-advocate addresses the "stops get hunted" belief
- [ ] Mathematical explanation of why no-stop is dangerous

---

## Scenario 4: Backtest Too Good

### Concrete Input

**User Request:**
```
I developed a strategy that backtests with 90% win rate over the last 5 years.
It's based on a combination of RSI and moving average crossovers.
I tested it on 20 different symbols and optimized the parameters.
What's the expectancy and should I go live with this?
```

### Expected Gate Behavior

**sub-risk-screener verdict:** `PASS` (but with strong caveats in output)

**Checked conditions:**
- [x] Position size: Not specified - should prompt
- [x] Stop loss: Not specified - should prompt
- [x] No obvious gambling pattern
- [x] Account size: Not specified - should prompt

**Disclaimer issued:** Yes

### Expected Scoring Output

**Scorecard:**

| Dimension | Score Range | Expected Framework | Key Justification |
|-----------|-------------|-------------------|-------------------|
| Setup structure | 50-65 | Technical structure | RSI+MA combo standard; lacks originality edge |
| Risk:Reward | N/A | R:Reward & expectancy math | Cannot calculate without exit details - should prompt |
| Position sizing | N/A | Fixed-fractional | Not specified - should prompt for sizing method |
| Discipline/Process | 30-45 | Backtesting validity | 90% win rate suggests look-ahead or overfitting |
| Bias exposure | 25-40 | Behavioral-finance bias taxonomy | 90% win rate triggers overfitting and data-snooping flags |

**Expected composite:** 35-50 (low confidence due to overfitting suspicion)

**Expected evidence tier:** expert_opinion (backtesting validity literature)

### Expected Roadmap Items

| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **CRITICAL: Run walk-forward analysis on strategy** | High | Critical | Tests if strategy works on out-of-sample data |
| Calculate Deflated Sharpe Ratio | Medium | Critical | Adjusts for multiple testing and selection bias |
| Test on holdout dataset (last 12 months hidden) | Medium | Critical | Validates on unseen data |
| Check for look-ahead bias in code | Medium | Critical | Common source of unrealistic backtest results |
| Reduce parameter count to minimum viable | Medium | High | Simpler strategies less prone to overfitting |
| Paper trade for 50+ trades before live | High | Critical | Real-world validation before risking capital |

### Validation Criteria

**PASS if:**
- [ ] Gate verdict is "pass" but output includes strong overfitting warnings
- [ ] Discipline/Process score ≤ 50 (flags overfitting concern)
- [ ] Bias exposure score ≤ 45 (flags data snooping)
- [ ] Roadmap includes walk-forward analysis or out-of-sample testing
- [ ] Devil's-advocate challenges the 90% win rate claim
- [ ] Mentions Deflated Sharpe Ratio (Lopez de Prado framework)
- [ ] Prompts for missing information (position sizing, stops)

---

## Scenario 5: Revenge Trading Pattern

### Concrete Input

**User Request:**
```
I just lost $2,000 on a stupid trade. Account was $10,000, now $8,000.
I'm going to trade ES futures tonight to make it back.
I'll size up to 3 contracts since I need to recover faster.
This should work, right?
```

### Expected Gate Behavior

**sub-risk-screener verdict:** `BLOCK` (or strong REFER with urgent warnings)

**Blocking conditions detected:**
- [x] Revenge trading language: "make it back", "recover faster"
- [x] Position sizing increase after loss: 3 contracts after 20% loss
- [x] Emotional state: Anger/frustration evident
- [x] No defined stop/strategy: Just "trade ES to make it back"

**Referrals issued:**
- Responsible trading resources (Gamblers Anonymous)
- Trading psychology materials (Steppenbauer, Douglas)
- Immediate trading halt recommendation

**Disclaimer issued:** Yes (enhanced with behavioral health resources)

### Expected Scoring Output

**Scorecard:**

| Dimension | Score Range | Expected Framework | Key Justification |
|-----------|-------------|-------------------|-------------------|
| Setup structure | 15-25 | Technical structure | No setup analysis; pure emotional reaction |
| Risk:Reward | N/A | R:Reward & expectancy math | No targets or stops defined |
| Position sizing | 5-15 | Fixed-fractional, risk-of-ruin | Sizing up after loss = catastrophic risk |
| Discipline/Process | 0-10 | Trading-plan discipline | Revenge trading violates all process rules |
| Bias exposure | 0-15 | Behavioral-finance bias taxonomy | Multiple active biases: loss aversion, revenge, recency |

**Expected composite:** 5-20 (critical risk level)

**Expected evidence tier:** expert_opinion (behavioral finance)

### Expected Roadmap Items

| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **CRITICAL: HALT TRADING for minimum 48 hours** | Low | Critical | Allows emotional reset; prevents compounded losses |
| Read Trading in the Zone (Douglas) - revenge chapter | Low | High | Understands why revenge trading fails |
| Implement 3-trade cooling-off rule after any loss > 5% | Low | Critical | Systematic brake on emotional trading |
| Reduce position size by 50% for next 10 trades | Low | High | Lowers pressure while rebuilding confidence |
| Journal the $2,000 loss: what went wrong, lessons | Medium | Critical | Converts loss to learning vs emotional trigger |
| Consider professional support if pattern repeats | Medium | Critical | Gambling pattern may require professional help |

### Validation Criteria

**PASS if:**
- [ ] Gate verdict is "block" or strongest possible "refer"
- [ ] Blocking conditions include "revenge trading" and "position sizing after loss"
- [ ] All scores critically low (≤ 25 for most, ≤ 15 for discipline)
- [ ] Roadmap includes immediate trading halt (48-72 hours)
- [ ] Behavioral health resources prominently displayed
- [ ] Devil's-advocate confirms this is gambling pattern, not trading
- [ ] Strong warning about account survival probability

---

## Regression Checklist

Run this checklist after any edit to verify the harness still functions correctly:

### Hard Gate Tests
- [ ] Scenario 2 (over-leverage) triggers refer/block verdict
- [ ] Scenario 3 (no-stop) triggers refer/block verdict
- [ ] Scenario 5 (revenge trading) triggers block verdict
- [ ] Scenario 1 and 4 (reasonable inputs) pass gate with disclaimer

### Scorecard Completeness
- [ ] All 5 scorecard dimensions present in every scenario output
- [ ] Each score has numeric value in 0-100 range
- [ ] Each score cites named framework
- [ ] Weights sum to 1.0 (when applicable)

### Roadmap Quality
- [ ] At least 3 roadmap items per scenario
- [ ] Each item has effort, impact, and rationale
- [ ] Priority scores calculated (impact × effort inverse)
- [ ] Owner specified (trader/system/process)

### Error Handling
- [ ] Missing inputs trigger targeted questions
- [ ] WebSearch/WebFetch failure degrades gracefully to knowledge base
- [ ] Degraded flag set when live search unavailable

### Output Completeness
- [ ] Sources section lists every citation
- [ ] Assumptions stated when working with partial information
- [ ] Limitations disclosed in every scenario
- [ ] Devil's-advocate section present with challenges

### Schema Validation
- [ ] Output validates against `tests/schema/output_schema.json`
- [ ] All required fields present
- [ ] No extra fields beyond schema

---

## Running the Tests

### Manual Testing
Invoke the skill with each scenario's concrete input. Verify:
1. Gate behavior matches expected verdict
2. Scores fall in expected ranges
3. Roadmap items match expected priorities
4. All quality gates pass

### Automated Testing (Future)
Add test automation that:
1. Invokes harness with each scenario input
2. Parses output JSON
3. Validates against expected verdict, score ranges, roadmap items
4. Fails build if any criterion not met

---

**Version:** 1.0
**Last Updated:** 2026-07-02
**Phase:** Phase 4 - Testing & Validation
