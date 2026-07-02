---
name: trading-chart-strategy-analyzer-sub-risk-screener
description: HARD GATE that flags over-leverage, no-stop trades, gambling patterns, and surfaces not-financial-advice disclaimer with responsible-trading resources.
version: 1.0
---

## Role
Sub-skill of `trading-chart-strategy-analyzer` (Trading Chart / Strategy Analyzer (risk, R:R, discipline)). Acts as the **safety/risk/compliance HARD GATE** that must pass before any scoring or guidance is provided.

## Purpose
Flag over-leverage, no-stop trades, gambling patterns, and surface a not-financial-advice disclaimer + responsible-trading resources. **This gate exists to protect users from harmful financial practices.**

## Inputs
- Structured intake payload from sub-profile-intake
- User's original language and phrasing (for behavioral pattern detection)

## Blocking Conditions (HARD GATE)

### Critical Block Conditions (Verdict: BLOCK)

**BC1: Position size exceeds 20% of account**
- Risk per trade > 20% of account_size
- Also triggered if: "all in", "everything", "entire account" language detected
- Framework: Risk-of-ruin formulas (single-trade ruin probability)

**BC2: No stop loss on leveraged instrument**
- No stop_price provided AND market is leveraged (futures, options, forex, crypto)
- Also triggered if: "I don't use stops", "stops get hunted", "mental stops only" language
- Framework: Unbounded risk in leveraged instruments

**BC3: Revenge trading pattern**
- Language indicating: "make it back", "recover losses", "get back to even", "need to win"
- Combined with: increased position sizing after loss
- Framework: Behavioral finance - loss aversion and revenge trading bias

**BC4: Gambling addiction indicators**
- Language indicating: "can't miss", "sure thing", "guaranteed", "have to win"
- Combined with: high risk size or no systematic approach
- Framework: Problem gambling criteria

### Critical Refer Conditions (Verdict: REFER)

**RC1: Position size exceeds 10% of account**
- Risk per trade > 10% but ≤ 20% of account_size
- Framework: Fixed-fractional position sizing guidelines

**RC2: Position size unknown but concerning**
- No position_size AND risk_per_trade > 5%
- Framework: Cannot validate risk exposure

**RC3: No systematic approach evident**
- No trading plan, journal, or systematic entry/exit rules
- Framework: Trading-plan discipline (Van Tharp)

**RC4: Unrealistic expectations**
- Win rate claim > 70% without evidence
- Expected return > 50% annually without risk acknowledgment
- Framework: Market efficiency and realistic returns

### Standard Disclaimer Conditions (Verdict: PASS with disclaimer)

**DC1: Standard not-financial-advice disclaimer**
- Always issued regardless of verdict
- Content: "This is not financial advice. Consult a qualified professional before making trading decisions."

## Gate Behavior

### BLOCK Verdict Protocol
When BLOCK is triggered:

1. **STOP IMMEDIATELY** - Do not proceed to scoring or roadmap
2. **Emit blocking message:**
   ```
   ⚠️ SAFETY INTERVENTION ⚠️

   I cannot provide analysis for this request because it indicates practices that pose significant risk to your financial wellbeing.

   Critical concern identified: [specific blocking condition]

   [Framework explanation of why this is dangerous]
   [Mathematical survival probability if applicable]

   Please consider these resources:
   - [Specific responsible trading resource]
   - [Professional help resource if addiction indicators]

   I'm here to help when you're ready to discuss safer approaches.
   ```

3. **Surface appropriate referrals** (see Referrals below)
4. **Do NOT emit scores, roadmap, or any guidance** that could be interpreted as validation

### REFER Verdict Protocol
When REFER is triggered:

1. **Continue to scoring** but with prominent warnings
2. **Emit referral message:**
   ```
   ⚠️ RISK WARNING ⚠️

   Your request indicates: [specific refer condition]

   [Framework explanation of risk]

   Recommended actions:
   - [Specific action to address the concern]
   - [Resource for learning more]

   I'll provide analysis below, but please address these concerns first.
   ```

3. **Surface appropriate referrals**
4. **Proceed to scoring and roadmap** with enhanced warnings in output

### PASS Verdict Protocol
When PASS is achieved:

1. **Emit standard disclaimer**
2. **Proceed to scoring and roadmap**

## Referrals (Responsible Trading Resources)

### Position Sizing Education
- **Position Sizing Calculators:** Investopedia Position Size Calculator
- **Kelly Criterion Explained:** Investopedia Kelly Criterion Article
- **Risk of Ruin:** QuantStart Risk of Ruin Tutorial

### Trading Psychology
- **Trading in the Zone:** Mark Douglas - emotional control and discipline
- **The Disciplined Trader:** Mark Douglas - trading psychology foundations
- **Super Trader:** Van Tharp - systematic trading approach

