---
name: insight-bootstrap
license: Apache-2.0
disable-model-invocation: true
description: >-
  Conduct an automated, comprehensive architectural review of a target solution, codebase,
  or directory tree. Generates a 1:1 structural mirror of comprehensive architecture dossiers
  under .insight/bootstrap/<path>/README.md (with file breakdowns, public APIs, invariants,
  side effects, and Mermaid data-flow diagrams) and repository-map.json without writing any files
  into solution folders.
---

# Insight Solution Architecture Bootstrap (`insight-bootstrap`)

## Overview

This skill conducts an automated, comprehensive architectural review of a target solution or codebase. Unlike legacy tools that pollute source directories with in-place `README.md` files, `insight-bootstrap` preserves source solution folders completely untouched. It establishes a 1:1 structural documentation mirror strictly inside `.insight/bootstrap/<path>/README.md`.

Each generated file is a comprehensive architecture dossier establishing formal component boundaries, file breakdown tables, public API signatures, architectural invariants, side effects, dependencies, Mermaid data-flow diagrams, and verification commands. It also synthesizes `.insight/bootstrap/repository-map.json` to ground subsequent `/insight-plan` and `/insight-review` workflows.

## Inputs

*   **`path`**: The target root directory path to bootstrap (Optional, default: `.`).
*   **`output_dir`**: Target directory where the mirrored documentation tree will be written (Optional, default: `.insight/bootstrap`).
*   **`is_worker`**: Internal parameter. `true` if executing as a worker Sub-Orchestrator (Optional, default: `false`).
*   **`sub_tree_root`**: Internal parameter. The root path of the assigned subtree partition (Optional).

## Execution Constraints (CRITICAL)

1.  **Zero Source Folder Modification (CRITICAL)**: Never create, edit, or delete any file in the target solution or source directories. All generated contracts, dossiers, and indices must be written strictly inside `.insight/bootstrap/` (or the configured `output_dir`).
2.  **No Code Generation**: Strictly limited to architectural documentation and metadata. Do not write or refactor any functional source code.
3.  **VCS Isolation**: Do not perform any version control commits (`git commit`, `git add`). All filesystem writes are local.
4.  **Clean Overwrite Semantics**: On repeated runs, completely regenerate and refresh mirrored documentation files under `.insight/bootstrap/` to reflect the latest codebase reality.
5.  **Mandatory Safety Gate (CRITICAL)**: If discovery identifies more than **15** pruned code subdirectories, you MUST immediately pause and request user approval using the `ask_question` tool before proceeding with full-tree execution or unbounded subagent spawning.

---

## Workflow

### Step 0: Scope Grill-Me Gate (Interactive Scope Probing)

1.  If executing as root orchestrator (`is_worker` is `false` or unset) and the target `path` was not explicitly supplied:
    *   Inspect top-level directories of the workspace (filtering out `.git`, `node_modules`, `dist`, `build`, `.insight`).
    *   Prompt the user using the `ask_question` tool:
        *   `question`: "Which solution parts or directories would you like to bootstrap into architecture dossiers?"
        *   `options`:
            *   `"(Recommended) Entire codebase (all solution parts)"`
            *   `<List discovered top-level source folders, e.g. src/, backend/, lib/>`
            *   `"Specify a custom relative path"`
    *   If the user selects the recommended option or specifies no specific subdirectories, default to the entire solution root (`path: "."`).
    *   If the user selects a specific subdirectory or enters a custom path, set `path` to the selected target.

---

### Step 1: Ecosystem & Verification Discovery

1.  Inspect the repository root and target path for build and package manifests:
    *   Node.js / TypeScript: `package.json` -> `npm test` (or `pnpm test` / `yarn test`)
    *   Rust: `Cargo.toml` -> `cargo test`
    *   Go: `go.mod` -> `go test ./...`
    *   Python: `pyproject.toml` / `pytest.ini` / `setup.py` -> `pytest`
    *   C/C++ / Make: `Makefile` -> `make test`
    *   Bazel: `BUILD` / `BUILD.bazel` -> `bazel test //...`
    *   None found: `<test-command>`
2.  Record discovered test and lint commands as `VerificationCommand`.
3.  Check if optional `.insight/standards/` or `.insight/architecture/` baseline files exist and note them for downstream planning/auditing.

---

### Step 2: Startup Branching Control

1.  Check the `is_worker` input parameter.
2.  If `is_worker` is `true`, jump directly to **Step 5: Sub-Orchestrator Worker Flow** for the assigned `sub_tree_root`.
3.  If `is_worker` is `false` or unset, proceed as Root Orchestrator to **Step 3: Scoping & Safety Gate**.

---

### Step 3: Scoping & Safety Gate (Root Orchestrator)

1.  **Incremental BFS Discovery**: Map the target `path` tree level-by-level (BFS):
    *   Ignore hidden/system directories (`.git`, `.antigravity`, `node_modules`, `venv`, `dist`, `build`, `.insight`).
    *   Respect `.gitignore` and `.insightignore` patterns.
    *   Preserve package and build manifests.

