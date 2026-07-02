---
name: trading-chart-strategy-analyzer-sub-profile-intake
description: Capture market, timeframe, setup description, account size, and risk tolerance for trading strategy analysis.
version: 1.0
---

## Role
Sub-skill of `trading-chart-strategy-analyzer` (Trading Chart / Strategy Analyzer (risk, R:R, discipline)). Acts as the **structured intake stage** that gathers all required inputs before any analysis begins.

## Purpose
Capture market, timeframe, setup description, account size, and risk tolerance through targeted questions. Produce a validated, schema-compliant payload for the risk screener gate.

## Inputs
- Raw user request (natural language description of trading setup, strategy, or request)
- Any artifacts supplied (chart screenshots, trade records, journal entries)
- Context from conversation history (if available)

## Required Fields

### Trading Context
| Field | Type | Required? | Description | Validation |
|-------|------|-----------|-------------|------------|
| market | string | Yes | Asset class or instrument (e.g., "AAPL", "ES futures", "forex:EUR/USD") | Must be specific identifier |
| timeframe | string | Yes | Chart timeframe (e.g., "daily", "4-hour", "15-minute", "tick") | Must be valid timeframe |
| setup_description | string | Yes | Description of trading setup or strategy | Minimum 10 characters |

### Trade Parameters
| Field | Type | Required? | Description | Validation |
|-------|------|-----------|-------------|------------|
| entry_price | decimal | Conditional | Planned or actual entry price | Required if setup is specific trade |
| stop_price | decimal | No* | Stop loss price | Highly recommended; missing flags to gate |
| target_price | decimal | No | Planned take-profit target | Optional but improves analysis |
| position_size | decimal | No | Number of shares/contracts | Required for position sizing analysis |
| account_size | decimal | Yes | Total account capital in base currency | Must be > 0 |

### Risk Management
| Field | Type | Required? | Description | Validation |
|-------|------|-----------|-------------|------------|
| risk_per_trade | decimal | No | Dollar amount or percentage risked per trade | Defaults to 1-2% if not specified |
| risk_tolerance | enum | Yes | User's risk tolerance level | Values: "conservative", "moderate", "aggressive" |
| max_drawdown_pct | decimal | No | Maximum acceptable drawdown percentage | Optional; guides sizing recommendations |

### Strategy Context
| Field | Type | Required? | Description | Validation |
|-------|------|-----------|-------------|------------|
| strategy_type | enum | No | Type of trading approach | Values: "breakout", "trend-following", "mean-reversion", "momentum", "scalping", "swing", "position", "other" |
| backtest_results | object | No | Backtest performance data if available | Contains: win_rate, avg_win, avg_loss, profit_factor |
| trading_experience | enum | Yes | User's trading experience level | Values: "beginner", "intermediate", "advanced", "professional" |

## Procedure

### Step 1: Parse and Extract
1. Parse the user's natural language input for trading parameters
2. Extract any numbers that could be prices, sizes, or percentages
3. Identify the market/instrument mentioned
4. Detect timeframe references

### Step 2: Validate Required Fields
1. Check all required fields (market, timeframe, setup_description, account_size, risk_tolerance, trading_experience)
2. For each missing required field, generate a targeted clarification question
3. Ask questions one at a time (don't overwhelm user)
4. Capture responses and update the intake record

### Step 3: Infer Reasonable Defaults (Only When Appropriate)
1. If risk_per_trade not specified, note default of 1-2% but flag to scoring engine
2. If strategy_type not specified, infer from setup description if clear
3. If max_drawdown_pct not specified, use 20% as reference threshold
4. **Never infer critical risk parameters** (stop_price, position_size) - explicitly ask

### Step 4: Apply Framework Knowledge
1. Map market to appropriate trading characteristics (equities vs futures vs forex)
2. Map timeframe to appropriate holding period expectations
3. Map risk_tolerance to recommended position sizing ranges
4. Map trading_experience to appropriate complexity of analysis

**Framework mappings:**
- **Risk-of-ruin & position sizing (Kelly, fixed-fractional):** Use account_size and risk_per_trade to calculate recommended ranges
- **Risk:Reward & expectancy math:** If entry, stop, target provided, calculate R:R ratio
- **Technical structure (support/resistance, trend, volume):** Parse setup_description for technical elements
- **Trading-plan & journaling discipline (Van Tharp):** Note presence/absence of systematic approach
- **Behavioral-finance bias taxonomy:** Scan for bias indicators in description

### Step 5: Produce Structured Output
Generate JSON-like payload:
```json
{
  "intake_complete": true,
  "market": "AAPL",
  "timeframe": "daily",
  "setup_description": "Breakout above resistance at $195 with volume confirmation",
  "entry_price": 196.00,
  "stop_price": 193.00,
  "target_price": 204.00,
  "position_size": null,
  "account_size": 10000.00,
  "risk_per_trade": "3%",
  "risk_per_trade_decimal": 0.03,
  "risk_tolerance": "moderate",
  "max_drawdown_pct": null,
  "strategy_type": "breakout",
  "backtest_results": null,
  "trading_experience": "intermediate",
  "inferences": {
    "rr_ratio": 2.67,
    "risk_dollars": 300.00,
    "reward_dollars": 800.00,
    "risk_pct_of_account": 0.03
  },
  "assumptions": [
    "User-provided prices are accurate",
    "Account_size represents total trading capital",
    "USD as base currency unless otherwise specified"
  ],
  "confidence": "medium",
  "missing_critical_fields": ["position_size"],
  "questions_asked": ["What is your position size in shares?"],
  "frameworks_applied": [
    "Risk:Reward calculation",
    "Fixed-fractional position sizing reference",
    "Technical analysis pattern recognition"
  ]
}
```

### Step 6: Record Assumptions and Confidence
1. List all assumptions made (what was inferred vs explicitly stated)
2. State confidence level based on completeness of information
3. Flag any missing critical fields that would improve analysis
4. Note any ambiguities that required interpretation

## Quality Gate Checklist

Before passing to risk screener, verify:

- [ ] All required fields populated or explicitly marked as missing
- [ ] At least market, timeframe, setup_description, account_size present
- [ ] Numeric fields validated (no negative prices, reasonable account sizes)
- [ ] Risk tolerance mapped to appropriate framework ranges
- [ ] Inferences clearly documented
- [ ] Confidence level stated (low/medium/high)
- [ ] Output structure matches expected schema

## Error Handling

**Missing critical information:**
- Ask targeted question, wait for response
- Don't proceed until minimum viable information gathered
- Explain why each field matters for analysis

**Invalid or conflicting data:**
- Flag inconsistency to user
- Ask for clarification
- Example: stop_price above entry_price for long position

**Ambiguous descriptions:**
- State interpretation clearly
- Ask user to confirm
- Document assumption in output

## Output Format

The sub-skill produces a structured payload that:
- Contains all gathered and inferred fields
- Flags missing critical information
- Documents assumptions and confidence level
- Lists frameworks applied
- Passes cleanly to sub-risk-screener

## Integration Points

**Receives from:** User request, conversation context

**Passes to:** sub-risk-screener (HARD GATE)

**Tools used:** Read (for context), Write (for state persistence if needed)

**No external APIs** - this is pure intake and validation

---

**Version:** 1.0
**Last Updated:** 2026-07-02
**Phase:** Phase 1 - Core Sub-Skills (Complete)
