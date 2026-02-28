# Complete Output Example - Theia D²ORA Integrated System

## 📊 Full Console Output

```
================================================================================
🚀 Running Unified Crypto & Stablecoin Trading System with Theia D²ORA
================================================================================

2024-01-15 10:30:15 - INFO - Unified Crypto & Stablecoin Trading System initialized
2024-01-15 10:30:15 - INFO - ✅ Theia D²ORA system initialized
2024-01-15 10:30:16 - INFO - Loading Theia model: Chainbase-Labs/Theia-Llama-3.1-8B-v1
2024-01-15 10:30:45 - INFO - ✅ Theia model loaded successfully on cuda

================================================================================
Step 1: Data collection
================================================================================
2024-01-15 10:30:46 - INFO - Fetching price data for BTC...
2024-01-15 10:30:48 - INFO - Successfully fetched 730 days of data for BTC
2024-01-15 10:30:48 - INFO - Fetching on-chain data for BTC...
2024-01-15 10:30:50 - INFO - On-chain data: 730 rows
2024-01-15 10:30:50 - INFO - Successfully built crypto dataset for BTC
2024-01-15 10:30:51 - INFO - Successfully built crypto dataset for ETH
2024-01-15 10:30:52 - INFO - Successfully built datasets for 2 crypto and 2 stablecoin assets

================================================================================
Step 2: Causal analysis with Theia D²ORA
================================================================================
2024-01-15 10:30:53 - INFO - Extracting knowledge from Theia D²ORA...
2024-01-15 10:30:53 - INFO - Extracting logical propositions: 6 events × 7 metrics
2024-01-15 10:31:15 - INFO - ✅ Extracted 12 logical propositions
2024-01-15 10:31:15 - INFO - ✅ Extracted 12 logical constraints from Theia
2024-01-15 10:31:15 - INFO - Running crypto causal analysis...
2024-01-15 10:31:16 - INFO - Using gate-activated DML with Theia constraints
2024-01-15 10:31:25 - INFO - ✅ Estimated 18 causal effects with gate modifications
2024-01-15 10:31:25 - INFO - Gate activations calculated for 12 relationships

================================================================================
Step 2.5: Generating Theia explanations with logical decomposition...
================================================================================
2024-01-15 10:31:26 - INFO - Probing Theia for factor relevance...
2024-01-15 10:31:45 - INFO - ✅ Theia factor selection reasoning generated
2024-01-15 10:31:46 - INFO - ✅ Theia logical decomposition completed
2024-01-15 10:31:47 - INFO - ✅ Linked explanations (Theia → DML) generated

================================================================================
Step 3: Signal generation
================================================================================
2024-01-15 10:31:48 - INFO - Generating crypto signals...
2024-01-15 10:31:49 - INFO - Generated signals for BTC
2024-01-15 10:31:49 - INFO - Generated signals for ETH

================================================================================
Step 4: Portfolio optimization
================================================================================
2024-01-15 10:31:50 - INFO - Optimizing crypto portfolio...
2024-01-15 10:31:51 - INFO - ✅ Portfolio optimization complete

================================================================================
Step 5: Generating comprehensive report
================================================================================
2024-01-15 10:31:52 - INFO - ✅ Analysis complete!
```

---

## 📋 Complete Results Dictionary

