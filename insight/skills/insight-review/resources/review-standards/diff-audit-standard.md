# Diff-to-Plan Audit Standard

This standard defines the evaluation criteria for comparing Git code implementations against approved Insight feature plans.

## 1. Spec Compliance & Requirements Coverage
- **Complete Fulfillment**: Every `[REQ-xx]` declared in `plan.md` must be implemented in the diff with concrete logic and tests.
- **Unimplemented Requirements**: Any planned requirement missing or merely stubbed without execution is a 🔴 **Blocker**.
- **Scope Creep**: Unplanned features, endpoints, or dependencies outside `plan.md` targets are 🟡 **Major** deviations (or 🔴 **Blockers** if breaking module boundaries).

## 2. Architectural Invariants & Boundary Isolation
- **Invariant Adherence**: Every `[ARCH-xx]` invariant in `plan.md` is strictly enforced. Any violation (e.g. bypassing a repository layer, using raw float calculations) is a 🔴 **Blocker**.
- **Boundary Isolation**: Code must not import internal packages across disallowed boundary borders documented in `.insight/bootstrap/` dossiers (or `.insight/architecture/boundaries.json` if present).

## 3. Security & Secret Protection
- **Zero Secrets**: Any hardcoded API key, token, private key, or password is a 🔴 **Blocker**.
- **Input Sanitization**: Unsanitized parameters routed to SQL queries, shell commands, or HTML templates are 🔴 **Blockers**.

## 4. Code Quality & Standards
- **Coding Conventions**: Conformance to `.insight/standards/coding-conventions.md` when present, or repository linter/formatter configs and existing module idioms.
- **Naming & Formatting**: Consistent kebab-case or camel-case naming idioms per language standards. Minor style slips are 🟢 **Nits**.
