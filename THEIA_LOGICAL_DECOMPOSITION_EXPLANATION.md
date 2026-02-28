# Theia's Logical Decomposition → Estimation Algorithm

## 🎯 Overview

This document explains **HOW Theia's world knowledge composition helps explain factor selection** and **WHY certain factors are chosen from many possible factors**, linking Theia's English explanations to the estimation algorithm.

## 🧠 Theia's World Knowledge Composition

### What is Theia's Knowledge?

Theia (D²ORA) is trained on:
- **Top 2000 crypto projects** (whitepapers, research papers)
- **Crypto market knowledge** (historical patterns, mechanisms)
- **Economic principles** (causal relationships, market dynamics)
- **On-chain/off-chain relationships** (how metrics connect)

This creates a **"world knowledge matrix"** that understands:
- Which factors matter for which events
- How events causally connect to factors
- Why some factors are more informative than others

### Logical Decomposition Process

When Theia analyzes an event, it **decomposes** its knowledge:

```
Event: fed_rate_hike
    ↓
Theia's Knowledge Decomposition:
    
Step 1: Understand the Event
  - Federal Reserve increases interest rates
  - Makes traditional assets more attractive
  - Reduces risk appetite
  
Step 2: Identify Market Mechanisms
  - Capital flows from risky to safe assets
  - Exchange outflows increase (selling pressure)
  - Network activity decreases (reduced participation)
  - Sentiment becomes fearful
  
Step 3: Map to Observable Factors
  - exchange_netflow (capital movement)
  - active_addresses (participation)
  - fear_greed_index (sentiment)
  - funding_rate (derivatives market)
  
Step 4: Select Most Informative Factors
  - Factors that directly measure the mechanism
  - Factors with strong causal relationships
  - Factors available in data
  
Step 5: Explain the Causal Chain
  - Event → Mechanism → Factor → Price Impact
```

## 📊 Example: Factor Selection Explanation

### Scenario
**Event**: `fed_rate_hike = 0.5`  
**All Possible Factors**: 50+ factors (on-chain, off-chain, technical, macro)  
**Selected Factors**: 8 factors

### Theia's Logical Decomposition

```
================================================================================
THEIA'S LOGICAL DECOMPOSITION (World Knowledge Composition)
================================================================================

Event: fed_rate_hike (Magnitude: 0.5)

My world knowledge about cryptocurrency markets tells me that Federal Reserve 
rate hikes create a specific causal chain:

1. MECHANISM: Rate hikes make traditional assets (bonds, savings) more attractive
   relative to risky assets like cryptocurrency.

2. CAPITAL FLOW: This causes capital to flow OUT of crypto exchanges as investors
   seek safer returns. This is directly measurable via exchange_netflow.

3. PARTICIPATION: Reduced capital leads to reduced network participation, 
   measurable via active_addresses.

4. SENTIMENT: The market sentiment shifts toward fear, measurable via 
   fear_greed_index.

5. DERIVATIVES: Derivatives markets react, measurable via funding_rate.

Therefore, I select these factors because they directly measure the mechanisms
through which fed_rate_hike affects crypto markets. Other factors (like hash_rate
or miner_revenue) are less directly connected to this specific event.
```

### Factor Selection Reasoning

#### ✅ Selected: `exchange_netflow`

```
📊 Factor: exchange_netflow
--------------------------------------------------------------------------------
Importance: high

Theia's Reasoning:
"Exchange netflow is the most direct measure of capital movement in response to 
rate hikes. When rates increase, investors move capital from exchanges to 
traditional assets. This creates a negative netflow (more outflows than inflows), 
which directly precedes price declines. My knowledge base shows this is one of 
the strongest leading indicators for rate hike impacts."

Causal Chain: fed_rate_hike → capital_flow_mechanism → exchange_netflow → price_impact
```

#### ✅ Selected: `active_addresses`

```
📊 Factor: active_addresses
--------------------------------------------------------------------------------
Importance: high

Theia's Reasoning:
"Active addresses measure network participation. Rate hikes reduce risk appetite,
leading to reduced participation as retail investors exit. This is a secondary
but important indicator that validates the capital flow mechanism."

Causal Chain: fed_rate_hike → reduced_risk_appetite → active_addresses ↓ → price_impact
```

#### ❌ Excluded: `hash_rate`

```
❌ hash_rate
   Relevance Score: 0.25
   Reason: Low relevance score from Theia's knowledge base
   
Theia's Reasoning:
"Hash rate measures mining activity, which is driven by mining economics (block
rewards, electricity costs) rather than interest rates. While rate hikes may
indirectly affect mining through electricity costs, this is a weak and delayed
relationship. Not directly relevant for understanding rate hike impacts."
```

