# Implementation Plan: Exception Module

## Phase 1: Base Exception Implementation

### IP-01: jAGException Base Class (`__exceptionBase.py`)
- [x] Extend Python `Exception` class
- [x] Implement `__slots__` for memory optimization
- [x] Capture process ID via `os.getpid()`
- [x] Capture thread context via `threading.current_thread()`
- [x] Extract caller frame information using utilities
- [x] Implement Thread, Process, Filename, Member, LineNumber, Package, Module, Class properties
- [x] Implement `getTraceSummary()` class method
- [x] Implement `getTrace()` instance method
- [x] Implement `__repr__()` for representation

### IP-02: Frame Utilities Integration (`__frame.py` dependency)
- [x] Use `getCallersFrame()` for frame traversal
- [x] Use `getFrameInfo()` for context extraction
- [x] Handle FrameType from types module

## Phase 2: Domain-Specific Exceptions

### IP-03: Argument Exceptions (`__arguments.py`)
- [x] Implement `InvalidParameterTypeException` with expected/provided types
- [x] Implement `ArgumentNotOptionalException` with argument name
- [x] Support custom message prepending to base messages

### IP-04: Syntax Exception (`__syntax.py`)
- [x] Implement `InvalidSyntaxException` with optional frame parameter
- [x] Support custom message prepending to base message

## Phase 3: Module Exception (Missing)

### IP-05: Module Exception (`__classError.py` - NOT FOUND)
- [ ] Create `ModuleException` class (referenced in `__init__.py` but file missing)
- [ ] Must extend `jAGException`
- [ ] Define appropriate base message format

## Phase 4: Package Integration

### IP-06: Package Exports (`__init__.py`)
- [x] Import all exception classes
- [x] Define `__all__` for public API
- [ ] Add missing `ModuleException` import once implemented

## Known Issues

### Issue 1: Missing Constants
- `EMPTYDICT` is used in `__exceptionBase.py` and `__format.py` but not defined
- Affects `getTraceSummary()` and `getTrace()` methods

### Issue 2: Missing ModuleException File
- `ModuleException` is imported in `__init__.py` but `__classError.py` does not exist
- This would cause import errors in the module

### Issue 3: Missing TAB/LF Constants
- `TAB` and `LF` are used in `__exception.py` but not defined anywhere
- Would cause NameError when `formatTrace()` is called

### Issue 4: Potential Variable Binding Issue
- In `__exceptionBase.py` line 39, `lTB = message.__traceback__` binds to `message` (the parameter)
- But line 43 references `lTB` outside the `if isinstance(message, Exception)` block
- This could cause UnboundLocalError if `message` is not an Exception