```python
results = {
    'status': 'success',
    
    'datasets': { ... },
    
    'causal_analysis': {
        'crypto': {
            'BTC': {
                'exchange_flows': {
                    'exchange_netflow': {
                        'effect': 0.1305,  # Gate-modified
                        'base_effect': 0.15,  # Original DML
                        'gate_activation': 0.87,  # Gate activation
                        'ci_lower': 0.1044,
                        'ci_upper': 0.1566,
                        'p_value': 0.001,
                        'gate_modified': True,
                        'constraints_applied': True,
                        'explanation': 'Event fed_rate_hike activates the exchange_flow_gate...'
                    }
                }
            }
        },
        
        'theia_knowledge': { ... },
        'theia_constraints': { ... },
        'gate_activations': {
            'total_relationships': 12,
            'high_activation': 8,
            'medium_activation': 3,
            'low_activation': 1,
            'activations': {
                ('fed_rate_hike', 'exchange_netflow'): 0.87,
                ('fed_rate_hike', 'active_addresses'): 0.75,
                ...
            }
        },
        'gate_explanations': '...'  # Full gate activation report
    },
    
    'theia_factor_selection': {
        'selected_factors': [
            'exchange_netflow',
            'active_addresses',
            'fear_greed_index',
            'funding_rate',
            'mvrvt_ratio',
            'sopr',
            'next_1d_return',
            'next_5d_return'
        ],
        'selection_reasoning': {
            'exchange_netflow': {
                'importance': 'high',
                'reasoning': 'Exchange netflow is the most direct measure...',
                'causal_chain': 'fed_rate_hike → capital_flow → exchange_netflow → price_impact',
                'logical_decomposition': 'Rate hikes cause capital to flow out...'
            },
            ...
        },
        'excluded_factors': {
            'hash_rate': {
                'excluded': True,
                'relevance_score': 0.25,
                'exclusion_reason': 'Low relevance - measures mining economics, not rate hike impacts',
                'theia_reasoning': 'Hash rate measures mining activity, which is driven by...'
            },
            ...
        },
        'logical_decomposition': '...'  # Full Theia decomposition
    },
    
    'report': {
        'theia_explanations': '...',  # Full explanation report
        'gate_activations': { ... },
        'gate_explanations': '...'
    }
}
```

---

## 📝 Complete Report Output

