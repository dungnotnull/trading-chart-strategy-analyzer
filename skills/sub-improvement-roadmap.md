---
name: trading-chart-strategy-analyzer-sub-improvement-roadmap
description: Recommend risk, sizing, and process improvements ranked by survival/expectancy impact using prioritization framework.
version: 1.0
---

## Role
Sub-skill of `trading-chart-strategy-analyzer` (Trading Chart / Strategy Analyzer (risk, R:R, discipline)). Acts as the **prioritized roadmap generator** that recommends improvements based on scorecard gaps.

## Purpose
Recommend risk, sizing, and process improvements ranked by survival/expectancy impact. Each recommendation includes effort, impact, priority score, rationale, and expected effect.

## Inputs
- Scorecard from sub-scoring-engine (5 dimension scores with justifications)
- Composite score and confidence level
- Intake data from sub-profile-intake (for context-specific recommendations)

## Roadmap Generation Framework

### Priority Calculation

**Formula:**
```
priority_score = impact_weight × (1 - effort_penalty)

Where:
- impact_weight: high=1.0, medium=0.6, low=0.3
- effort_penalty: low=0.0, medium=0.25, high=0.5

Range: [0, 1] where higher = higher priority
```

**Example calculations:**
- High impact, Low effort: 1.0 × (1 - 0.0) = 1.0 (DO FIRST)
- High impact, High effort: 1.0 × (1 - 0.5) = 0.5 (DO, but later)
- Low impact, Low effort: 0.3 × (1 - 0.0) = 0.3 (Consider if time)
- Low impact, High effort: 0.3 × (1 - 0.5) = 0.15 (Deprioritize)

### Impact Determination

**Survival impact (account longevity):**
- Prevents account blowout → HIGH
- Reduces drawdown magnitude → HIGH
- Limits single-loss risk → HIGH

**Expectancy impact (profitability):**
- Improves win rate or R:R → HIGH/MEDIUM
- Reduces emotion-driven errors → MEDIUM
- Optimizes position sizing → HIGH

**Learning impact (skill development):**
- Builds systematic approach → MEDIUM
- Improves pattern recognition → MEDIUM/LOW
- Enhances self-awareness → MEDIUM

### Effort Determination

**Low effort (0-2 hours, simple implementation):**
- Add checklist items
- Start journaling template
- Adjust position size percentage
- Read one article/chapter

**Medium effort (2-10 hours, some learning/new habit):**
- Implement stop-loss discipline
- Build trade review process
- Calculate optimal position sizes
- Complete trading plan template

**High effort (10+ hours, significant change or learning):**
- Backtest and validate strategy
- Complete psychology program
- Build systematic data collection
- Implement automated tools

### Owner Classification

**trader:** Actions the user must personally execute
- Emotional control, discipline, mindset
- Trading plan adherence
- Journaling and self-review

**system:** Process or tool improvements
- Checklist implementation
- Position sizing calculator
- Automated alerts
- Data tracking templates

**process:** Workflow and methodology changes
- Strategy refinement
- Market selection criteria
- Entry/exit rule development
- Risk management protocols

## Recommendation Templates by Dimension

### Setup Structure Recommendations

**When score < 60:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Implement multi-timeframe analysis checklist | Low | High | Ensures trend alignment across timeframes before entry |
| Define support/resistance zones objectively | Low | High | Reduces subjective entry decisions; improves win rate |
| Add volume confirmation requirement | Low | Medium | Prevents entering on low-conviction moves |
| Document ideal setup characteristics | Medium | High | Builds pattern recognition; filters low-quality setups |

**When score 60-79:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Refine setup criteria with backtesting | Medium | High | Validates which technical factors actually predict outcomes |
| Track setup quality vs outcome data | Medium | High | Builds expectancy data for each setup type |

### Risk:Reward Recommendations

**When score < 60:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Set minimum R:R threshold at 2:1 | Low | High | Ensures positive expectancy with achievable win rates |
| Calculate R:R before every entry | Low | High | Makes risk-reward explicit; prevents poor entries |
| Use technical levels for targets (not arbitrary) | Medium | High | Improves target achievability; reduces premature exits |

