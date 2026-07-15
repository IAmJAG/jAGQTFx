# Implementation Plan: Contract Engine Package

## Phase 1: Core Decorator Implementation

### IP-01: Contract Decorator (`__contract.py`)
- [x] Implement `@Contract` decorator function
- [x] Add `_isContract` class marker attribute
- [x] Override `__init_subclass__` for validation logic
- [x] Override `__new__` for instantiation blocking
- [x] Implement whitelist-based override validation

## Phase 2: Base Descriptor Implementation

### IP-02: Base Contract Method (`__baseContractMethod.py`)
- [x] Implement `BaseContractMethod` descriptor class
- [x] Add context validation in `__get__` method
- [x] Support both class and instance access patterns
- [x] Raise `TypeError` for invalid context usage

## Phase 3: Method Descriptors

### IP-03: Method Descriptors (`__methods.py`)
- [x] Implement `Overridable` descriptor
- [x] Implement `MustOverride` descriptor
- [x] Implement `Rigid` descriptor (semantic documentation)

## Phase 4: Property Descriptors

### IP-04: Property Descriptors (`__properties.py`)
- [x] Implement `OverridableProperty` descriptor
- [x] Implement `MustOverrideProperty` descriptor
- [x] Implement `RigidProperty` descriptor (semantic documentation)

## Phase 4b: Base Contract Property

### IP-04b: Base Contract Property (`__baseContractProperty.py`)
- [x] Implement `BaseContractProperty` descriptor class
- [x] Wrap standard `property` behavior for compatibility
- [x] Add context validation in `__get__` method
- [x] Implement `__set__` and `__delete__` for full property protocol compliance

## Phase 5: Validation and Testing

### IP-05: Validation Rules
- [x] MRO scanning for hierarchical contract support
- [x] Abstract member enforcement during subclass creation
- [x] Proper error message formatting

### IP-06: Package Exports (`__init__.py`)
- [x] Export all public symbols via `__all__`
- [x] Include `Rigid` and `RigidProperty` for semantic documentation
- [x] Provide clean API for consumers

## Status: COMPLETED

All implementation components are present in `src/jAGFx/contract/`.

### Implementation Notes

**`Rigid`/`RigidProperty` Purpose:** These descriptors exist purely for code readability. They convey the developer's intent to code readers that a specific member is intentionally non-overridable. They are NOT in the override whitelist and function identically to bare (undecorated) members—they reject subclass overrides with a `TypeError`.