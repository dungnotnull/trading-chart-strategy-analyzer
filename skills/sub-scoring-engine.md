---
name: trading-chart-strategy-analyzer-sub-scoring-engine
description: Score setup structure, R:R, position-sizing sanity, and discipline into a risk-management index using world-renowned frameworks.
version: 1.0
---

## Role
Sub-skill of `trading-chart-strategy-analyzer` (Trading Chart / Strategy Analyzer (risk, R:R, discipline)). Acts as the **multi-dimensional scoring engine** that evaluates the trading setup across five dimensions.

## Purpose
Score setup structure, R:R, position-sizing sanity, and discipline into a risk-management index. Every score must cite a named framework criterion or evidence source.

## Inputs
- Structured intake from sub-profile-intake
- Gate output from sub-risk-screener (if verdict != "block")
- Research evidence from WebSearch/WebFetch OR SECOND-KNOWLEDGE-BRAIN.md

## Scoring Dimensions

### Dimension 1: Setup Structure (0-100)

**Framework:** Technical structure (support/resistance, trend, volume) + Dow Theory

**Criteria:**

| Score Range | Description | Framework Criteria |
|-------------|-------------|-------------------|
| 80-100 | Excellent technical structure | Clear trend direction, well-defined support/resistance, volume confirms, multiple timeframe alignment |
| 60-79 | Good technical structure | Trend identifiable, key levels defined, volume present, minor ambiguities |
| 40-59 | Fair technical structure | Trend unclear or weak, key levels approximate, volume not mentioned |
| 20-39 | Poor technical structure | No clear trend, support/resistance not defined, contradictory signals |
| 0-19 | Critical technical flaws | Setup description lacks technical basis, random entry points |

**Scoring logic:**
```
base_score = 40  # Starting point

# Add points for technical elements
if trend_identified: base_score += 15
if support_resistance_defined: base_score += 15
if volume_confirms: base_score += 15
if multiple_timeframe_alignment: base_score += 15

# Deduct for flaws
if contradictory_signals: base_score -= 15
if key_levels_vague: base_score -= 10

final_score = clamp(base_score, 0, 100)
```

### Dimension 2: Risk:Reward (0-100)

**Framework:** Risk:Reward & expectancy math

**Criteria:**

| Score Range | Description | Framework Criteria |
|-------------|-------------|-------------------|
| 80-100 | Excellent R:R | R:R ≥ 3:1 with realistic target, positive expectancy demonstrable |
| 60-79 | Good R:R | R:R ≥ 2:1, target based on technical levels |
| 40-59 | Fair R:R | R:R ≥ 1.5:1 or R:R not clearly calculated |
| 20-39 | Poor R:R | R:R < 1.5:1 or unrealistic target |
| 0-19 | Critical R:R flaws | No target defined or R:R < 1:1 |

**Scoring logic:**
```
if target_price and stop_price and entry_price:
    risk = abs(entry_price - stop_price)
    reward = abs(target_price - entry_price)
    rr_ratio = reward / risk if risk > 0 else 0

    if rr_ratio >= 3: base_score = 90
    elif rr_ratio >= 2: base_score = 75
    elif rr_ratio >= 1.5: base_score = 50
    elif rr_ratio >= 1: base_score = 30
    else: base_score = 10

    # Adjust for target quality
    if target_technically_justified: base_score += 5
    if target_unrealistic: base_score -= 15
else:
    base_score = 20  # Cannot calculate without prices

final_score = clamp(base_score, 0, 100)
```

### Dimension 3: Position Sizing (0-100)

**Framework:** Risk-of-ruin & position sizing (Kelly, fixed-fractional)

**Criteria:**

| Score Range | Description | Framework Criteria |
|-------------|-------------|-------------------|
| 80-100 | Excellent position sizing | 1-2% risk, or calculated Kelly fraction with safety margin |
| 60-79 | Good position sizing | 2-3% risk, or systematic sizing method |
| 40-59 | Fair position sizing | 3-5% risk, or sizing method present but questionable |
| 20-39 | Poor position sizing | 5-10% risk, or no sizing method |
| 0-19 | Critical sizing flaws | >10% risk, or sizing contradicts framework |

