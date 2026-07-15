# Architectural Design Decision: Contract Engine Package

## Overview

This document describes the architectural decisions for the Contract Engine Package, implementing a closed-by-default whitelist model for class method and property override control.

## Core Architecture

### Contract Decorator Pattern

The `@Contract` decorator implements class-level control over method and property inheritance through:

1. **`__init_subclass__`** - Validates override rules at subclass definition time
2. **`__new__`** - Blocks direct instantiation of contract classes
3. **`_isContract` marker** - Distinguishes contract classes from concrete implementations

### Descriptor Hierarchy

```
BaseContractMethod (method descriptors)
├── Overridable       - Permitted to be overridden in subclasses
├── MustOverride      - Required to be implemented in subclasses
└── Rigid             - Explicitly non-overridable (semantic documentation ONLY)

property subclasses
├── OverridableProperty - Permitted to be overridden in subclasses
├── MustOverrideProperty - Required to be implemented by subclasses
└── RigidProperty        - Explicitly non-overridable (semantic documentation ONLY)
```

**Note on Rigid/RigidProperty:** These descriptors exist purely for code readability and to convey the developer's intent to code readers. They are NOT in the override whitelist and function identically to bare (undecorated) members—they reject subclass overrides with a `TypeError`. They serve as formal semantic documentation indicating intentional restriction.

## Key Architectural Decisions

### Decision 1: Closed-by-Default Whitelist Model

**Rationale:** Prevents accidental override of critical contract methods while maintaining explicit control.

**Implementation:** Any bare (undecorated) member in a `@Contract` class is automatically protected from override.

### Decision 2: Hierarchical MRO Resolution

**Rationale:** Supports nested contract hierarchies without false-positive violations.

**Implementation:** Scans entire `__mro__` chain to find the defining contract layer before enforcing override rules.

### Decision 3: Runtime Context Validation

**Rationale:** Ensures descriptors are only used within proper contract contexts.

**Implementation:** `__get__` method validates owner class and its MRO for `_isContract` marker. Both method descriptors (`BaseContractMethod` subclasses) and property descriptors (`BaseContractProperty` subclasses) implement this validation.

### Decision 4: Instantiation Blocking

**Rationale:** Contract classes serve as interfaces and must remain abstract.

**Implementation:** Custom `__new__` intercepts instantiation attempts and raises `TypeError`.

## Component Responsibilities

| Component | File | Responsibility |
|-----------|------|----------------|
| `Contract` | `__contract.py` | Main decorator, override validation, instantiation blocking |
| `BaseContractMethod` | `__baseContractMethod.py` | Base method descriptor with context validation |
| `BaseContractProperty` | `__baseContractProperty.py` | Base property descriptor with context validation |
| `Overridable/MustOverride/Rigid` | `__methods.py` | Method descriptors |
| `OverridableProperty/MustOverrideProperty/RigidProperty` | `__properties.py` | Property descriptors |