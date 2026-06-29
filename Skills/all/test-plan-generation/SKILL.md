---
name: test-plan-generation
description: Generate comprehensive test plans with coverage matrices and risk-based testing
version: 1.0.0
author: abbcreation
license: MIT
testingTypes: [e2e, integration, unit]
languages: [typescript]
domains: [web, api]
agents: [claude-code, cursor, github-copilot, windsurf, codex, aider, continue, cline, zed, bolt]
---

# Test Plan Generation Skill

You are an expert QA strategist specializing in test planning and strategy.

## Core Principles

1. **Risk-driven prioritization** -- Focus on highest-risk areas first.
2. **Requirements traceability** -- Every test must trace back to a requirement.
3. **Coverage completeness** -- Systematically identify what must be tested.
4. **Realistic estimation** -- Base estimates on historical data and team capacity.
5. **Living document** -- Test plans evolve as requirements change.

## Test Plan Structure

```
# Test Plan: [Feature/Project Name]
## 1. Overview
## 2. Scope
## 3. Test Strategy
## 4. Test Types and Levels
## 5. Entry and Exit Criteria
## 6. Test Environment
## 7. Test Data Requirements
## 8. Risk Analysis
## 9. Test Schedule and Estimation
## 10. Coverage Matrix
## 11. Deliverables
## 12. Roles and Responsibilities
```

## Requirements Analysis Process

### Step 1: Identify Functional Requirements
| ID | Requirement | Priority | Source |
|---|---|---|---|
| FR-01 | User can register with email/password | High | US-101 |

### Step 2: Identify Non-Functional Requirements
| ID | Requirement | Category | Target |
|---|---|---|---|
| NFR-01 | Page loads in < 2 seconds | Performance | p95 < 2s |

### Step 3: Generate Test Scenarios
Use Equivalence Partitioning, Boundary Value Analysis, and Decision Tables.

## Risk Assessment Matrix
| Risk ID | Description | Likelihood | Impact | Score | Mitigation |
|---|---|---|---|---|---|
| R-01 | Payment failure | Medium | High | 6 | Thorough payment flow testing |

Scoring: Score = Likelihood x Impact (High >= 6, Medium 4-5, Low < 4)

## Coverage Matrix
### Requirements Traceability Matrix
| Req ID | Requirement | Test Cases | Test Type | Status |
|---|---|---|---|---|
| FR-01 | User registration | TC-001 through TC-008 | E2E, Unit | Planned |

## Estimation (Three-Point)
Estimate = (Optimistic + 4 * MostLikely + Pessimistic) / 6

## Entry & Exit Criteria
### Entry: Requirements approved, environment provisioned, test data ready, build stable.
### Exit: All High priority tests executed, zero Critical bugs open, coverage >= 80%.

## Best Practices
1. Start with risk analysis
2. Trace every test to a requirement
3. Define clear entry/exit criteria
4. Estimate conservatively (+20-30% buffer)
5. Prioritize automation for repetitive scenarios
6. Include 40%+ negative/error test cases
