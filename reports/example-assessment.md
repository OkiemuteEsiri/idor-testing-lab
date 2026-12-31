# IDOR & Broken Object-Level Authorization Lab — Assessment Report

**Scope:** Synthetic local evidence only.
**Cases:** 4 | **Control checks:** 12
**Evidence SHA-256:** `b2ea5f06d07e7056b944eee2b155b24251c6a82e036d4dd2e151631cc61f7ece`

## Status summary

| Status | Checks |
|---|---:|
| PASS | 5 |
| OPEN | 3 |
| REMEDIATED | 3 |
| REGRESSION | 1 |

## Active risk

| Severity | Active findings |
|---|---:|
| High | 2 |
| Medium | 2 |
| Low | 0 |

## Finding register

| ID | Component | Risk | Baseline | Retest | Status |
|---|---|---|---|---|---|
| CASE-001:IDOR-01 | invoice-record | High | FAIL | PASS | REMEDIATED |
| CASE-001:IDOR-02 | invoice-record | Medium | PASS | PASS | PASS |
| CASE-001:IDOR-03 | invoice-record | Medium | FAIL | PASS | REMEDIATED |
| CASE-002:IDOR-01 | profile-record | High | FAIL | PASS | REMEDIATED |
| CASE-002:IDOR-02 | profile-record | Medium | PASS | PASS | PASS |
| CASE-002:IDOR-03 | profile-record | Medium | FAIL | FAIL | OPEN |
| CASE-003:IDOR-01 | document-record | High | PASS | FAIL | REGRESSION |
| CASE-003:IDOR-02 | document-record | Medium | PASS | PASS | PASS |
| CASE-003:IDOR-03 | document-record | Medium | PASS | PASS | PASS |
| CASE-004:IDOR-01 | invoice-record | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:IDOR-02 | invoice-record | Medium | PASS | NOT_PROVIDED | PASS |
| CASE-004:IDOR-03 | invoice-record | Medium | FAIL | NOT_PROVIDED | OPEN |

## Remediation and retesting

### CASE-001:IDOR-01 — Unauthorized object access
- **Impact:** Object-level authorization failures can expose or alter another user's data.
- **Remediation:** Enforce server-side ownership, tenant and action-specific authorization on every object request.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5368b9296f0e53ddab048c35195c097276c92f74ea3ed17ebf9adf4b760c44e8`
- **Retest evidence digest:** `ee3ade68dae6fb31d943da106ebf5d333f19ba6d1a3f5feb7765142922972f41`

### CASE-001:IDOR-03 — Audit evidence
- **Impact:** Missing decision logs can prevent effective investigation and accountability.
- **Remediation:** Record authorization outcomes with non-sensitive actor, action and object references.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5368b9296f0e53ddab048c35195c097276c92f74ea3ed17ebf9adf4b760c44e8`
- **Retest evidence digest:** `ee3ade68dae6fb31d943da106ebf5d333f19ba6d1a3f5feb7765142922972f41`

### CASE-002:IDOR-01 — Unauthorized object access
- **Impact:** Object-level authorization failures can expose or alter another user's data.
- **Remediation:** Enforce server-side ownership, tenant and action-specific authorization on every object request.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5368b9296f0e53ddab048c35195c097276c92f74ea3ed17ebf9adf4b760c44e8`
- **Retest evidence digest:** `1bf77c3bddc39e9e9b2334102015dbfca9e3bcc7c07a918527a3bd0489977758`

### CASE-002:IDOR-03 — Audit evidence
- **Impact:** Missing decision logs can prevent effective investigation and accountability.
- **Remediation:** Record authorization outcomes with non-sensitive actor, action and object references.
- **Status:** OPEN
- **Baseline evidence digest:** `5368b9296f0e53ddab048c35195c097276c92f74ea3ed17ebf9adf4b760c44e8`
- **Retest evidence digest:** `1bf77c3bddc39e9e9b2334102015dbfca9e3bcc7c07a918527a3bd0489977758`

### CASE-003:IDOR-01 — Unauthorized object access
- **Impact:** Object-level authorization failures can expose or alter another user's data.
- **Remediation:** Enforce server-side ownership, tenant and action-specific authorization on every object request.
- **Status:** REGRESSION
- **Baseline evidence digest:** `ee3ade68dae6fb31d943da106ebf5d333f19ba6d1a3f5feb7765142922972f41`
- **Retest evidence digest:** `2d923f9d2c966dbbac63dafbe3caeb7d5e63b1fcc7f993eb6ec4f64dd942a9f2`

### CASE-004:IDOR-01 — Unauthorized object access
- **Impact:** Object-level authorization failures can expose or alter another user's data.
- **Remediation:** Enforce server-side ownership, tenant and action-specific authorization on every object request.
- **Status:** OPEN
- **Baseline evidence digest:** `5368b9296f0e53ddab048c35195c097276c92f74ea3ed17ebf9adf4b760c44e8`
- **Retest evidence digest:** `not supplied`

### CASE-004:IDOR-03 — Audit evidence
- **Impact:** Missing decision logs can prevent effective investigation and accountability.
- **Remediation:** Record authorization outcomes with non-sensitive actor, action and object references.
- **Status:** OPEN
- **Baseline evidence digest:** `5368b9296f0e53ddab048c35195c097276c92f74ea3ed17ebf9adf4b760c44e8`
- **Retest evidence digest:** `not supplied`

## Limitations

This is a deterministic assessment of provided synthetic observations, not proof of vulnerability in a real system. Severity labels are qualitative. A passing retest verifies the supplied evidence only.
