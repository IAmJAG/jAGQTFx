# Unit Test Strategy: Exception Module

## Test Categories

### TCS-01: Base Exception Tests

**Location:** `tests/exceptions/test_exceptionBase.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testjAGExceptionInheritance` | Verify jAGException inherits from Exception | isinstance check passes |
| `testjAGExceptionMessage` | Verify message is stored correctly | Message property returns str(ex) |
| `testjAGExceptionProcessCapture` | Verify process ID is captured | Process property returns int |
| `testjAGExceptionThreadCapture` | Verify thread info is captured | Thread property returns dict with ident, name, ref |
| `testjAGExceptionContextProperties` | Verify all context properties work | File, Package, Module, Class, Member, LineNo accessible |

### TCS-02: Context Property Tests

**Location:** `tests/exceptions/test_context_properties.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testThreadPropertyLazyEval` | Access Thread after unsetting _thread | Recalculates from current thread |
| `testProcessPropertyLazyEval` | Access Process after unsetting _process | Recalculates via os.getpid() |
| `testFilenamePropertyFallback` | Access Filename with missing _info | Extracts from traceback |
| `testMemberPropertyFallback` | Access Member with missing _info | Extracts from traceback |
| `testLineNumberPropertyFallback` | Access LineNumber with missing _info | Extracts from traceback |

### TCS-03: InvalidParameterTypeException Tests

**Location:** `tests/exceptions/test_arguments.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testInvalidParameterTypeMessage` | Create with expected=int, provided=str | Message contains "Expecting <class 'int'> got <class 'str'>" |
| `testInvalidParameterTypeCustomMessage` | Create with custom message | Custom message prepends to base message |
| `testInvalidParameterTypeIsjAGException` | Verify exception type | isinstance raises jAGException |

### TCS-04: ArgumentNotOptionalException Tests

**Location:** `tests/exceptions/test_arguments.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testArgumentNotOptionalMessage` | Create with argumentName="timeout" | Message contains "Expecting value for 'timeout' argument" |
| `testArgumentNotOptionalCustomMessage` | Create with custom message | Custom message prepends to base message |
| `testArgumentNotOptionalIsjAGException` | Verify exception type | isinstance raises jAGException |

### TCS-05: InvalidSyntaxException Tests

**Location:** `tests/exceptions/test_syntax.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testInvalidSyntaxMessage` | Create without message | Message is "Syntax error." |
| `testInvalidSyntaxCustomMessage` | Create with custom message | Custom message prepends to base message |
| `testInvalidSyntaxIsjAGException` | Verify exception type | isinstance raises jAGException |

### TCS-06: Trace Summary Tests

**Location:** `tests/exceptions/test_trace.py`

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| `testgetTraceSummaryStructure` | Call getTraceSummary with exception | Returns list with Message, Origin, Sources |
| `testgetTraceReturnsCached` | Call getTrace twice | Second call returns cached value |
| `testgetTraceSummaryMessage` | Verify trace message format | Message matches str(ex) |
| `testgetTraceSummaryOriginFields` | Verify origin contains thread info | Has Process, ThreadId, ThreadName |

## Testing Implementation Suggestions/Solution Approaches

### TCS-01: Base Exception Tests
- Use try/except to verify exception can be raised and caught normally
- Check process ID is positive integer
- Verify thread ident/name are extracted correctly

### TCS-02: Context Property Tests  
- Delete `_thread` attribute before access to test lazy evaluation
- Delete `_process` attribute before access to test lazy evaluation
- Mock traceback if needed for fallback scenarios

### TCS-03: Argument Exception Tests
- Test various type combinations (int/str, list/dict, etc.)
- Verify message list format when custom message provided

### TCS-04: Syntax Exception Tests
- Verify frame parameter is accepted (even if not used in current implementation)
- Test default base message format

### TCS-05: Trace Tests
- Verify trace structure matches expected format
- Test that Sources array contains frame information
- Validate getTrace caching behavior