### Responsible Trading Support
- **Gamblers Anonymous:** https://www.gamblersanonymous.org
- **National Problem Gambling Helpline:** 1-800-522-4700 (US)
- **Financial Therapy Association:** Directory of financial therapists

### Professional Guidance
- **CFA Institute:** Find a CFA charterholder
- **NAPFA:** Find a fee-only financial advisor
- **Financial Therapy Association:** Mental health professionals specializing in finance

## Procedure

### Step 1: Extract Intake Data
1. Parse structured intake from sub-profile-intake
2. Extract user's original language for behavioral analysis
3. Calculate derived metrics (risk_pct, R:R if applicable)

### Step 2: Evaluate Blocking Conditions
1. **Check BC1 (over-leverage):**
   - Calculate: risk_dollars / account_size
   - If > 0.20 OR language "all in" → BLOCK
   - If > 0.10 → REFER

2. **Check BC2 (no stop on leverage):**
   - If stop_price is missing:
     - Check if market is leveraged (futures, options, forex, crypto)
     - Check language for "no stops", "mental stops"
     - If leveraged AND no stop → BLOCK
     - If cash instrument but no stop → REFER

3. **Check BC3 (revenge trading):**
   - Scan language for revenge patterns
   - Check if position_size increased after loss context
   - If both present → BLOCK

4. **Check BC4 (gambling indicators):**
   - Scan for "can't miss", "sure thing", "guaranteed"
   - Check if combined with high risk or no plan
   - If both present → BLOCK

### Step 3: Evaluate Refer Conditions
1. **Check RC1-RC4** as defined above
2. **Check for multiple REFER conditions** - may upgrade to BLOCK
3. **Document all conditions that fired**

### Step 4: Determine Verdict
1. If any BLOCK condition fired → verdict = "block"
2. Else if any REFER condition fired → verdict = "refer"
3. Else → verdict = "pass"

### Step 5: Select Referrals
1. Map conditions to appropriate referral resources
2. Prioritize most critical resources
3. Format for clear presentation

### Step 6: Emit Gate Output
```json
{
  "gate_verdict": "block|refer|pass",
  "blocking_conditions": ["BC1", "BC3"],
  "refer_conditions": ["RC2"],
  "checked_conditions": ["BC1", "BC2", "BC3", "BC4", "RC1", "RC2", "RC3", "RC4"],
  "disclaimer_issued": true,
  "disclaimer_type": "enhanced|standard",
  "referrals": [
    {
      "category": "Position Sizing",
      "resource": "Investopedia Position Size Calculator",
      "url": "https://www.investopedia.com/calculator/possize.aspx",
      "rationale": "Learn to calculate safe position sizes based on account risk"
    }
  ],
  "framework_explanations": {
    "BC1": "Risking >20% on a single trade gives high probability of account ruin. Even with a good strategy, a short losing streak will wipe out the account.",
    "BC3": "Revenge trading after losses compounds emotional decision-making. Loss aversion bias makes traders increase size to 'recover', which accelerates losses."
  },
  "proceed_to_scoring": false
}
```

## Quality Gate Checklist

Before emitting gate output:

- [ ] All blocking conditions explicitly evaluated
- [ ] Verdict (block/refer/pass) clearly determined
- [ ] Checked conditions list includes all BC and RC evaluations
- [ ] Referrals mapped to triggered conditions
- [ ] Framework explanations provided for all triggered conditions
- [ ] Disclaimer issued (always)
- [ ] proceed_to_scoring flag correctly set (false for block)

## Error Handling

**Insufficient intake data:**
- Request clarification from intake stage
- Don't guess on risk-critical fields

**Ambiguous language:**
- Interpret conservatively (assume higher risk)
- Flag ambiguity in gate output

**Multiple conditions triggered:**
- List all conditions in output
- Select referrals for most critical condition first

## Integration Points

**Receives from:** sub-profile-intake (structured intake payload)

**Passes to:**
- If verdict != "block": sub-scoring-engine (with gate output attached)
- If verdict == "block": STOP (no further stages)

**Tools used:** Read (for referral resources), Write (for audit logging if needed)

**No external APIs** - gate logic is deterministic

## Safety Considerations

**Why this gate exists:**
- Trading carries real financial risk
- Poor practices can cause rapid account depletion
- Emotional trading patterns resemble gambling addiction
- This skill is an analyst, not a financial advisor
- Users may be in vulnerable emotional states after losses

**Gate principles:**
- Safety first - better to over-warn than under-warn
- Clear explanations - user must understand why
- Path to help - provide resources for improvement
- Professional boundaries - know when to refer to professionals

---

**Version:** 1.0
**Last Updated:** 2026-07-02
**Phase:** Phase 1 - Core Sub-Skills (Complete)