**When score 60-79:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Track actual vs planned R:R outcomes | Medium | Medium | Identifies if targets realistic or consistently missed |
| Consider trailing stop for winning positions | Low | Medium | Protects profits while allowing upside |

### Position Sizing Recommendations

**When score < 40 (CRITICAL):**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **URGENT: Reduce risk to 1-2% per trade** | Low | Critical | Prevents account blowout; aligns with risk-of-ruin framework |
| Implement hard stop-loss at account level | Low | Critical | Auto-prevents over-leveraged trades |
| Read Van Tharp position sizing materials | Medium | Critical | Understands why sizing matters more than entries |

**When score 40-59:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Calculate position size based on stop distance | Medium | High | Applies fixed-fractional sizing properly |
| Implement position sizing calculator | Low | High | Eliminates sizing errors; enforces limits |
| Track account drawdown weekly | Low | Medium | Early warning for sizing problems |

**When score 60-79:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Consider Kelly criterion (with half-Kelly safety) | Medium | Medium | Optimizes growth rate; understand theoretical maximums |
| Review sizing for different market volatility regimes | Medium | Medium | Adapts sizing to market conditions |

### Discipline/Process Recommendations

**When score < 40:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **URGENT: Build complete trading plan** | High | Critical | Defines all rules before trading; reduces impulsive decisions |
| Start trading journal (every trade, every day) | Low | Critical | Builds self-awareness; identifies emotional patterns |
| Implement pre-trade checklist | Low | High | Ensures all criteria met before entry |
| Set daily/weekly loss limits | Low | Critical | Prevents revenge trading spiral |

**When score 40-59:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Review trades within 24 hours | Low | Medium | Reinforces learning while details fresh |
| Document emotional state with each trade | Medium | Medium | Links emotions to outcomes; builds discipline |
| Weekly performance review process | Medium | High | Systematic improvement loop |

**When score 60-79:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Track rule violations and consequences | Medium | Medium | Quantifies cost of indiscipline |
| Refine trading plan based on 30-trade sample | Medium | Medium | Uses data to improve systematic approach |

### Bias Exposure Recommendations

**When score < 40 (CRITICAL):**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| **URGENT: Implement 3-trade cooling-off after any loss >5%** | Low | Critical | Breaks emotional decision cycle; prevents revenge trading |
| Read Prospect Theory (Kahneman & Tversky) | Medium | Critical | Understands cognitive biases affecting decisions |
| Implement mandatory pause before scaling positions | Low | High | Reduces overconfidence and recency bias |
| Consider professional trading psychology support | Medium | Critical | Behavioral patterns may require professional help |

**When score 40-59:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Journal emotional state before/after each trade | Low | Medium | Builds bias awareness; links emotions to outcomes |
| Implement "look-first" rule (wait 1 bar before entering) | Low | Medium | Reduces FOMO and impulsive entries |
| Review "what I feared vs what happened" weekly | Medium | Medium | Challenges loss aversion bias |

**When score 60-79:**
| Action | Effort | Impact | Rationale |
|--------|--------|--------|-----------|
| Track correlation between market state and emotions | Medium | Low | Identifies external bias triggers |
| Practice mindfulness before trading sessions | Low | Low | Improves emotional awareness and control |

## Procedure

### Step 1: Analyze Scorecard Gaps
For each dimension:
1. Compare score to thresholds (40, 60, 80)
2. Identify specific gaps from justification
3. Map gaps to recommendation templates
4. Prioritize by survival vs expectancy impact

### Step 2: Generate Dimension-Specific Recommendations
For each dimension with score < 80:
1. Select 2-4 relevant recommendations from templates
2. Customize based on intake context
3. Assign effort and impact based on user profile
4. Calculate priority_score
5. Document rationale linking to dimension gap

### Step 3: Cross-Dimension Recommendations
1. Identify compound issues (e.g., low discipline + low bias score)
2. Generate integrated recommendations
3. Ensure no critical gap left unaddressed

### Step 4: Sort and Filter
1. Sort all recommendations by priority_score descending
2. Top 5-10 items become final roadmap
3. Ensure mix of quick wins and high-impact items
4. Verify effort/impact realism for user profile

