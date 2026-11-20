# Comprehension Review Standard

The Comprehension review evaluates documents through the lens of a **Naive Reader** who possesses domain knowledge but zero insider or conversational context.

## Core Evaluation Dimensions

1. **Self-Containment & Zero Assumed Knowledge**:
   - Can an external engineer read this document and understand the full system without reading previous chat logs or PR threads?
   - Are terms, acronyms, and product identities explicitly defined upon first use?

2. **Paraphrasability**:
   - Can the reader summarize what is proposed in 2-3 clear sentences without confusion?
   - Does the document explain how the proposed solution fits into the existing system?

3. **Ambiguity & Vagueness**:
   - Are there hand-waving assertions (e.g. "runs securely", "fast indexing", "magic resolution")?
   - Are algorithms, formulas, or decision boundaries stated explicitly?

4. **Metaphor Leakage**:
   - Does the document use internal project jargon or colloquialisms as formal specifications?

## Severity Grading
- 🔴 **Blocker**: Undefined core concepts, circular logic, or missing explanations that prevent implementation.
- 🟡 **Major**: Unclear algorithms, undefined metrics, or unexplained architectural transitions.
- 🟢 **Nit**: Typographical errors, minor jargon, or ambiguous phrasing.