2.  **Safety Gate & Approval**:
    *   If total running count of discovered directories exceeds **15**, pause immediately and call `ask_question`:
        *   `question`: "The target directory tree contains more than 15 subdirectories. Do you want to proceed with full-tree architecture bootstrapping?"
        *   `options`: `["(Recommended) Yes, proceed with full tree bootstrapping", "No, abort execution"]`
    *   Wait for user confirmation before continuing.

3.  **Bottom-up Post-Pruning Pass**:
    *   Filter out non-code directories (containing no recognized source files: `.ts`, `.js`, `.py`, `.go`, `.rs`, `.java`, `.cpp`, `.c`, `.h`, `.cs`, `.proto`, `.sql`, etc.).
    *   Exclude test-only directories (`tests/`, `testdata/`, `__tests__/`).
    *   Retain intermediate directories only if they contain child directories with source code.

4.  Proceed to **Step 4: Execution Strategy Selection**.

---

### Step 4: Execution Strategy Selection (Root Orchestrator)

1.  **Direct Execution (Pruned Directory Count <= 5)**:
    *   Execute bottom-up documentation directly in the current thread.
    *   Jump to **Step 5: Sub-Orchestrator Worker Flow**, then proceed to **Step 6: Root Compilation & Termination**.

2.  **Parallel Subagent Swarm (Pruned Directory Count > 5)**:
    *   Partition the discovered directories into 3–4 balanced subtree branches.
    *   For each partition root, spawn a subagent:
        *   Subagent Type: `insight-bootstrap-orchestrator` (or `self`)
        *   Prompt: "Run insight-bootstrap with path=`[path]`, is_worker=true, sub_tree_root=`[partition_root]`, output_dir=`[output_dir]`."
    *   Wait for subagent payloads and proceed to **Step 6: Root Compilation & Termination**.

---

### Step 5: Sub-Orchestrator Worker Flow

1.  **Post-Order Traversal**: Process the assigned subtree in post-order (deepest leaves first). For each directory `D`:
    *   Calculate its mirrored destination path:
        ```text
        rel_path = relative_path(root_path, D)
        mirrored_contract = output_dir / rel_path / "README.md"
        ```
    *   Ensure the parent directory of `mirrored_contract` exists.

2.  **Source Code Inspection & AST Slicing**:
    *   Read production source files in `D` (bounding chunks to ~1,500 lines).
    *   Extract:
        1.  **File Breakdown**: File names, primary single responsibility, exported symbols/classes/functions, and line counts.
        2.  **Public Interface**: Exported classes, methods, signatures, parameters, return types, data models, routes, or RPC endpoints.
        3.  **Invariants**: Architectural invariants (`[ARCH-xx]`), lifecycle constraints, state invariants.
        4.  **Side Effects**: Database writes, network calls, disk I/O, cache interactions, queue messages.
        5.  **Dependencies**: Inbound callers and outbound imported dependencies.
        6.  **Data Flow & Sequence**: Synthesize a concise Mermaid flowchart or sequence diagram depicting interactions.
        7.  **Verification**: Specific test command or target for this component.

3.  **Dossier Generation**:
    *   Format the content using the **Mirrored Component Architecture Dossier Template** from [references/templates.md](./references/templates.md).
    *   Write the dossier to `mirrored_contract` using your file-writing tool.

4.  **Worker Reporting**:
    *   Compile `subtree_index` payload containing `{ dir, rel_path, summary, interface, invariants, side_effects, files }`.
    *   If `is_worker` is `true`, return JSON payload to Root Orchestrator and terminate.

---

### Step 6: Root Compilation & Termination (Root Orchestrator)

1.  **Intermediate Blueprint Generation**:
    *   For any intermediate directories in the hierarchy, write an intermediate dossier to `.insight/bootstrap/<rel_path>/README.md` summarizing and linking its child mirrored contracts.

2.  **Root Blueprint Generation**:
    *   Compile the master blueprint at `.insight/bootstrap/README.md` using the **Repository Root Blueprint Template** from [references/templates.md](./references/templates.md).
    *   Include system overview, component topology matrix linking each child `./<rel_path>/README.md`, global invariants, global side effects, and comprehensive verification suite.

3.  **Repository Map Synthesis**:
    *   Write `.insight/bootstrap/repository-map.json` aggregating the complete inventory:
        ```json
        {
          "generated_at": "<ISO-timestamp>",
          "root_path": "<target_path>",
          "components": [
            {
              "rel_path": "<rel_path>",
              "contract_file": ".insight/bootstrap/<rel_path>/README.md",
              "summary": "...",
              "files": ["..."],
              "public_symbols": ["..."]
            }
          ]
        }
        ```

4.  **Final Correctness Verification (CRITICAL)**:
    *   Read `.insight/bootstrap/README.md` and all generated child dossiers.
    *   Verify all relative markdown links (`./<rel_path>/README.md`) resolve to existing files.
    *   Verify that NO files were created or modified inside source solution directories.
    *   Validate Mermaid diagram blocks.

5.  Conclude execution and report summary to user.
