# Zoom-Out Review Standard

The Zoom-Out review assesses proposals from a high-altitude, architectural perspective with a strong bias toward minimalism, simplicity, and reuse.

## Core Evaluation Dimensions

1. **Context Sufficiency & Root Problem**:
   - Does the document clearly state the problem being solved?
   - Is it solving the root cause, or merely patching symptoms?

2. **YAGNI (You Aren't Gonna Need It)**:
   - Does the design introduce speculative abstractions, unused configuration parameters, or premature generalizations?
   - Can 90% of the value be achieved with 10% of the proposed complexity?

3. **Codebase & Ecosystem Reuse**:
   - Are there existing internal utilities, services, or standard library features that already solve this?
   - Is the proposal reinventing existing components?

4. **Inventive Contradictions (TRIZ)**:
   - Does the proposal resolve architectural contradictions through separation in space, time, or condition?
   - Does it compromise one critical quality (e.g. performance) to achieve another without justification?

5. **Anti-Weeds**:
   - Is the proposal bogged down in low-level helper functions, loops, or pseudocode instead of high-level interfaces and invariants?

## Severity Grading
- 🔴 **Blocker**: Severe YAGNI bloat, solving the wrong problem, or introducing architectural dead-ends.
- 🟡 **Major**: Unnecessary abstractions or missed existing component reuse opportunities.
- 🟢 **Nit**: Scope boundary clarifications or minor simplification suggestions.