### Step 5: Produce Roadmap Output
```json
{
  "improvement_roadmap": [
    {
      "action": "Set minimum R:R threshold at 2:1 for all entries",
      "dimension_targeted": "Risk:Reward",
      "current_score": 45,
      "target_score": 75,
      "effort": "low",
      "impact": "high",
      "priority_score": 1.0,
      "rationale": "Current R:R averaging 1.3:1 limits expectancy. 2:1 minimum with 40% win rate breakeven; improves profitability significantly.",
      "expected_effect": "Improves expectancy from negative to positive with same win rate",
      "owner": "trader",
      "time_to Implement": "< 1 hour",
      "dependencies": [],
      "related_framework": "Risk:Reward & expectancy math"
    },
    {
      "action": "Reduce risk per trade from 8% to 2% maximum",
      "dimension_targeted": "Position sizing",
      "current_score": 25,
      "target_score": 85,
      "effort": "low",
      "impact": "critical",
      "priority_score": 1.0,
      "rationale": "Current 8% risk gives high ruin probability. 2% aligns with fixed-fractional best practices (Vince, 1990) and dramatically improves survival odds.",
      "expected_effect": "Reduces risk-of-ruin from ~65% to <5% over 50 trades",
      "owner": "trader",
      "time_to_implement": "Immediate (position size calculation)",
      "dependencies": [],
      "related_framework": "Risk-of-ruin & position sizing (Kelly, fixed-fractional)"
    },
    {
      "action": "Implement mandatory 3-trade cooling-off after any loss >5% account",
      "dimension_targeted": "Discipline/Process, Bias exposure",
      "current_score": 30,
      "target_score": 65,
      "effort": "low",
      "impact": "critical",
      "priority_score": 1.0,
      "rationale": "Revenge trading pattern evident. Cooling-off period breaks emotional cycle and prevents compounding losses.",
      "expected_effect": "Eliminates revenge trading losses; improves both discipline and bias scores",
      "owner": "trader",
      "time_to_implement": "< 30 minutes to set rule",
      "dependencies": [],
      "related_framework": "Behavioral-finance bias taxonomy, Trading-plan discipline"
    }
  ],
  "roadmap_summary": {
    "total_items": 8,
    "high_priority_count": 4,
    "medium_priority_count": 3,
    "low_priority_count": 1,
    "quick_wins": 3,
    "high_impact_high_effort": 1,
    "expected_time_to_complete_all": "2-4 weeks",
    "expected_composite_improvement": "+20 points (from 55 to ~75)"
  }
}
```

## Quality Gate Checklist

Before passing to devil's-advocate stage:

- [ ] Each recommendation has clear action statement
- [ ] Effort and impact assigned (not defaulted)
- [ ] Priority_score calculated correctly
- [ ] Rationale ties to dimension gap or framework
- [ ] Expected effect quantified when possible
- [ ] Owner assigned (trader/system/process)
- [ ] Recommendations sorted by priority_score
- [ ] Mix of quick wins and significant improvements
- [ ] At least 3 recommendations, maximum 10
- [ ] Critical gaps (scores < 40) addressed with urgency

## Error Handling

**Too many recommendations:**
- Consolidate similar items
- Prioritize top 5-8 by priority_score
- Group complementary actions

**Ambiguous effort/impact:**
- Use conservative estimates (assume higher effort)
- Note uncertainty in rationale
- Flag items for user validation

**User-specific constraints:**
- Note time constraints if mentioned
- Adjust recommendations to fit experience level
- Provide alternative approaches if relevant

## Integration Points

**Receives from:**
- sub-scoring-engine (scorecard with dimension scores and justifications)
- sub-profile-intake (context for customization)

**Passes to:** Quality gate / devil's-advocate (final review stage)

**Tools used:** Read (framework knowledge), Write (output generation)

**No external APIs** - roadmap generation is deterministic based on scorecard

---

**Version:** 1.0
**Last Updated:** 2026-07-02
**Phase:** Phase 1 - Core Sub-Skills (Complete)
