# Architectural Design Decision: Exception Module

## Overview

The jAGFx exception module (`src/jAGFx/exceptions/`) provides a custom exception hierarchy with rich contextual error information. This document describes the architectural decisions for the exception handling framework.

## Core Architecture

### Exception Base Class Pattern

The `jAGException` class extends Python's built-in `Exception` class and provides:

1. **Contextual Information** - Captures calling frame details at exception instantiation
2. **Thread Information** - Tracks the thread where the exception originated
3. **Process Information** - Captures the process ID
4. **Trace Summary Generation** - Provides structured trace information for debugging

### Component Hierarchy

```
jAGException (Base Exception)
├── InvalidParameterTypeException - Raised when a parameter has an incorrect type
├── ArgumentNotOptionalException - Raised when a required argument is not provided
├── InvalidSyntaxException - Raised for syntax errors
└── ModuleException - Raised for module-specific errors (referenced in __init__.py)
```

### Integration Points

The exception module integrates with:

1. **`__frame.py`** (utilities) - For extracting caller frame information
2. **`__format.py`** (utilities) - For formatting trace information
3. **`__typeChecks.py`** (types) - Uses EMPTYDICT, EMPTY, EMPTYLIST, EMPTYSET constants
4. **`__exception.py`** (utilities) - Uses jAGException for trace formatting

## Key Architectural Decisions

### Decision 1: Frame-Based Context Capture

**Rationale:** Automatic capture of caller information at exception creation time provides immediate debugging context without requiring manual instrumentation.

**Implementation:**
- Uses `inspect.currentframe()` to get the current stack frame
- Calls `getCallersFrame()` to traverse to the actual caller (skipping internal frames)
- Extracts File, Package, Module, Class, Member, and LineNo via `getFrameInfo()`

### Decision 2: Lazy Property Evaluation

**Rationale:** Properties for contextual information (`Thread`, `Process`, `Filename`, `Member`, `LineNumber`, `Package`, `Module`, `Class`) use lazy evaluation with exception fallback.

**Implementation:**
- Properties access cached values from `_thread`, `_process`, `_info` slots
- On `AttributeError`, recalculates from traceback or current thread
- Ensures properties work even if exception state is modified

### Decision 3: Slot-Based Memory Optimization

**Rationale:** Using `__slots__` reduces memory footprint for exception instances.

**Implementation:**
- Slots defined: `_process`, `_thread`, `_info`, `_trace`
- Prevents dynamic attribute creation for memory efficiency

### Decision 4: Trace Summary Generation

**Rationale:** Structured trace information enables programmatic error handling and logging integration.

**Implementation:**
- `getTraceSummary()` class method generates structured trace data
- `getTrace()` instance method provides lazy trace generation
- Both support optional `fmt` parameter for output formatting
- Integrates with `formatInfo()` for flexible trace presentation

## Component Responsibilities

| Component | File | Responsibility |
|-----------|------|----------------|
| `jAGException` | `__exceptionBase.py` | Base exception with context capture and trace methods |
| `InvalidParameterTypeException` | `__arguments.py` | Type validation error with expected/provided types |
| `ArgumentNotOptionalException` | `__arguments.py` | Required argument validation error |
| `InvalidSyntaxException` | `__syntax.py` | Syntax error with optional frame parameter |
| `ModuleException` | `__classError.py` | Module-specific error (referenced but not found in codebase) |

## Dependencies

| Module | Purpose |
|--------|---------|
| `inspect` | Frame and stack inspection |
| `threading` | Thread context capture |
| `traceback` | Trace extraction and formatting |
| `os` | Process ID retrieval |
| `src/jAGFx.utilities.__frame` | Frame information utilities |
| `src/jAGFx.utilities.__format` | Trace output formatting |