# Functional Requirements: Exception Module

## FR-01: Context-Aware Exception Base Class

**Description:** The base exception class (`jAGException`) must automatically capture contextual information when instantiated.

**Acceptance Criteria:**
1. Exception captures process ID at instantiation time
2. Exception captures thread identity (ident and name) at instantiation time
3. Exception extracts caller frame information (File, Package, Module, Class, Member, LineNo)
4. All contextual properties are accessible via read-only properties

## FR-02: Trace Information Extraction

**Description:** Exceptions must provide structured trace information for debugging and logging purposes.

**Acceptance Criteria:**
1. `getTraceSummary()` returns a list of dictionaries with trace information
2. `getTrace()` returns cached or generated trace information
3. Trace includes Message, Origin (Process, ThreadId, ThreadName), and Sources array
4. Sources array contains File, Package, Module, Class, Member, LineNo for each frame

## FR-03: Type Validation Exception

**Description:** `InvalidParameterTypeException` must provide clear information about type mismatches.

**Acceptance Criteria:**
1. Accepts `expected` and `provided` type parameters
2. Formats base message with expected and provided type names
3. Supports optional custom message that prepends to base message
4. Base message format: "Invalid parameter type. Expecting {expected} got {provided}"

## FR-04: Required Argument Exception

**Description:** `ArgumentNotOptionalException` must indicate which required argument is missing.

**Acceptance Criteria:**
1. Accepts `argumentName` parameter identifying the missing argument
2. Base message format: "Expecting value for '{argumentName}' argument"
3. Supports optional custom message that prepends to base message
4. Clear indication of which specific argument is required

## FR-05: Syntax Error Exception

**Description:** `InvalidSyntaxException` must support syntax error reporting with optional frame context.

**Acceptance Criteria:**
1. Accepts optional `frame` parameter for additional context
2. Base message: "Syntax error."
3. Supports optional custom message that prepends to base message
4. Integrates with jAGException base functionality

## FR-06: Lazy Property Evaluation

**Description:** Contextual properties must handle missing state gracefully through lazy evaluation.

**Acceptance Criteria:**
1. `Thread` property recalculates thread info if `_thread` is not set
2. `Process` property recalculates PID if `_process` is not set
3. All file/class/member properties handle missing `_info` through traceback fallback
4. Properties never raise `AttributeError` to callers

## FR-07: Memory-Efficient Exception Instances

**Description:** Exception instances must use `__slots__` for memory optimization.

**Acceptance Criteria:**
1. `jAGException` defines `__slots__` with `_process`, `_thread`, `_info`, `_trace`
2. Slot-based storage prevents dynamic attribute creation
3. Memory footprint is minimized for exception instances