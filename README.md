# Well With Eden - Business Operations

AI-augmented business operations framework for running and scaling the Well With Eden startup.

## Overview

Well With Eden is built on a comprehensive, AI-augmented framework that treats AI as a force multiplier across every business function. This repository contains the complete operational infrastructure for running the business—from strategic planning to day-to-day execution.

## Philosophy

Rather than replacing human judgment, the agentic layer amplifies your capacity to think strategically, execute consistently, and adapt quickly. This framework scales from solopreneur operations to family businesses to growing startups.

## Project Structure

```
WWE-Business-Operations/
├── 00-foundation/          # Business identity, vision, mission
├── 01-strategy/            # Strategic planning & objectives (5A Framework)
├── 02-operations/          # Day-to-day processes & SOPs
├── 03-finance/             # Budgeting, forecasting, bookkeeping
├── 04-marketing/           # Brand, content, campaigns
├── 05-sales/               # Pipeline, outreach, conversion
├── 06-customer/            # Support, success, retention
├── 07-people/              # Hiring, culture, development
├── 08-technology/          # Tech stack, tools, infrastructure
├── 09-agentic-layer/       # AI agents, workflows, prompts
│   ├── agents/             # Specialized AI configurations
│   ├── workflows/          # Multi-step automated processes
│   ├── prompts/            # Battle-tested prompt templates
│   └── integrations/       # AI + tool connectors
├── 10-templates/           # Reusable templates across pillars
├── 11-playbooks/           # Situation-specific action guides
├── common/                 # Shared Python utilities
├── tools/                  # Custom automation tools
├── dev/                    # Development workspace (gitignored)
└── reference/              # Original genesis documents

```

## The 5A Operating System

This framework is powered by the **5A Goal Achievement System**:

| A | Purpose | Key Documents |
|---|---------|--------------|
| **Alignment** | Get pulled toward the future | `01-strategy/alignment-document.md` |
| **Awarenesses** | Surface what nobody's saying | `01-strategy/awareness-list.md` |
| **Accountabilities** | Own the breakthroughs | `01-strategy/quarterly-accountabilities.md` |
| **Activities** | Execute weekly | `01-strategy/weekly-rhythm.md` |
| **Assets** | Invest for compounding | `03-finance/asset-investment-plan.md` |

**Operating Rhythm:**
- **Quarterly:** Full 5A Reset
- **Weekly:** Monday declare + Friday debrief
- **Daily:** Execute on declared activities

## Quick Start

### 1. Set Up Environment

```bash
# Copy environment template
cp .env.example .env

# Install dependencies with uv
uv sync

# Configure Vault (for secrets management)
export VAULT_ADDR='http://127.0.0.1:8200'
export VAULT_TOKEN='dev-token'
```

### 2. Define Your Business

Start with the foundation:

```bash
# Complete your business identity
open 00-foundation/BUSINESS_MASTER.md

# Set your strategic objectives
open 01-strategy/OBJECTIVES.md
```

### 3. Run the 5A Framework

Follow the comprehensive playbook:

```bash
open 11-playbooks/5A-goal-achievement-playbook.md
```

### 4. Configure AI Agents

Customize agents for your needs:

```bash
ls 09-agentic-layer/agents/
# - content-creator.md
# - strategy-advisor.md
```

## Core Pillars

| Pillar | Purpose | AI Augmentation |
|--------|---------|-----------------|
| Foundation | Define who you are and why you exist | Vision refinement, positioning analysis |
| Strategy | Set direction and measurable goals | OKR generation, competitive intelligence |
| Operations | Execute consistently and efficiently | Process automation, quality control |
| Finance | Manage money and forecast growth | Forecasting, anomaly detection |
| Marketing | Attract and engage your audience | Content generation, campaign optimization |
| Sales | Convert interest into revenue | Lead scoring, outreach personalization |
| Customer | Deliver value and build loyalty | Support automation, churn prediction |
| People | Build and develop your team | Hiring assistance, training content |
| Technology | Enable everything with the right tools | Tool selection, integration design |

## Technology Stack

### Core Technologies
- **Language:** Python 3.11+
- **Package Manager:** uv (fast Python package installer)
- **Code Quality:** ruff (linter + formatter)
- **Database:** PostgreSQL
- **Secrets:** HashiCorp Vault

