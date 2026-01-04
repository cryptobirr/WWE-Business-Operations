# Prompt: Pros-Cons Analysis

## Purpose
Systematically evaluate a decision by exploring arguments for and against, identifying hidden factors, and arriving at a clear recommendation.

## When to Use
- Facing a binary decision (do X or don't do X)
- Choosing between two clear options
- Need to stress-test a decision you're leaning toward
- Want to uncover factors you might be missing

## Required Inputs
- **Decision:** The choice you're evaluating
- **Context:** Relevant background (timeline, constraints, stakeholders)
- **Current Lean:** Which way you're currently thinking (if any)

---

## The Prompt

```
I need to make a decision and want a rigorous pros-cons analysis.

## The Decision
{{decision_statement}}

## Context
{{relevant_context}}

## My Current Thinking
{{current_lean_and_reasoning}}

Please provide:

1. **Pros** (arguments in favor)
   - List each pro with a brief explanation
   - Rate each: High / Medium / Low impact

2. **Cons** (arguments against)
   - List each con with a brief explanation
   - Rate each: High / Medium / Low impact

3. **Hidden Factors** (things I might not be considering)
   - What assumptions am I making?
   - What second-order effects might occur?
   - What would someone arguing the opposite say?

4. **Key Questions** (what would change the analysis)
   - What information, if I had it, would make this decision clear?

5. **Recommendation**
   - Based on the analysis, what would you recommend?
   - What's your confidence level (High / Medium / Low)?
   - What would need to be true for this recommendation to be wrong?
```

---

## Example Usage

### Input

**Decision:** Should I raise prices by 20% across all products?

**Context:**
- Current revenue: $15K/month
- 200 active customers
- Haven't raised prices in 2 years
- Costs have increased 15% in that time
- No major competitors have entered the market

**Current Lean:** I think I should do it, but worried about customer backlash

### Output

> ## Pros (Arguments for Raising Prices)
>
> 1. **Restores margins eroded by cost increases** — High impact
>    You've absorbed 15% cost increase; 20% raise recoups this plus adds buffer
>
> 2. **Signals product value** — Medium impact
>    Price often serves as quality signal; staying too low can hurt perceived value
>
> 3. **Funds future investment** — High impact
>    Additional revenue can fund product improvements, support, or growth
>
> 4. **Tests price elasticity** — Medium impact
>    You'll learn how sensitive customers really are
>
> ## Cons (Arguments Against)
>
> 1. **Customer churn risk** — Medium impact
>    Some customers will leave; question is how many and which ones
>
> 2. **Competitive opening** — Low impact
>    You mentioned no new competitors, but a price increase could attract them
>
> 3. **Timing sensitivity** — Medium impact
>    If customers are also experiencing cost pressures, they may be less tolerant
>
> 4. **Relationship friction** — Low impact
>    Even customers who stay may have reduced goodwill
>
> ## Hidden Factors
>
> **Assumptions you're making:**
> - That all customers value the product equally (consider tiered pricing instead)
> - That a 20% increase is the right number (why not 15%? 25%?)
>
> **Second-order effects:**
> - Higher prices attract higher-quality customers who churn less
> - Customers who leave were likely low-value and high-maintenance
>
> **Counter-argument:**
> - "You should increase value before increasing prices to justify the change"
>
> ## Key Questions
>
> 1. What's your customer distribution by value? (Would losing bottom 20% hurt or help?)
> 2. Have you tested this with a subset of customers first?
> 3. What's the competitive price for comparable solutions?
>
> ## Recommendation
>
> **Yes, raise prices—but consider a phased approach.**
>
> - Confidence: Medium-High
> - Suggested execution:
>   - Grandfather existing customers at current price for 3-6 months
>   - Raise prices immediately for new customers
>   - Communicate value clearly in the announcement
>   - Use this as an opportunity to announce an improvement
>
> **What would change this:** If customer research reveals high price sensitivity or if a funded competitor is about to enter the market.

---

## Variations

### Quick Version
```
Help me think through: {{decision}}
What are the 3 strongest arguments for, 3 strongest against, and what's your gut recommendation?
```

### Devil's Advocate Version
```
I've decided to {{decision}}. Play devil's advocate and give me the 5 strongest reasons this might be wrong.
```

### Reversibility Lens
```
I'm considering {{decision}}. 
How reversible is this decision? (1-10)
What would it cost to undo it later?
Should reversibility change how much analysis I do before deciding?
```

---

## Tips

1. **Be honest about your lean** — Sharing your current thinking helps get more useful counter-arguments
2. **Provide enough context** — The more specific, the less generic the output
3. **Use the "Key Questions" section** — Often the best insight is knowing what you don't know
4. **Don't over-analyze** — Highly reversible decisions need less analysis; use the quick version