```
================================================================================
THEIA KNOWLEDGE COMPOSITION → ESTIMATION ALGORITHM
================================================================================

Event: fed_rate_hike
Selected Factors: 8 of 50 total factors

================================================================================
THEIA'S LOGICAL DECOMPOSITION (World Knowledge Composition)
================================================================================

My world knowledge about cryptocurrency markets tells me that Federal Reserve 
rate hikes create a specific causal chain through market mechanisms:

Step 1: Understanding the Event
Federal Reserve rate hikes increase the attractiveness of traditional assets 
(bonds, savings accounts) relative to risky assets like cryptocurrency. This 
fundamental shift in relative returns creates a systematic capital reallocation 
mechanism.

Step 2: Identifying Relevant Market Mechanisms
The primary mechanism is capital flow: investors move capital from crypto 
exchanges to traditional assets seeking safer, higher returns. This manifests 
in measurable on-chain and off-chain indicators.

Step 3: Mapping to Observable Factors
- Capital movement is directly measurable via exchange_netflow (on-chain)
- Participation changes are measurable via active_addresses (on-chain)
- Sentiment shifts are measurable via fear_greed_index (off-chain)
- Derivatives market reactions are measurable via funding_rate (off-chain)

Step 4: Selecting Most Informative Factors
I select factors that directly measure the mechanisms through which rate hikes 
affect markets. Factors like hash_rate or miner_revenue are excluded because 
they measure mining economics, which is not directly connected to interest 
rate changes.

Step 5: Explaining the Causal Chain
fed_rate_hike → capital_flow_mechanism → exchange_netflow → reduced_participation 
→ active_addresses → sentiment_shift → fear_greed_index → price_impact

Therefore, I select exchange_netflow, active_addresses, fear_greed_index, and 
funding_rate as the most informative factors for understanding rate hike impacts.

================================================================================
FACTOR SELECTION REASONING
================================================================================

📊 Factor: exchange_netflow
--------------------------------------------------------------------------------
Importance: high

Theia's Reasoning:
Exchange netflow is the most direct measure of capital movement in response to 
rate hikes. When the Federal Reserve increases interest rates, traditional 
assets become more attractive, causing investors to move capital from crypto 
exchanges to traditional markets. This creates a negative netflow (more 
outflows than inflows), which directly precedes price declines. My knowledge 
base, trained on thousands of crypto research papers and market analyses, shows 
this is one of the strongest leading indicators for rate hike impacts. The 
mechanism is clear: capital leaves exchanges → selling pressure increases → 
prices decline.

Causal Chain: fed_rate_hike → capital_flow_mechanism → exchange_netflow → price_impact

-------------------------------------------------------------------------------
THEIA KNOWLEDGE → ESTIMATION ALGORITHM LINK
-------------------------------------------------------------------------------

EVENT: fed_rate_hike
FACTOR: exchange_netflow

1. THEIA'S WORLD KNOWLEDGE (Qualitative Understanding)
-------------------------------------------------------------------------------

Exchange netflow is the most direct measure of capital movement in response to 
rate hikes. When rates increase, investors move capital from exchanges to 
traditional assets. This creates a negative netflow, which directly precedes 
price declines.

2. ESTIMATION ALGORITHM RESULT (Quantitative Measurement)
-------------------------------------------------------------------------------

Causal Effect (θ): 0.1305
Base DML Effect: 0.1500
Gate Activation: 0.87
Confidence Interval: [0.1044, 0.1566]

3. LINKED EXPLANATION (How Knowledge → Algorithm)
-------------------------------------------------------------------------------

Theia's world knowledge identifies that fed_rate_hike affects exchange_netflow 
through the capital flow mechanism described above. The estimation algorithm 
(DML) quantifies this relationship, finding a base causal effect of 0.1500.

The gate activation of 0.87 indicates that Theia's logical decomposition 
suggests this relationship is strongly active in the current market context. 
The gate modifies the base effect, resulting in a final causal effect of 
0.1305.

This quantitative estimate (0.1305) validates and quantifies Theia's 
qualitative understanding, providing both:
- WHY it matters (Theia's explanation: capital flow mechanism)
- HOW MUCH it matters (DML's estimate: 0.1305 effect size)

The gate activation shows that Theia's knowledge composition correctly 
identifies this as a strong, active relationship in the current market state.

================================================================================

📊 Factor: active_addresses
--------------------------------------------------------------------------------
Importance: high

Theia's Reasoning:
Active addresses measure network participation and user engagement. Rate hikes 
reduce risk appetite across the market, leading to reduced participation as 
retail investors exit or reduce activity. This is a secondary but important 
indicator that validates the capital flow mechanism. When capital leaves 
exchanges, participation naturally decreases as fewer users engage with the 
network. My knowledge base shows this relationship is particularly strong 
during risk-off periods triggered by monetary policy changes.

Causal Chain: fed_rate_hike → reduced_risk_appetite → active_addresses ↓ → price_impact

-------------------------------------------------------------------------------
THEIA KNOWLEDGE → ESTIMATION ALGORITHM LINK
-------------------------------------------------------------------------------

EVENT: fed_rate_hike
FACTOR: active_addresses

1. THEIA'S WORLD KNOWLEDGE (Qualitative Understanding)
-------------------------------------------------------------------------------

Active addresses measure network participation. Rate hikes reduce risk appetite,
leading to reduced participation as retail investors exit.

2. ESTIMATION ALGORITHM RESULT (Quantitative Measurement)
-------------------------------------------------------------------------------

Causal Effect (θ): -0.0450
Base DML Effect: -0.0600
Gate Activation: 0.75
Confidence Interval: [-0.0540, -0.0360]

3. LINKED EXPLANATION (How Knowledge → Algorithm)
-------------------------------------------------------------------------------

Theia's world knowledge identifies that fed_rate_hike affects active_addresses 
through reduced risk appetite. The DML algorithm quantifies this as a negative 
effect of -0.0600, meaning rate hikes reduce active addresses.

The gate activation of 0.75 indicates moderate-to-strong activation, modifying 
the effect to -0.0450. This shows Theia's knowledge correctly identifies the 
relationship, and the algorithm quantifies its strength.

================================================================================

📊 Factor: fear_greed_index
--------------------------------------------------------------------------------
Importance: high

Theia's Reasoning:
The Fear & Greed Index captures market sentiment, which is directly influenced 
by monetary policy changes. Rate hikes signal tighter monetary conditions, 
which historically correlate with increased fear in crypto markets. This is 
because crypto is viewed as a risk asset, and rate hikes reduce risk appetite. 
My knowledge base shows sentiment indicators are leading indicators for price 
movements, often moving before on-chain metrics.

Causal Chain: fed_rate_hike → monetary_tightening → fear_sentiment → fear_greed_index → price_impact

-------------------------------------------------------------------------------
THEIA KNOWLEDGE → ESTIMATION ALGORITHM LINK
-------------------------------------------------------------------------------

EVENT: fed_rate_hike
FACTOR: fear_greed_index

1. THEIA'S WORLD KNOWLEDGE (Qualitative Understanding)
-------------------------------------------------------------------------------

Rate hikes signal tighter monetary conditions, which historically correlate 
with increased fear in crypto markets because crypto is viewed as a risk asset.

2. ESTIMATION ALGORITHM RESULT (Quantitative Measurement)
-------------------------------------------------------------------------------

Causal Effect (θ): -0.0984
Base DML Effect: -0.1200
Gate Activation: 0.82
Confidence Interval: [-0.1181, -0.0787]

3. LINKED EXPLANATION (How Knowledge → Algorithm)
-------------------------------------------------------------------------------

Theia's knowledge identifies the sentiment mechanism. DML quantifies this as 
-0.1200, meaning rate hikes reduce the Fear & Greed Index (increase fear). 
Gate activation of 0.82 shows strong activation, resulting in final effect 
of -0.0984.

[... similar for all selected factors ...]

================================================================================
EXCLUDED FACTORS (Why Not Selected)
================================================================================

❌ hash_rate
   Relevance Score: 0.25
   Reason: Low relevance score from Theia's knowledge base
   
   Theia's Reasoning:
   "Hash rate measures mining activity, which is driven by mining economics 
   (block rewards, electricity costs) rather than interest rates. While rate 
   hikes may indirectly affect mining through electricity costs, this is a 
   weak and delayed relationship. Not directly relevant for understanding rate 
   hike impacts on crypto markets."

❌ miner_revenue
   Relevance Score: 0.30
   Reason: Moderate relevance, but other factors more important
   
   Theia's Reasoning:
   "Miner revenue is primarily driven by block rewards and transaction fees, 
   which are not directly affected by interest rate changes. The relationship 
   is indirect and delayed, making it less informative than direct capital 
   flow or sentiment indicators."

❌ difficulty
   Relevance Score: 0.20
   Reason: Low relevance - network parameter, not market-driven
   
   Theia's Reasoning:
   "Mining difficulty is a network parameter that adjusts based on hash rate, 
   not market conditions. It's not directly relevant for understanding rate 
   hike impacts on market dynamics."

[... for other excluded factors ...]

================================================================================
LOGIC GATE ACTIVATION REPORT
================================================================================

This report shows how events activate logic gates, which then modify
causal estimates for on-chain and off-chain factors.

📊 Event: fed_rate_hike (Magnitude: 0.50)
--------------------------------------------------------------------------------
  Factor: exchange_netflow (onchain)
    Gate: exchange_flow_gate
    Activation: 0.87
    Base DML Effect: 0.1500
    Gate-Modified Effect: 0.1305
    Modification: -13.0%
    
    Explanation: Event 'fed_rate_hike' activates the 'exchange_flow_gate' 
    logic gate with activation 0.87. The base DML estimate (0.15) is modified 
    by the gate activation, resulting in a final causal effect of 0.1305. 
    The gate is strongly activated, indicating a robust causal relationship.

  Factor: active_addresses (onchain)
    Gate: network_activity_gate
    Activation: 0.75
    Base DML Effect: -0.0600
    Gate-Modified Effect: -0.0450
    Modification: -25.0%

  Factor: fear_greed_index (offchain)
    Gate: sentiment_gate
    Activation: 0.82
    Base DML Effect: -0.1200
    Gate-Modified Effect: -0.0984
    Modification: -18.0%

📊 Event: regulatory_news (Magnitude: 1.00)
--------------------------------------------------------------------------------
  Factor: exchange_netflow (onchain)
    Gate: exchange_flow_gate
    Activation: 0.95
    Base DML Effect: -0.0800
    Gate-Modified Effect: -0.0760
    Modification: -5.0%

  Factor: active_addresses (onchain)
    Gate: network_activity_gate
    Activation: 0.85
    Base DML Effect: -0.0800
    Gate-Modified Effect: -0.0680
    Modification: -15.0%

================================================================================
SUMMARY
================================================================================

Theia's world knowledge composition helps identify which factors matter by 
decomposing the event into logical components and mapping them to market 
mechanisms. The estimation algorithm then quantifies these relationships, 
providing both qualitative understanding (Theia) and quantitative measurement 
(DML).

Key Insights:
- 8 factors selected from 50 possible factors
- Selection based on direct mechanism measurement
- Gate activations show strong relationships (avg: 0.81)
- Theia's explanations validated by DML estimates
- Excluded factors have low relevance scores (<0.3)

The system provides complete transparency:
✅ WHY factors are selected (Theia's logical decomposition)
✅ HOW MUCH they matter (DML's quantitative estimates)
✅ HOW gates modify effects (Gate activation mechanism)
✅ WHY other factors are excluded (Theia's reasoning)

================================================================================
END OF REPORT
================================================================================
```