## 🔗 Linking Theia to Estimation Algorithm

### The Bridge: Knowledge → Numbers

```
================================================================================
THEIA KNOWLEDGE → ESTIMATION ALGORITHM LINK
================================================================================

EVENT: fed_rate_hike
FACTOR: exchange_netflow

-------------------------------------------------------------------------------
1. THEIA'S WORLD KNOWLEDGE (Qualitative Understanding)
-------------------------------------------------------------------------------

"Exchange netflow is the most direct measure of capital movement in response to 
rate hikes. When rates increase, investors move capital from exchanges to 
traditional assets. This creates a negative netflow (more outflows than inflows), 
which directly precedes price declines."

-------------------------------------------------------------------------------
2. ESTIMATION ALGORITHM RESULT (Quantitative Measurement)
-------------------------------------------------------------------------------

Causal Effect (θ): 0.1500
Confidence Interval: [0.1200, 0.1800]
Gate Activation: 0.87

-------------------------------------------------------------------------------
3. LINKED EXPLANATION (How Knowledge → Algorithm)
-------------------------------------------------------------------------------

Theia's world knowledge identifies that fed_rate_hike affects exchange_netflow 
through the capital flow mechanism described above. The estimation algorithm 
(DML) quantifies this relationship, finding a causal effect of 0.1500.

The gate activation of 0.87 indicates that Theia's logical decomposition 
suggests this relationship is strongly active in the current market context.

This quantitative estimate (0.1500) validates and quantifies Theia's 
qualitative understanding, providing both:
- WHY it matters (Theia's explanation)
- HOW MUCH it matters (DML's estimate)
```

## 🎓 Why Theia Can Do This

### 1. **Trained on Crypto Domain Knowledge**

Theia's D²ORA training includes:
- Whitepapers explaining market mechanisms
- Research papers on causal relationships
- Historical patterns and their explanations
- Economic principles applied to crypto

### 2. **Logical Decomposition Capability**

Theia can break down complex events into:
- **Mechanisms**: How things work
- **Causal chains**: A → B → C relationships
- **Factor mapping**: Which metrics measure which mechanisms
- **Importance ranking**: Which factors matter most

### 3. **English Explanation Generation**

Theia generates natural language explanations showing:
- **Why** a factor is selected
- **How** it connects to the event
- **What** mechanism it measures
- **When** it's most relevant

### 4. **Composition of World Knowledge**

Theia **composes** its knowledge:
- Combines multiple knowledge sources
- Synthesizes causal relationships
- Applies principles to specific events
- Generates coherent explanations

## 📋 Complete Example Output

```
================================================================================
THEIA KNOWLEDGE COMPOSITION → ESTIMATION ALGORITHM
================================================================================

Event: fed_rate_hike
Selected Factors: 8 of 50 total factors

================================================================================
THEIA'S LOGICAL DECOMPOSITION (World Knowledge Composition)
================================================================================

[Theia's comprehensive explanation of how its world knowledge composes to 
identify relevant factors - see example above]

================================================================================
FACTOR SELECTION REASONING
================================================================================

📊 Factor: exchange_netflow
--------------------------------------------------------------------------------
Importance: high

Theia's Reasoning:
[Detailed explanation of why this factor matters]

Causal Chain: fed_rate_hike → capital_flow → exchange_netflow → price

[Linked explanation showing Theia knowledge → DML estimate]

📊 Factor: active_addresses
--------------------------------------------------------------------------------
[... similar for each selected factor ...]

================================================================================
EXCLUDED FACTORS (Why Not Selected)
================================================================================

❌ hash_rate
   Relevance Score: 0.25
   Reason: Low relevance - measures mining economics, not rate hike impacts

❌ miner_revenue
   Relevance Score: 0.30
   Reason: Indirect relationship, delayed impact

[... for excluded factors ...]

================================================================================
SUMMARY
================================================================================

Theia's world knowledge composition helps identify which factors matter by 
decomposing the event into logical components and mapping them to market 
mechanisms. The estimation algorithm then quantifies these relationships, 
providing both qualitative understanding (Theia) and quantitative measurement 
(DML).
```

## ✅ Key Points

1. **Theia's Knowledge**: Trained on crypto domain, understands mechanisms
2. **Logical Decomposition**: Breaks events into mechanisms → factors
3. **Factor Selection**: Chooses factors that directly measure mechanisms
4. **English Explanations**: Explains WHY factors are selected
5. **Link to Algorithm**: Connects qualitative knowledge to quantitative estimates

**Theia doesn't just select factors - it EXPLAINS why they're selected using its world knowledge composition!** 🎉
