# Unit Test Strategy: Contract Engine Package

## Test Categories

### TCS-01: Contract Decorator Tests

**Location:** `tests/contract/test_contract.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testContractInstantiationBlocked` | Attempt to instantiate a `@Contract` class directly | `TypeError` raised |
| `testContractSubclassInstantiationAllowed` | Instantiate concrete subclass of contract | Instance created successfully |
| `testContractMarkerSet` | Verify `_isContract` attribute is set on contract class | `_isContract = True` |
| `testContractMarkerInherited` | Verify `_isContract` is `False` on concrete subclass | `_isContract = False` |

### TCS-02: Override Protection Tests

**Location:** `tests/contract/test_override_protection.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testBareMethodOverrideBlocked` | Override bare method in subclass | `TypeError` raised |
| `testBarePropertyOverrideBlocked` | Override bare property in subclass | `TypeError` raised |
| `testOverridableMethodAllowed` | Override `@Overridable` method | No error |
| `testOverridablePropertyAllowed` | Override `@OverridableProperty` property | No error |
| `testMustOverrideMethodRequired` | Fail to implement `@MustOverride` method | `NotImplementedError` raised |
| `testMustOverridePropertyRequired` | Fail to implement `@MustOverrideProperty` property | `NotImplementedError` raised |
| `testRigidMethodOverrideBlocked` | Override `@Rigid` method | `TypeError` raised |
| `testRigidPropertyOverrideBlocked` | Override `@Rigid` property | `TypeError` raised |

### TCS-03: Hierarchical Contract Tests

**Location:** `tests/contract/test_hierarchy.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testNestedContractMroScan` | Multi-level contract hierarchy | Correct override validation |
| `testIntermediateContractNoFalsePositive` | Intermediate contract not terminating scan early | All contract layers validated |
| `testGrandparentContractMethod` | Override method from grandparent contract | Properly validated against defining layer |

### TCS-04: Descriptor Context Tests

**Location:** `tests/contract/test_descriptor_context.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testMethodDescriptorOutsideContractRaises` | Use `@Overridable`/`@MustOverride` on method in non-contract class | `TypeError` raised on method access |
| `testMethodDescriptorInsideContractAllowed` | Use contract method descriptor in contract class | No error |
| `testMethodDescriptorClassAccess` | Access method descriptor at class level | Descriptor instance returned |
| `testMethodDescriptorInstanceAccess` | Access method descriptor at instance level | Bound method returned |
| `testPropertyDescriptorOutsideContractRaises` | Use `@OverridableProperty` in non-contract class at access time | `TypeError` raised on property access |
| `testPropertyDescriptorInsideContractAllowed` | Use contract property descriptor in contract class | No error |
| `testPropertyDescriptorClassAccess` | Access property descriptor at class level | Descriptor instance returned |
| `testPropertyDescriptorInstanceAccess` | Access property descriptor at instance level | Property value returned |
| `testPropertyDescriptorOverrideBlocked` | Attempt to override `@OverridableProperty` with bare property | `TypeError` raised |

## Testing Implementation Suggestions/Solution Approaches

### TCS-01: Contract Decorator Tests
- Use `exec()` with class definition strings to test instantiation errors
- Verify `TypeError` message format includes class name
- Test that `_isContract` marker propagates correctly through inheritance

### TCS-02: Override Protection Tests  
- Define contract classes with each descriptor type and verify subclass behavior
- Use `exec()` in try/except blocks to catch `TypeError`/`NotImplementedError` at class definition time
- Test both method and property overrides with identical patterns

### TCS-03: Hierarchical Contract Tests
- Create 3-level hierarchy: `BaseContract -> MiddleContract(BaseContract) -> Concrete(MiddleContract)`
- Verify that `MiddleContract` cannot override `BaseContract` bare members
- Confirm MRO scan continues past intermediate contract layers

### TCS-04: Descriptor Context Tests
- Test both method and property context validation using `getattr(SomeClass, 'attr')` vs `getattr(SomeClass(), 'attr')`
- For both methods and properties, expect `TypeError` when owner lacks `_isContract` flag
- Property access on instances should still return property values when in valid contract context

### TCS-05: Rigid/RigidProperty Semantic Tests (Suggested)
| Test Case | Description | Purpose |
|-----------|-------------|---------|
| `testRigidIsNonOverridable` | Verify `@Rigid` behaves identically to bare method | Confirm semantic equivalence |
| `testRigidPropertyIsNonOverridable` | Verify `@RigidProperty` blocks override | Confirm property behavior |
| `testRigidReadability` | Document that Rigid exists for readability | Clarify intent for code readers |
| `testRigidMethodInNonContractRaises` | Verify `@Rigid` raises `TypeError` outside contract | Confirm method context validation |
| `testRigidPropertyInNonContractRaises` | Verify `@RigidProperty` raises `TypeError` outside contract | Confirm property context validation |

### Key Testing Considerations

1. **Class Definition Time Errors:** Must use `exec()` or similar techniques since errors occur during class creation, not instantiation

2. **Property Descriptor Context Validation:** Both method and property descriptors now implement context validation through their respective base classes (`BaseContractMethod` and `BaseContractProperty`). Tests should verify `TypeError` is raised when accessing descriptors outside a contract context.

3. **Rigid Equivalence:** Test that `@Rigid` produces identical error to bare method override (both raise `TypeError`)

4. **Property Protocol Compliance:** Test `__set__` and `__delete__` operations work correctly for writable properties