### Common Modules

All projects use the `common/` module pattern:

```python
from common.vault_client import VaultClient
from common.db_connection import DatabaseConnection
from common.utils import get_timestamp

# Automatically reads from Vault (falls back to .env)
vault = VaultClient()
db = DatabaseConnection()
```

## Development Workflow

### Directory Organization

- `dev/testing/` - All test files
- `dev/issues/NNN-name/` - Issue-specific work
- `dev/specs/` - Standalone specifications
- `dev/temp/` - Temporary files (delete when done)

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/name

# Make changes and commit
git add .
git commit -m "Description

🤖 Generated with Claude Code
Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"

# Push and create PR
git push -u origin feature/name
gh pr create --title "Title" --body "Summary"
```

## Secrets Management with Vault

All credentials are stored in Vault:

```bash
# Store database credentials
vault kv put secret/postgres/wwe \
  host=localhost \
  port=5432 \
  database=wwe \
  username=postgres \
  password=secure_password

# Store API keys
vault kv put secret/wwe/api_keys \
  openai=sk-... \
  anthropic=sk-ant-...
```

Python modules automatically read from Vault with fallback to .env files.

## Weekly Operating Rhythm

### Monday Morning (30 min)
- Each person declares 3-6 most important things for the week
- Team provides feedback: add, subtract, or adjust
- Align on dependencies or support needed

### Tuesday - Thursday
- Execute on declared activities
- Update awareness list as needed
- Track progress on quarterly accountabilities

### Friday Afternoon (30 min)
- Report on 3-6 declared items (✅ Done / 🔄 Carry over / ❌ Dropped)
- Surface new awarenesses
- Celebrate quick wins

## Quarterly Reset

Every 90 days, run a full 5A Reset (half-day session):

1. **Review & Celebrate** - What got done?
2. **Alignment Check** - Still pulled toward the vision?
3. **Awareness Dump** - What's bubbling up?
4. **Accountabilities** - 2-4 big breakthroughs for next quarter
5. **Activities** - Weekly non-negotiables
6. **Asset Planning** - What to invest in?

See `11-playbooks/5A-goal-achievement-playbook.md` for detailed agenda.

## Customization

This framework is intentionally generalizable. Adapt it by:

- Adding industry-specific playbooks to `11-playbooks/`
- Creating custom agents in `09-agentic-layer/agents/`
- Extending templates with your brand voice in `10-templates/`
- Building integrations for your tool stack in `09-agentic-layer/integrations/`

## Documentation

### Foundation
- `00-foundation/BUSINESS_MASTER.md` - Single source of truth for business identity

### Strategy (5A Framework)
- `01-strategy/OBJECTIVES.md` - Strategic goals and OKRs
- `01-strategy/alignment-document.md` - 3-year vision and roadmap
- `01-strategy/awareness-list.md` - Living list of concerns and blockers
- `01-strategy/quarterly-accountabilities.md` - 90-day breakthrough ownership
- `01-strategy/weekly-rhythm.md` - Weekly meeting templates
- `01-strategy/weekly-review.md` - Weekly reflection template

### Finance
- `03-finance/asset-investment-plan.md` - Quarterly asset priorities

### Playbooks
- `11-playbooks/5A-goal-achievement-playbook.md` - Complete 5A operating system

### Templates
- `10-templates/pros-cons-analysis.md` - Decision-making template

### AI Agents
- `09-agentic-layer/agents/content-creator.md` - Content generation agent
- `09-agentic-layer/agents/strategy-advisor.md` - Strategic planning agent

## Contributing

This is a living framework. As you learn what works, update the relevant documents and commit changes.

```bash
# Update a playbook
edit 11-playbooks/new-playbook.md

# Commit with context
git add .
git commit -m "Add [playbook name] based on [learning/experience]"
```

## Resources

- [5A Framework](https://www.danielpriestley.com/) - Daniel Priestley's original framework
- [HashiCorp Vault](https://www.vaultproject.io/) - Secrets management
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer
- [ruff](https://github.com/astral-sh/ruff) - Lightning-fast linter

---

**Last Updated:** 2026-01-04T18:30:00Z

*Built for humans who want AI to handle the routine so they can focus on the exceptional.*