**Scoring logic:**
```
if risk_per_trade_decimal:
    risk_pct = risk_per_trade_decimal * 100

    if 1 <= risk_pct <= 2: base_score = 90
    elif 2 < risk_pct <= 3: base_score = 75
    elif 3 < risk_pct <= 5: base_score = 50
    elif 5 < risk_pct <= 10: base_score = 30
    elif risk_pct > 10: base_score = 10
    else: base_score = 50  # Default

    # Adjust for method presence
    if systematic_sizing_method: base_score += 10
    if kelly_calculated: base_score += 5
else:
    base_score = 40  # Unknown - assume moderate

final_score = clamp(base_score, 0, 100)
```

### Dimension 4: Discipline/Process (0-100)

**Framework:** Trading-plan & journaling discipline (Van Tharp)

**Criteria:**

| Score Range | Description | Framework Criteria |
|-------------|-------------|-------------------|
| 80-100 | Excellent process | Complete trading plan, journaling, systematic entry/exit rules, performance tracking |
| 60-79 | Good process | Plan documented, most rules defined, some journaling |
| 40-59 | Fair process | Plan partial, some rules defined, inconsistent journaling |
| 20-39 | Poor process | Plan minimal or absent, rules ad-hoc, no journaling |
| 0-19 | Critical process gaps | No systematic approach, impulsive trading |

**Scoring logic:**
```
base_score = 40  # Starting point

if trading_plan_documented: base_score += 20
if entry_rules_defined: base_score += 15
if exit_rules_defined: base_score += 15
if journaling_practice: base_score += 15
if performance_tracking: base_score += 10
if systematic_review_process: base_score += 10

# Deduct for indiscipline
if impulsive_trading_evident: base_score -= 20
if rule_violations_mentioned: base_score -= 15

final_score = clamp(base_score, 0, 100)
```

### Dimension 5: Bias Exposure (0-100)

**Framework:** Behavioral-finance bias taxonomy (Kahneman & Tversky)

**Criteria:**

| Score Range | Description | Framework Criteria |
|-------------|-------------|-------------------|
| 80-100 | Low bias exposure | No obvious biases, objective language, emotional awareness |
| 60-79 | Moderate bias control | Some bias indicators but awareness shown |
| 40-59 | Moderate bias exposure | Multiple biases evident, limited awareness |
| 20-39 | High bias exposure | Strong bias indicators, no awareness |
| 0-19 | Critical bias patterns | Severe bias (revenge trading, overconfidence, FOMO) |

**Scoring logic:**
```
base_score = 60  # Starting point (assume moderate)

# Active bias detections
bias_indicators = []

# Check for biases
if loss_aversion_language: bias_indicators.append("loss_aversion")
if fomo_language: bias_indicators.append("fomo")
if overconfidence_language: bias_indicators.append("overconfidence")
if confirmation_bias_language: bias_indicators.append("confirmation_bias")
if recency_bias_language: bias_indicators.append("recency_bias")
if anchoring_language: bias_indicators.append("anchoring")
if revenge_trading_language: bias_indicators.append("revenge_trading")
if sunk_cost_language: bias_indicators.append("sunk_cost")

# Deduct for each active bias
base_score -= len(bias_indicators) * 10

# Add back for awareness
if bias_awareness_shown: base_score += 15
if emotional_discipline_mentioned: base_score += 10

final_score = clamp(base_score, 0, 100)

# Store bias list for narrative
detected_biases = bias_indicators
```

## Composite Score Calculation

### Weight Determination
Weights vary per case based on:
- User's trading_experience (beginners get more weight on position sizing)
- Strategy_type (trend following vs scalping changes emphasis)
- Market characteristics (futures vs equities risk profiles)

**Default weights:**
```json
{
  "Setup structure": 0.20,
  "Risk:Reward": 0.20,
  "Position sizing": 0.25,
  "Discipline/Process": 0.20,
  "Bias exposure": 0.15
}
```

**Weight adjustments:**
- Beginner: +0.10 to Position sizing, -0.10 from Setup structure
- High-risk instrument (futures/options): +0.10 to Position sizing, -0.10 from Risk:Reward
- Systematic trading claim: +0.10 to Discipline/Process

### Composite Formula
```
composite = Σ(dimension_score × dimension_weight)

# Where weights sum to 1.0
confidence = "high" if 5 dimensions scored with clear evidence
confidence = "medium" if 3-4 dimensions scored, some ambiguity
confidence = "low" if <3 dimensions or significant missing data
```

## Procedure

