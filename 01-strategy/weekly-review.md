# Workflow: Weekly Business Review

## Purpose
Generate a comprehensive weekly summary that surfaces insights, tracks progress on objectives, and sets priorities for the coming week—reducing the cognitive load of synthesizing information across tools and data sources.

## Trigger
- **When:** Every Friday at 3:00 PM (or Sunday evening for week-ahead planning)
- **How:** Manual prompt or scheduled automation

## Inputs Required
- This week's metrics (revenue, customers, engagement)
- Completed tasks and milestones
- Customer feedback received
- Any notable events or wins
- Current OKR status

---

## Steps

### Step 1: Data Gathering
**Agent/Tool:** Manual input or tool integrations  
**Action:** Collect metrics and qualitative information  
**Output:** Raw data for analysis

```markdown
## This Week's Data

### Metrics
- Revenue: $___
- New customers/users: ___
- Churn: ___
- Key engagement metric: ___

### Completed This Week
- [Task 1]
- [Task 2]
- [Task 3]

### Customer Feedback Highlights
- [Feedback 1]
- [Feedback 2]

### Notable Events
- [Event/Win/Challenge]
```

---

### Step 2: Analysis
**Agent:** Strategy Advisor  
**Action:** Analyze data against objectives  
**Prompt:**

```
Here's my business context:
{{paste_from_business_master}}

Here are my current objectives:
{{paste_current_OKRs}}

Here's this week's data:
{{paste_step_1_output}}

Please provide:
1. Progress assessment on each Key Result (on track / at risk / behind)
2. What's working that I should do more of
3. What's not working that needs attention
4. Any patterns or insights I might be missing
5. Suggested focus areas for next week based on objectives
```

**Output:** Analytical summary with insights

---

### Step 3: Priority Setting
**Agent:** Strategy Advisor  
**Action:** Generate prioritized action items  
**Prompt:**

```
Based on the analysis above and my current objectives, help me set next week's priorities.

Constraints:
- I have approximately [X] hours of focused work time next week
- [Any specific commitments or constraints]

Please suggest:
1. Top 3 priorities (must accomplish)
2. Secondary priorities (if time allows)
3. What I should explicitly NOT do this week
4. One experiment or test to run
```

**Output:** Prioritized action list for next week

---

### Step 4: Documentation
**Agent:** Content Creator or manual  
**Action:** Format into weekly review document  
**Output:** Completed Weekly Review

```markdown
# Weekly Review: Week of [Date]

## Metrics Snapshot
| Metric | Last Week | This Week | Δ | Target |
|--------|-----------|-----------|---|--------|
| Revenue | $X | $X | +X% | $X |
| Customers | X | X | +X | X |
| [Key Metric] | X | X | +X% | X |

## OKR Progress
- **Objective 1:** [Status] - [Brief update]
- **Objective 2:** [Status] - [Brief update]
- **Objective 3:** [Status] - [Brief update]

## Wins
- [Win 1]
- [Win 2]

## Challenges
- [Challenge 1]: [What we're doing about it]

## Insights
- [Key insight or pattern noticed]

## Next Week's Focus
1. **[Priority 1]** - [Why this matters now]
2. **[Priority 2]** - [Why this matters now]
3. **[Priority 3]** - [Why this matters now]

## Experiment to Run
[One small test to learn something]

## Explicitly NOT Doing
- [Thing I'm intentionally deprioritizing]
```

---

## Human Checkpoints

| After Step | Review For | Typical Time |
|------------|------------|--------------|
| Step 2 | Accuracy of analysis, missing context | 5 min |
| Step 3 | Alignment of priorities with energy/capacity | 5 min |
| Step 4 | Final review before sharing/archiving | 2 min |

---

## Outputs
- Weekly Review document (Markdown or preferred format)
- Updated OKR tracker
- Next week's calendar blocks for priorities (optional)

## Frequency
Weekly (every Friday or Sunday)

## Time Investment
- Data gathering: 10-15 minutes
- AI analysis + review: 10-15 minutes
- Priority setting + documentation: 10-15 minutes
- **Total:** 30-45 minutes (vs. 2+ hours manual)

---

## Dependencies
- Access to metrics (dashboard, spreadsheet, or manual)
- Current OKRs document
- Previous week's review (for comparison)

---

## Variations

### Lite Version (15 min)
Skip Step 2 detailed analysis. Go straight from data to priorities with a simpler prompt:

```
Here's what happened this week: [quick summary]
What should I focus on next week to make progress on [primary objective]?
```

### Team Version
Add a section for team updates and include a "share out" step where key points are posted to Slack or sent via email.

---

## Tips

1. **Consistency > Perfection** — A quick review every week beats a thorough review sometimes
2. **Time-box the process** — Set a 45-minute max; done is better than comprehensive
3. **Look for patterns** — Review the last 4 weeks monthly to spot longer-term trends
4. **Celebrate wins** — The wins section isn't fluff; it reinforces what's working
