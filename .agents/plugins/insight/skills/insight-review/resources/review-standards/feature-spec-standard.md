# Feature Specification Review Standard (Design Critique)

The Design Critique review is an adversarial evaluation of architectural integrity, interface contracts, and non-functional requirements.

## Core Evaluation Dimensions

1. **Interface Segregation & SOLID Principles**:
   - Are interfaces focused and segregated? (e.g., separating local operations from remote webhooks).
   - Are Liskov Substitution Principle or contract obligations preserved?

2. **State Machine Completeness & Recovery**:
   - Does every lifecycle state define valid incoming and outgoing transitions?
   - Are error states, rejections, rollbacks, and recovery paths fully handled?

3. **Security, Privacy & Sandboxing**:
   - Are credentials, secret keys, and personal data protected and kept out of VCS?
   - Are cryptographic operations (hashing, signing) specified with exact algorithms and scopes?

4. **Performance & Resource Budgets**:
   - Are latency thresholds, batching limits, and token budgets defined?
   - Are unbounded file writes, diff streams, or memory leaks guarded against?

5. **Structural & Formatting Symmetry**:
   - Does heading hierarchy follow standard template conventions?
   - Are code blocks, schemas, and diagrams syntactically valid?

## Severity Grading
- 🔴 **Blocker**: Security vulnerabilities, architectural deadlocks, or interface contract violations.
- 🟡 **Major**: Incomplete state transitions, unmitigated race conditions, or performance bottlenecks.
- 🟢 **Nit**: Minor diagram styling or formatting inconsistencies.
