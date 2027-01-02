# Decision Log

Project: Retail Enterprise Simulation Platform

## DEC-001 — Organizational Scope

- Date: 2026-12-31
- Status: Accepted

### Decision
The initial simulation will be based on a single legal entity,
consisting of one headquarters and 2–3 retail stores.

### Rationale
Establish organizational hierarchy and access control
without introducing multi-entity consolidation complexity
at the initial stage.

### Implications
- One legal entity.
- Headquarters and multiple stores.
- Separate organizational units and profit centers.
- Multi-entity consolidation is reserved for future scope.

## DEC-002 — User Simulation Approach

- Date: 2026-12-31
- Status: Accepted

### Decision
Use multiple predefined user accounts to simulate
different business roles and organizational responsibilities.

### Rationale
Enable realistic role switching and business process
execution without requiring a production-grade
user registration system.

### Implications
- Multiple predefined users.
- Different business roles and permissions.
- Organization-based data access restrictions.
- Backend-enforced RBAC.

## DEC-003 — Business Simulation Timeline

- Date: 2026-12-31
- Status: Accepted

### Decision
The initial business simulation will cover a complete
monthly business cycle, including month-end closing.

### Rationale
Allow end-to-end validation of business transactions,
financial accounting, reconciliation and closing procedures.

### Implications
- Simulated business dates are independent of development dates.
- Transactions are associated with accounting periods.
- Month-end reconciliation and closing are included.
- Period-end adjustments and audit traceability are considered.

## DEC-004 — Development Environment Strategy

- Date: 2027-01-01
- Status: Accepted

### Decision
Use GitHub Codespaces as the primary development environment.
Use a personal computer as an alternative local development environment.

Docker Desktop will not be installed or used on the work computer.

### Rationale
- Docker Desktop is not convenient or available on the work computer.
- GitHub Codespaces has been tested and is accessible.
- Cloud-based development reduces dependency on local IT permissions.

### Implications
- Development environment must be defined through Dev Container configuration.
- Docker Compose should be executable in Codespaces.
- Local development should follow the same configuration where possible.
- Only synthetic data will be used.

## DEC-005 — Profit Center Mapping Strategy

- Date: 2027-01-02
- Status: Confirmed

### Decision
Adopt automatic, effective-dated Store-to-Profit Center mapping as the default mechanism. Resolve mapping based on Business Date and preserve the resolved Profit Center as a transaction snapshot at creation time.

Authorized financial users may perform controlled overrides or corrections, subject to business validation and audit traceability.

### Scope
Initial PoC implements automatic mapping and transaction-level snapshot preservation. Advanced override, approval and historical correction workflows are deferred.
