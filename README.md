# Playwright AI QA Framework (2027 Multi-Agent Edition)

A modern, end-to-end **Python + Playwright** test automation framework designed as a **multi-agent QA engineering team**. Every folder, module, and commit is owned by a named QA agent with an Employee ID, role, and skill set.

## Target Application
- **App:** [SauceDemo](https://www.saucedemo.com) (deterministic e-commerce demo for Login, Inventory, Cart & Checkout E2E testing)

## Multi-Agent QA Team Roster

| Employee ID | Agent Name | Role | Owned Paths | Primary Skills |
|---|---|---|---|---|
| `QA-001` | **Aarav Mehta** | Lead Framework Architect | `README.md`, `pyproject.toml`, `.gitignore`, `CODEOWNERS`, `agents/` | Architecture, Packaging, Governance, Routing |
| `QA-002` | **Maya Patel** | Config & Secrets Engineer | `src/config/`, `configs/`, `.env.example` | Pydantic Settings, Environment, Secrets Hygiene |
| `QA-003` | **Liam O'Connor** | Core Base Layer Engineer | `src/core/` | Playwright BasePage, Smart Waits, Structured Logging, Artifacts |
| `QA-004` | **Priya Nair** | Page Object Model Engineer | `src/pages/`, `src/components/` | POM Design, Resilient Locators, Accessibility Selectors |
| `QA-005` | **Noah Kim** | Test Automation Engineer | `tests/`, `test_data/` | pytest, Fixtures, E2E Flows, Smoke/Regression Suites |
| `QA-006` | **Zara Chen** | AI Testing & Agent Engineer | `src/ai/`, `tests/ai/` | AI Self-Healing Locators, Failure Triage Agent, DOM Anomaly Checks |
| `QA-007` | **Lucas Silva** | DevOps & CI/CD Engineer | `.github/`, `Jenkinsfile`, `Dockerfile`, `docker-compose.yml`, `scripts/` | GitHub Actions, Jenkins, Docker, Allure/HTML Reports |

## Commit Governance
Every commit strictly identifies its agent author:
```text
[QA-XXX] [Agent Name] <type>(<scope>): <summary>
```
And uses Git author metadata: `<Agent Name> (<QA-XXX>) <qa-xxx@qa-team.local>`.

To route a new feature or enhancement to the right existing agent (or onboard a new one):
```bash
python -m agents.router "add self-healing locator fallback for checkout"
python -m agents.router --list
```

## Quick Start (Local)
```bash
cp .env.example .env   # Fill in local credentials (NEVER commit .env)
python -m pip install -e ".[dev]"
python -m playwright install chromium
pytest -m smoke
```

## CI/CD & Secrets Policy
- **Local:** `.env` (git-ignored)
- **GitHub Actions:** Repository Secrets (`SAUCE_USERNAME`, `SAUCE_PASSWORD`, `AI_API_KEY`)
- **Jenkins:** Credentials Binding plugin (`sauce-username`, `sauce-password`, `ai-api-key`)
- **AI Testing:** Works out-of-the-box in deterministic local mode (zero paid API keys required). When `AI_API_KEY` is supplied, it can be extended to live LLM triage.