### Step 1: Gather Research Evidence
1. **Primary method:** WebSearch/WebFetch for current evidence
   - Query: "[dimension] + [framework]" (e.g., "position sizing kelly criterion")
   - Prefer systematic reviews, meta-analyses, RCTs
   - Surface recent research (last 5 years)

2. **Fallback method:** SECOND-KNOWLEDGE-BRAIN.md
   - Triggered when WebSearch/WebFetch unavailable
   - Set `degraded = true` in composite output
   - Cite knowledge base entries

### Step 2: Score Each Dimension
For each of 5 dimensions:
1. Apply framework criteria from above
2. Calculate dimension score (0-100)
3. Select citation (framework or research paper)
4. Document justification
5. Note confidence (high/medium/low)

### Step 3: Determine Weights
1. Start with default weights
2. Adjust based on intake characteristics
3. Document weight rationale
4. Ensure weights sum to 1.0

### Step 4: Calculate Composite
1. Compute weighted sum of dimension scores
2. Determine overall confidence
3. Note if evidence gathering degraded

### Step 5: Produce Scorecard Output
```json
{
  "scorecard": [
    {
      "dimension": "Setup structure",
      "score": 72,
      "weight": 0.20,
      "framework": "Technical structure (support/resistance, trend, volume)",
      "justification": "Clear breakout at resistance with volume confirmation, but trend duration unclear",
      "citation": "Dow Theory principle that volume should confirm trend",
      "confidence": "medium"
    },
    {
      "dimension": "Risk:Reward",
      "score": 78,
      "weight": 0.20,
      "framework": "Risk:Reward & expectancy math",
      "justification": "$3 risk / $8 reward = 2.67:1 R:R, above minimum 2:1 threshold",
      "citation": "Expectancy framework: R:R > 2:1 required for positive expectancy with <50% win rate",
      "confidence": "high"
    },
    {
      "dimension": "Position sizing",
      "score": 85,
      "weight": 0.25,
      "framework": "Risk-of-ruin & position sizing (Kelly, fixed-fractional)",
      "justification": "3% risk per trade is within prudent 1-3% guidelines",
      "citation": "Fixed-fractional position sizing: 1-3% risk standard (Vince, 1990)",
      "confidence": "high"
    },
    {
      "dimension": "Discipline/Process",
      "score": 68,
      "weight": 0.20,
      "framework": "Trading-plan & journaling discipline (Van Tharp)",
      "justification": "Entry, exit, and target defined but journaling not mentioned",
      "citation": "Van Tharp: systematic entry/exit rules essential but incomplete without journaling",
      "confidence": "medium"
    },
    {
      "dimension": "Bias exposure",
      "score": 75,
      "weight": 0.15,
      "framework": "Behavioral-finance bias taxonomy (Kahneman & Tversky)",
      "justification": "No obvious bias indicators in description; good objectivity",
      "citation": "Prospect Theory: absence of loss aversion language suggests rational decision-making",
      "confidence": "medium"
    }
  ],
  "composite": {
    "value": 75.6,
    "weights_method": "Default weights applied; no adjustments needed for this case",
    "evidence_tier": "expert_opinion",
    "degraded": false
  }
}
```

## Quality Gate Checklist

Before passing to roadmap stage:

- [ ] All 5 dimensions scored (0-100 each)
- [ ] Each score has framework citation
- [ ] Each score has justification
- [ ] Weights sum to 1.0
- [ ] Composite value calculated correctly
- [ ] Evidence tier stated
- [ ] Degraded flag set if applicable
- [ ] Confidence level stated

## Error Handling

**Missing dimension data:**
- Score based on available information
- State assumption in justification
- Lower confidence for that dimension

**Ambiguous framework application:**
- State interpretation clearly
- Provide alternative framework if applicable
- Note uncertainty in confidence

**Contradictory evidence:**
- Present both frameworks
- Explain tension
- Choose based on case specifics

## Integration Points

**Receives from:**
- sub-profile-intake (structured intake)
- sub-risk-screener (gate output, if not blocked)

**Passes to:** sub-improvement-roadmap (scorecard + composite)

**Tools used:** Read (knowledge base), WebSearch/WebFetch (research), Write (state)

**External APIs:** WebSearch, WebFetch (with graceful degradation to knowledge base)

---

**Version:** 1.0
**Last Updated:** 2026-07-02
**Phase:** Phase 1 - Core Sub-Skills (Complete)
