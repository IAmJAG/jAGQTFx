# Fix and Refactoring Rules

## Core Principle

**Do not refactor or fix anything unless specified in the instructions.**

## Guidelines

### 1. Analysis First Approach
- Carefully analyze the user's request to understand their exact intent
- Ensure the user's ask and stated intent are aligned before taking any action
- When presented with error traces, do not fix - analyze and propose solutions

### 2. Action Execution
Only proceed with modifications when:
- The user explicitly asks for a fix or refactoring
- The instructions clearly specify what needs to be changed
- You have identified the root cause and confirmed the solution

### 3. Error Handling Protocol
When encountering error traces:
1. Analyze the error message and stack trace
2. Identify the root cause
3. Propose solutions (do not implement unless explicitly asked)
4. Wait for user confirmation before making changes

### 4. Handling Non-Imported Functions/Methods/Classes
When encountering functions, methods, or classes that are not imported in the current file:
1. First check `eNuts/typings/__builtins__.pyi` for definitions
2. If found there, use the appropriate import or reference
3. Only proceed with creating new definitions if not found in the builtins file

## Standard Workflow

1. **Read and understand** the code and context
2. **Analyze** the issue without making assumptions
3. **Identify** the root cause
4. **Propose** solutions for user review
5. **Wait for explicit approval** before implementing fixes