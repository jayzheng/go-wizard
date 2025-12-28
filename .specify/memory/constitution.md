<!--
Sync Impact Report - Constitution Update
Version: [NONE] → 1.0.0 (INITIAL)
Bump Rationale: Initial constitution ratification for GoWizard project

Modified Principles: N/A (initial creation)
Added Principles:
  1. Component Modularity
  2. API-First Design
  3. Multi-Platform Parity
  4. Test-First Development (NON-NEGOTIABLE)
  5. Integration Testing
  6. Code Review Required
  7. Observability Required
  8. Simplicity/YAGNI
  9. Security Standards

Added Sections:
  - Security & Compliance
  - Development Workflow
  - Governance

Removed Sections: N/A (initial creation)

Templates Requiring Updates:
  ✅ .specify/templates/plan-template.md - Reviewed, compatible
  ✅ .specify/templates/spec-template.md - Reviewed, compatible
  ✅ .specify/templates/tasks-template.md - Reviewed, compatible
  ✅ .specify/templates/checklist-template.md - Assumed compatible
  ✅ .specify/templates/agent-file-template.md - Assumed compatible
  ✅ .claude/commands/*.md - Reviewed, no agent-specific references need updating

Follow-up TODOs: None
-->

# GoWizard Constitution

## Core Principles

### I. Component Modularity

Every feature MUST be built with clear separation of concerns and reusable components.
Components MUST be self-contained, independently testable, and have well-defined boundaries.
No monolithic code; prefer composition over inheritance. Each component MUST have a single,
clear purpose and MUST NOT contain organizational-only abstractions.

**Rationale**: Modularity enables parallel development, easier testing, better maintainability,
and allows teams to work independently on different parts of the system without conflicts.

### II. API-First Design

Backend APIs MUST be designed and documented before frontend implementation begins.
All service contracts MUST be defined upfront using OpenAPI/Swagger or equivalent.
Contract-driven development is mandatory; API changes MUST be versioned and communicated.
Frontend and mobile teams MUST develop against stable, documented API contracts.

**Rationale**: API-first approach enables parallel development of web and mobile clients,
ensures consistency across platforms, and provides clear contracts that prevent integration
issues late in development.

### III. Multi-Platform Parity

GoWizard MUST maintain feature parity between Web and Android applications. New features
MUST be implemented for both platforms unless explicitly scoped otherwise. Platform-specific
features MUST be justified and documented. Shared business logic MUST reside in the backend
API, not duplicated across clients.

**Rationale**: Users expect consistent experiences regardless of platform. Maintaining parity
prevents fragmentation, reduces support burden, and ensures all users have access to the
same capabilities.

### IV. Test-First Development (NON-NEGOTIABLE)

Test-Driven Development (TDD) is MANDATORY for all code. Tests MUST be written before
implementation. The red-green-refactor cycle MUST be strictly enforced:
1. Write test that fails (RED)
2. Get user/stakeholder approval on test scenarios
3. Write minimal code to pass (GREEN)
4. Refactor while keeping tests green (REFACTOR)

No implementation without failing tests first. No exceptions.

**Rationale**: TDD ensures code correctness, prevents regressions, improves design by
forcing testability, and creates living documentation of expected behavior. This is
non-negotiable because quality and reliability are fundamental to GoWizard's success.

### V. Integration Testing

Critical user paths MUST have integration tests. Focus areas requiring integration tests:
- New API contracts and endpoints
- Changes to existing API contracts
- Cross-platform communication (Web ↔ API, Android ↔ API)
- Shared data schemas and migrations
- Authentication and authorization flows
- End-to-end critical user journeys

Unit tests alone are insufficient for distributed systems.

**Rationale**: Integration tests verify that components work together correctly, catch
issues that unit tests miss, and ensure the system functions as a whole. They are essential
for multi-platform applications where coordination across boundaries is critical.

### VI. Code Review Required

All code changes MUST be reviewed by at least one other developer before merging. Reviews
MUST verify:
- Tests exist and pass
- Code follows established patterns
- Security best practices are followed
- Documentation is updated
- Constitution compliance

Direct commits to main/master branches are PROHIBITED.

**Rationale**: Code review catches bugs early, shares knowledge across the team, maintains
code quality standards, and ensures multiple people understand each part of the system.

### VII. Observability Required

All services MUST implement structured logging. Critical operations MUST be logged with
appropriate context (user ID, request ID, timestamps). Errors MUST be logged with full
stack traces and diagnostic information. Text-based input/output ensures debuggability.
Monitoring and metrics MUST be implemented for production services.

**Rationale**: Observability is essential for debugging production issues, understanding
system behavior, and maintaining reliability. Without proper logging and monitoring,
diagnosing problems becomes guesswork.

### VIII. Simplicity/YAGNI

Start simple. Build only what is needed now. YAGNI (You Aren't Gonna Need It) principles
MUST guide all design decisions. Premature optimization is PROHIBITED. Premature abstraction
is PROHIBITED. Solve today's problems today; future requirements MUST be justified before
implementation. Three lines of similar code is better than a premature abstraction.

**Rationale**: Simplicity reduces cognitive load, makes code easier to understand and modify,
and prevents over-engineering. Complex systems are harder to maintain, debug, and evolve.

### IX. Security Standards

Security is non-negotiable. All implementations MUST follow these standards:
- Authentication MUST be implemented for protected resources
- Authorization MUST verify user permissions before granting access
- Input validation MUST be performed on all user inputs
- Data in transit MUST be encrypted (HTTPS/TLS)
- Sensitive data at rest MUST be encrypted
- SQL injection, XSS, CSRF, and OWASP Top 10 vulnerabilities MUST be prevented
- Security reviews MUST be conducted for authentication, authorization, and data handling changes

**Rationale**: Security breaches damage user trust, expose liability, and can destroy the
product. Security must be built in from the start, not added later.

## Security & Compliance

### Data Protection

- Personally Identifiable Information (PII) MUST be identified and protected
- Data retention policies MUST be documented and enforced
- User data deletion requests MUST be honored within 30 days
- Third-party data sharing MUST be documented and consented

### Authentication & Authorization

- Passwords MUST be hashed using bcrypt, scrypt, or Argon2
- Multi-factor authentication (MFA) SHOULD be supported for sensitive operations
- Session tokens MUST expire and be invalidated on logout
- API keys and secrets MUST NOT be committed to version control
- Role-based access control (RBAC) MUST be implemented for admin functions

### Incident Response

- Security incidents MUST be documented and reviewed
- Critical vulnerabilities MUST be patched within 48 hours of discovery
- Post-incident reviews MUST be conducted to prevent recurrence

## Development Workflow

### Branching Strategy

- Main branch MUST always be deployable
- Feature branches MUST be created from main: `<issue-number>-feature-name`
- Branches MUST be short-lived (< 7 days preferred)
- Merge conflicts MUST be resolved before code review

### Testing Gates

- All tests MUST pass before code review
- Code coverage SHOULD NOT decrease (enforce baseline)
- Integration tests MUST pass for critical paths
- Performance benchmarks MUST NOT regress without justification

### Deployment

- Deployments MUST be automated via CI/CD pipeline
- Staging environment MUST mirror production configuration
- Rollback procedures MUST be documented and tested
- Database migrations MUST be reversible

## Governance

This constitution supersedes all other development practices and guidelines. When conflicts
arise between this constitution and other documentation, the constitution takes precedence.

### Amendment Process

1. Proposed amendments MUST be documented with rationale
2. Amendments MUST be reviewed and approved by project leads
3. Major changes require a migration plan for existing code
4. Version number MUST be incremented according to semantic versioning:
   - MAJOR: Backward incompatible governance/principle removals or redefinitions
   - MINOR: New principle/section added or materially expanded guidance
   - PATCH: Clarifications, wording, typo fixes, non-semantic refinements

### Compliance

- All pull requests MUST verify compliance with core principles
- Constitution violations MUST be justified in the "Complexity Tracking" section of
  implementation plans (see plan-template.md)
- Regular compliance reviews SHOULD be conducted quarterly

### Versioning

This constitution follows semantic versioning. Each amendment updates the version number
and the "Last Amended" date. The original "Ratified" date remains unchanged to track the
constitution's age.

**Version**: 1.0.0 | **Ratified**: 2025-12-19 | **Last Amended**: 2025-12-19
