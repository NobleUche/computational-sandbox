# Symbolic & Automatic Differentiation Engine

A from-scratch mathematical expression parser and differentiation engine written in Python. The project parses mathematical expressions into an Abstract Syntax Tree (AST) and computes exact derivatives across symbolic, forward-mode, and reverse-mode paradigms without external symbolic math libraries.

---

## Project Architecture & Roadmap

### 1. Lexical Analysis & AST Construction (In Progress)
* **Lexer:** Tokenizes raw mathematical expression strings into structured `Token` objects (`integer`, `identifier`, `symbol`).
* **AST Node Representation:** Tree data structure (`Node`) designed to track parent-child relationships for expression parsing.
* **Testing:** Unit tests implemented with `pytest` to verify tokenization behavior.

### 2. Parsing & Expression Evaluation (Planned)
* **Parser:** Transform token streams into a valid Abstract Syntax Tree honoring operator precedence and function calls (e.g., `sin(x*y) + x**2 * exp(-y)`).
* **Evaluator:** Direct tree-walk evaluation of parsed expressions given variable bindings.

### 3. Differentiation Engines (Planned)
* **Symbolic Differentiation:** Apply chain, product, quotient, and power rules directly to the AST to generate and simplify a new derivative expression tree.
* **Forward-Mode Automatic Differentiation:** Implement dual numbers ($a + b\epsilon$, where $\epsilon^2 = 0$) to compute exact directional derivatives in a single forward pass.
* **Reverse-Mode Automatic Differentiation:** Build a computational graph (tape/DAG) to propagate adjoints backward and compute full gradients efficiently.

---

## Key Engineering Challenges Addressed

* **Expression Swelling & Redundant Evaluation:** Preventing shared sub-expressions in symbolic trees and computational graphs from being evaluated multiple times.
* **Numerical & Domain Edge Cases:** Guarding against division-by-zero traps and undefined domain operations during graph traversal and simplification.
* **Step-Size Sensitivity:** Avoiding the truncation and floating-point cancellation errors inherent in numerical finite-difference approximations ($\frac{f(x+h) - f(x)}{h}$) when $h$ is too large or too small.

---

## Setup & Running Tests

### Prerequisites
* Python 3.10+
* `pytest`

### Installation & Verification
```bash
git clone <your-repo-url>
cd <your-repo-directory>
pip install pytest
pytest