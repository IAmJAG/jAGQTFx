# Functional Requirements: Contract Engine Package

## FR-01: Closed-by-Default Override Protection

**Description:** Any method or property introduced inside a `@Contract` class that is completely bare (undecorated) must be automatically locked down and protected from subclass overrides.

**Acceptance Criteria:**
1. Bare methods in contract classes cannot be overridden by subclasses
2. Attempting to override raises `TypeError` at class definition time
3. The error message clearly indicates the protected member name

## FR-02: Override Whitelist Enforcement

**Description:** Subclasses are forbidden from overriding any contract member unless explicitly wrapped in an approved descriptor.

**Approved Descriptors:**
- `Overridable` - Method that can be overridden
- `OverridableProperty` - Property that can be overridden  
- `MustOverride` - Method that must be implemented by concrete subclasses
- `MustOverrideProperty` - Property that must be implemented by concrete subclasses

**Acceptance Criteria:**
1. Only whitelisted descriptors permit override behavior
2. `Rigid` and `RigidProperty` are NOT in the whitelist
3. Violations raise `TypeError` at class definition time

## FR-03: Abstract Member Implementation Enforcement

**Description:** Members wrapped in `MustOverride` or `MustOverrideProperty` serve as required interfaces that concrete subclasses must implement.

**Acceptance Criteria:**
1. If a concrete subclass does not implement a `MustOverride` member, `NotImplementedError` is raised
2. The error is raised at class definition time, not runtime
3. Implementation check occurs during `__init_subclass__` processing

## FR-04: Hierarchical Contract Support

**Description:** The engine must support nested contract hierarchies where a `@Contract` class inherits from another `@Contract` class.

**Acceptance Criteria:**
1. Deep MRO scan validates overrides across all contract layers
2. Intermediate contract layers do not cause premature scan termination
3. Override rules are correctly applied based on the defining contract layer

## FR-05: Instantiation Protection

**Description:** Classes marked with `@Contract` cannot be instantiated directly; they serve as abstract contracts.

**Acceptance Criteria:**
1. Direct instantiation raises `TypeError`
2. Concrete subclasses are fully instantiable (unless also decorated with `@Contract`)
3. Error message identifies the contract class name

## FR-06: Descriptor Context Validation

**Description:** Both method and property contract descriptors can only be used within classes decorated with `@Contract`.

**Acceptance Criteria:**
1. Accessing a contract descriptor outside a contract context raises `TypeError`
2. Validation checks owner class and `__mro__` chain for `_isContract` marker
3. Error message identifies both the descriptor and the class context

**Note:** Both method descriptors (`Overridable`, `MustOverride`, `Rigid`) and property descriptors (`OverridableProperty`, `MustOverrideProperty`, `RigidProperty`) implement context validation through their respective base classes (`BaseContractMethod` and `BaseContractProperty`).