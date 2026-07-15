# Architectural and Design Requirements for the Contract Engine Package

## 1. Core Architectural Principle (Closed-by-Default Whitelist Model)
* **Default Strictness:** Any method or property introduced inside a `@Contract` class that is completely bare (undecorated) is automatically locked down and protected.
* **Override Whitelist:** Subclasses are strictly forbidden from overriding any contract member unless that member was explicitly wrapped in an approved descriptor from the allowed whitelist:
  * `Overrideable`
  * `OverrideableProperty`
  * `MustOverride`
  * `MustOverrideProperty`
* **Violation Enforcement:** Attempting to override a non-whitelisted contract member must immediately raise a `TypeError` at class definition time (`__init_subclass__`).

## 2. Rigid Descriptor Semantics
* **Retention Rule:** The `Rigid` and `RigidProperty` descriptors must be preserved within the codebase.
* **Functional Behavior:** Because they are excluded from the permitted overrides whitelist, they function identically to standard undecorated members by rejecting subclass overrides with a `TypeError`. They serve as formal semantic documentation indicating intentional restriction.

## 3. Abstract Enforcement (Deferred Implementation)
* **Abstract Markers:** Members wrapped in `MustOverride` or `MustOverrideProperty` serve as required interfaces.
* **Validation:** If a concrete subclass fails to implement or override a `MustOverride` / `MustOverrideProperty` member, the engine must immediately raise a `NotImplementedError` at class definition time.

## 4. Hierarchical Contract Resolution
* **Deep MRO Scan:** The engine must safely support nested contract hierarchies where a `@Contract` class inherits from another `@Contract` class.
* **Resolution Isolation:** When validating subclass overrides, the engine must scan the entire Method Resolution Order (`__mro__`) up through all contract layers to accurately find the specific contract layer where the member was defined. 
* **Early Break Mitigation:** The engine must not prematurely terminate the MRO scan upon hitting an intermediate contract layer if that intermediate layer did not explicitly define or touch the member being inspected.

## 5. Instantiation Protection
* **Direct Instantiation Block:** Classes actively marked as an interface/contract via the `@Contract` decorator must be completely abstract and cannot be instantiated directly.
* **Runtime Interception:** Overriding `__new__` on the target class must catch direct instantiation attempts on the contract class and throw a `TypeError`.
* **Subclass Exemption:** Concrete subclasses that inherit from a contract class must be fully instantiable (unless they are also explicitly decorated with `@Contract`).

## 6. Descriptor Context Integrity
* **Usage Context Boundary:** Contract descriptors (`BaseContractMethod` and its subclasses) are designed strictly for contract architectures.
* **Runtime Verification:** The `__get__` method of the base descriptor must evaluate both the owner class and its `__mro__`. If the descriptor is accessed outside of a class decorated with `@Contract`, it must throw a `TypeError`.