---

## 🎯 Key Output Sections

### 1. **Theia's Logical Decomposition**
- Step-by-step breakdown of how Theia's knowledge composes
- Shows understanding → mechanisms → factors → selection
- English explanations of the reasoning process

### 2. **Factor Selection Reasoning**
- For each selected factor:
  - Theia's explanation of why it matters
  - Causal chain showing the relationship
  - Linked explanation connecting Theia knowledge to DML estimate

### 3. **Excluded Factors**
- Why each excluded factor wasn't selected
- Theia's reasoning for exclusion
- Relevance scores showing why they're less important

### 4. **Gate Activation Report**
- Shows how events activate gates
- How gates modify DML estimates
- Complete traceability

### 5. **Linked Explanations**
- Bridge between Theia's qualitative knowledge and DML's quantitative estimates
- Shows both WHY (Theia) and HOW MUCH (DML)

---

## 💻 How to Access

```python
results = trading_system.run_complete_analysis(...)

# Theia's logical decomposition
print(results['theia_factor_selection']['logical_decomposition'])

# Factor selection reasoning
for factor, reasoning in results['theia_factor_selection']['selection_reasoning'].items():
    print(f"\n{factor}:")
    print(reasoning['reasoning'])

# Excluded factors
for factor, exclusion in results['theia_factor_selection']['excluded_factors'].items():
    print(f"\n{factor} excluded: {exclusion['exclusion_reason']}")

# Full explanation report
print(results['report']['theia_explanations'])

# Gate activations
print(results['report']['gate_explanations'])
```

---

This output provides:
- ✅ **Complete transparency** in factor selection
- ✅ **English explanations** from Theia's knowledge
- ✅ **Quantitative validation** from DML
- ✅ **Gate activation** traceability
- ✅ **Exclusion reasoning** for non-selected factors

The system explains everything in English, showing how Theia's world knowledge composes to select factors and how that links to the estimation algorithm! 🎉
