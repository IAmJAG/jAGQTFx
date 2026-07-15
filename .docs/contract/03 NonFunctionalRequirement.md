# Non-Functional Requirements: Contract Engine Package

## NFR-01: Performance - Class Definition Time Validation

**Category:** Performance

**Requirement:** All validation checks (override protection, abstract enforcement) must occur at class definition time, not runtime.

**Target:** O(n*m) where n is the number of attributes in subclass and m is the MRO depth.

## NFR-02: Reliability - Error Message Clarity

**Category:** Reliability

**Requirement:** All error messages must clearly identify:
1. The type of violation (TypeError or NotImplementedError)
2. The contract member involved
3. The class context where the violation occurred

## NFR-03: Maintainability - Explicit Semantic Documentation

**Category:** Maintainability

**Requirement:** `Rigid` and `RigidProperty` descriptors must be preserved to indicate intentional restriction through formal semantic documentation.

**Clarification:** These descriptors exist purely for code readability—they are NOT in the override whitelist and behave identically to bare (undecorated) members. Their sole purpose is to convey the developer's intent to code readers.

## NFR-04: Compatibility - Standard Python Descriptor Protocol

**Category:** Compatibility

**Requirement:** Contract descriptors must follow standard Python descriptor protocol:

**Method Descriptors (`Overridable`, `MustOverride`, `Rigid`):**
1. Implement `__get__` for attribute access
2. Support both class-level and instance-level access
3. Validate that descriptor is used within `@Contract` context

**Property Descriptors (`OverridableProperty`, `MustOverrideProperty`, `RigidProperty`):**
1. Inherit from `BaseContractProperty` which wraps standard `property` behavior
2. Implement custom `__get__` with context validation (same as method descriptors)
3. Support `__set__` and `__delete__` for full property protocol compliance

## NFR-05: Extensibility - Clean Decorator Architecture

**Category:** Extensibility

**Requirement:** The `@Contract` decorator architecture must allow future extension of:
1. Additional descriptor types
2. Custom validation rules
3. Integration with other class decorators