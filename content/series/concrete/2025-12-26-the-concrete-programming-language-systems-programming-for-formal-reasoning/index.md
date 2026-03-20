+++
title = "The Concrete Programming Language: Systems Programming for Formal Reasoning"
slug = "the-concrete-programming-language-systems-programming-for-formal-reasoning"
date = "2025-12-26"
description = "Concrete is a systems language proposal built for machine reasoning, aiming to combine low-level performance with formal verification, safety, and expressive design."
[taxonomies]
keywords=["programming-languages", "formal-verification", "type systems", "lean"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/composition-mondrian.webp"
header_image_caption = "<em>Tableau I</em>, Piet Mondrian, 1921"
header_image_alt = "Abstract composition of black lines forming rectangles filled with primary colors on a white background"
+++

There's a tension at the heart of systems programming. We want languages expressive enough to build complex systems, yet simple enough to reason about with confidence. We want performance without sacrificing safety. We want the freedom to write low-level code and the guarantees that come from formal verification.

Concrete is an attempt to resolve these tensions through commitment to a single organizing principle: **every design choice must answer the question, can a machine reason about this?**

## On This Specification

This document describes what we're building, not what we've finished building. The kernel formalization in Lean is ongoing work. Until that formalization is complete, this specification likely contains mistakes, ambiguities, and internal contradictions.

We state this not as an apology but as a feature of our approach. Most language specifications accumulate contradictions silently over years, edge cases where the spec says one thing and the implementation does another, or where two parts of the spec conflict in ways nobody noticed. These contradictions become load-bearing bugs that can never be fixed without breaking existing code.

By designing Concrete around a formally verified kernel from the start, we force these contradictions into the open. When we formalize a feature in Lean, the proof assistant will reject inconsistencies. Features that seem reasonable on paper will turn out to be unsound, and we'll have to redesign them. This is the point. We'd rather discover that our linearity rules have a hole *before* a million lines of code depend on the broken behavior.

The specification and the formalization will co-evolve. As we prove properties in Lean, we'll update this document. As we write this document, we'll discover what needs proving. The goal is convergence: eventually, this specification will be a human-readable projection of a machine-checked artifact.

### Current Implementation Status

The compiler is now a full Lean 4 implementation with more than 370 passing end-to-end tests plus a separate SSA-specific suite. Today Concrete has:

- a staged Lean 4 compiler pipeline: Parse, Resolve, Check, Elab, CoreCanonicalize, CoreCheck, Mono, Lower, SSAVerify, SSACleanup, EmitSSA, clang
- strict LL(1) parser cleanup landed in the implementation, not just as a design goal
- explicit cacheable artifact types at each pipeline boundary (`Pipeline.lean`), with composable runner functions and a shared frontend helper
- a summary-based frontend where `FileSummary` and `ResolvedImports` form the cross-file boundary, with prebuilt function, extern, and impl-method signatures reused across Resolve, Check, and Elab
- structured diagnostics across all semantic passes with native `Except Diagnostics` transport, range-capable spans, hint text, and coarse-grained multi-error accumulation
- SSA optimizations and backend cleanup: constant folding, dead code elimination, CFG cleanup, trivial phi/copy cleanup, and recent lowering fixes around scope handling and string deduplication
- a four-part low-level trust model: capabilities (semantic effects in public signatures), `trusted fn`/`trusted impl` (internal pointer-level unsafety behind a safe API), `trusted extern fn` (narrow audited foreign bindings), and `with(Unsafe)` (foreign or semantically dangerous boundaries)
- capability polymorphism
- `newtype` with zero-cost nominal wrappers
- `#[repr(C)]`, `#[repr(packed)]`, `#[repr(align(N))]`, `sizeof::<T>()`, and `alignof::<T>()`
- audit-focused compiler outputs: `--report caps|unsafe|layout|interface|mono`, with dedicated consistency tests for those reports
- a built-in test runner (`--test`) with `#[test]` tracked through the full IR pipeline
- a much larger stdlib surface than the earlier drafts: more than 30 modules spanning foundational containers/views, systems modules, formatting/parsing, hashing, randomness, time, and testing
- `HashMap<K, V>` and `HashSet<K>` with explicit fn-pointer hash/eq rather than hidden trait-object or representation-based dispatch
- an ongoing builtin-vs-stdlib cleanup: compiler magic is being deliberately shrunk so more of the user-facing surface lives in ordinary stdlib code and traits

What it does **not** yet have is the final thing that makes the long-term vision unique:

- a fully formalized kernel connected end to end to the implemented compiler
- verified elaboration/code generation
- a mature tooling stack (formatter, package manager, linter)

### Stability Promise

The kernel is versioned separately from the surface language. Once the kernel reaches 1.0, it is frozen. New surface features must elaborate to existing kernel constructs. If a feature can't be expressed in the kernel, the feature doesn't ship.

## The Core Idea

Most languages treat verification as something bolted on after the fact. You write code, then maybe you write tests, maybe you run a linter, maybe you bring in a theorem prover for critical sections. The language itself remains agnostic about provability.

Concrete inverts this relationship. The language is *designed around* a verified core, a small kernel calculus formalized in Lean 4 with mechanically-checked proofs of progress, preservation, linearity soundness, and effect soundness. The surface language exists only to elaborate into this kernel.

### What "Correct" Means

When we say a type-checked program is "correct by construction," we mean correct with respect to specific properties:

- **Memory safety**: no use-after-free, no double-free, no dangling references
- **Resource safety**: linear values consumed exactly once, no leaks
- **Effect correctness**: declared capabilities match actual effects

We do not guarantee termination. Recursive functions may diverge. We do not guarantee liveness or deadlock freedom. These properties are outside the current verification scope. The kernel proves progress (well-typed programs don't get stuck) and preservation (types are maintained during evaluation), which together yield memory and resource safety, not total correctness.

### The Trust Boundary

The kernel type system and its properties are mechanically checked in Lean. The current compiler is also implemented in Lean 4 end to end. What remains trusted is the Lean proof checker, the Lean compiler implementation that elaborates surface programs and emits code, and the backend toolchain that turns generated LLVM IR into machine code. Verifying the elaborator and code generator is still future work.

## Design Principles

From this kernel-centric design, six principles follow:

1. **Pure by default** — Functions without capability annotations are pure: no side effects, no allocation
2. **Explicit capabilities** — All effects tracked in function signatures
3. **Linear by default** — Values consumed exactly once unless marked `Copy`
4. **No hidden control flow** — All function calls, cleanup, and allocation visible in source
5. **Fits in your head** — Small enough for one person to fully understand
6. **LL(1) grammar** — Parseable with single token lookahead, no ambiguity

## The Compilation Pipeline

The compiler is a single Lean 4 codebase end to end. The pipeline looks like this:

```
Source Code (.con)
       ↓
   Parse
       ↓
   Resolve
       ↓
   Check
       ↓
   Elab
       ↓
   CoreCanonicalize
       ↓
   CoreCheck
       ↓
   Mono
       ↓
   Lower
       ↓
   SSAVerify
       ↓
   SSACleanup
       ↓
   EmitSSA (LLVM IR text)
       ↓
   clang / system linker
       ↓
   Native Machine Code
```

Each pass has a narrow job:

- **Parse** builds the surface AST with spans using an LL(1) parser.
- **Resolve** validates imports, top-level names, type names, enum variants, and other declaration-level references.
- **Check** enforces type consistency, linearity, borrowing, capabilities, and FFI-safety boundaries.
- **Elab** lowers the surface language into typed Core IR.
- **CoreCheck** re-validates the important semantic invariants over the explicit Core representation.
- **Mono** specializes generic code into concrete instances.
- **Lower** turns Core into explicit SSA blocks and control flow.
- **SSAVerify** checks dominance, phi correctness, and structural SSA invariants.
- **SSACleanup** performs local simplifications and cleanup before code emission.
- **EmitSSA** turns verified SSA into LLVM IR text.

This architecture matters because it keeps the compiler understandable. The old “parse, check, directly emit LLVM” shape is gone. Concrete now has a real semantic boundary at Core IR and a real backend boundary at SSA.

The long-term design still includes a smaller verified kernel calculus below the current implementation. The summary-based frontend is in place: `FileSummary` acts as the declaration-level interface artifact, `ResolvedImports` is the per-module imported-summary artifact, and Check/Elab share a summary-driven import path. Diagnostics now use native `Except Diagnostics` transport with range-capable spans, hint text, and coarse-grained multi-error accumulation. The immediate compiler direction is to keep shrinking compiler magic at the builtin boundary, deepen and harden the stdlib surface, and push formalization over the cleaned Core/SSA pipeline.

## No Hidden Control Flow

When you read Concrete code, what you see is what executes.

**No implicit function calls.** Operators are not overloaded methods. `a + b` on integers is primitive addition, not a call to `Add::add`. There are no implicit conversions that invoke code.

**No implicit destruction.** The compiler never inserts destructor calls. Concrete requires you to write `defer destroy(x)`. You see the cleanup in the source.

**No implicit allocation.** Allocation happens when you call a function with `Alloc` capability bound to an allocator. String concatenation, collection growth: if they allocate, you see `with(Alloc)` in the signature.

**No invisible error handling.** Errors propagate only where `?` appears. There are no exceptions unwinding the stack behind your back.

The cost is verbosity. The benefit is that reading the code tells you what the code does. For auditing, debugging, and formal verification, this tradeoff is correct.

## Types

### Primitives

```
Bool
Int, i8, i16, i32
Uint, u8, u16, u32
Float32, Float64
Char, String
Unit
```

### Algebraic Data Types

```
enum Option<T> {
    Some { value: T },
    None {},
}

enum Result<T, E> {
    Ok { value: T },
    Err { error: E },
}

enum List<T> {
    Nil {},
    Cons { head: T, tail: List<T> },
}
```

### Records

```
struct Point {
    x: Float64,
    y: Float64,
}
```

### Standard Library Types

For domains where precision matters, the standard library includes:

- **Decimal**: fixed-point decimal arithmetic for financial calculations
- **BigInt**: arbitrary-precision integers
- **BigDecimal**: arbitrary-precision decimals

These are planned standard library types, not yet implemented. They will avoid floating-point representation errors in financial systems and cryptographic applications.

The current implementation already provides a real low-level stdlib spine: `Vec<T>`, `HashMap<K, V>`, `HashSet<K>`, `Deque<T>`, `BinaryHeap<T>`, `OrderedMap<K, V>`, `OrderedSet<K>`, `BitSet`, plus systems modules such as `fs`, `env`, `process`, `net`, `fmt`, `time`, `rand`, `parse`, and `test`. The important architectural trend is that these are increasingly ordinary stdlib surfaces rather than compiler-known public APIs.

## Linearity and Copy

All values in Concrete are linear by default. A linear value must be consumed exactly once, not zero times (that's a leak), not twice (that's a double-free). This follows the same strict direction as Austral: forgetting a value is rejected rather than silently accepted.

Consumption happens when you pass the value to a function that takes ownership, return it, destructure it via pattern matching, or explicitly call `destroy(x)`.

```
fn example!() {
    let f = open("data.txt")
    defer destroy(f)
    let content = read(&f)
    // destroy(f) runs here because of defer
}
```

If `f` isn't consumed on all paths, the program is rejected. If you try to use `f` after moving it, the program is rejected. This is compile-time enforcement, not runtime checking.

### The Copy Marker

Some types escape linear restrictions. The rules for `Copy` are:

1. **Copy is explicit and opt-in.** You must mark a type as `Copy`; it is never inferred.
2. **Copy is structural.** A type can be `Copy` only if all its fields are `Copy`.
3. **Copy types cannot have destructors.** If a type defines `destroy`, it cannot be `Copy`.
4. **Copy types cannot contain linear fields.** A `Copy` record with a `File` field is rejected.

```
struct Copy Point {
    x: Float64,
    y: Float64,
}
```

The primitive numeric types and `Bool` are built-in `Copy` types. `String` is linear. For generic types, linearity depends on the type parameter: `Option<Int>` is `Copy` because `Int` is; `Option<File>` is linear because `File` is.

`Copy` is not an escape hatch from thinking about resources. It's a marker for types that have no cleanup requirements and can be freely duplicated.

### Destructors

A linear type may define a destructor:

```
struct File {
    handle: FileHandle,
}

impl Destroy for File with(File) {
    fn destroy(self) {
        close_handle(self.handle);
    }
}
```

The destructor takes ownership of `self`, may require capabilities, and runs exactly once when explicitly invoked. `destroy(x)` is only valid if the type defines a destructor. A type without a destructor must be consumed by moving, returning, or destructuring.

### Defer

The `defer` statement schedules cleanup at scope exit, borrowed directly from Zig and Go:

```
fn process_files!() {
    let f1 = open("a.txt")
    defer destroy(f1)
    
    let f2 = open("b.txt")
    defer destroy(f2)
    
    // When scope exits:
    // 1. destroy(f2) runs
    // 2. destroy(f1) runs
}
```

Multiple `defer` statements execute in reverse order (LIFO). `defer` runs at scope exit including early returns and error propagation.

### Defer Reserves the Value

When a value is scheduled with `defer destroy(x)`, it becomes reserved. The rules:

1. After `defer destroy(x)`, you cannot move `x`
2. After `defer destroy(x)`, you cannot destroy `x` again
3. After `defer destroy(x)`, you cannot `defer destroy(x)` again
4. After `defer destroy(x)`, you cannot create borrows of `x` that might overlap the deferred destruction point

The value is still owned by the current scope until exit, but it is no longer available for use. This prevents double destruction and dangling borrows.

## Borrowing

Borrowing defers consumption without extending lifetime or weakening linearity.

References let you use values without consuming them. Concrete's borrowing model uses lexical regions, but those regions stay out of function signatures in the current surface language.

```
borrow f as fref in R {
    // fref has type &File
    // f is unusable in this block
    let len = length(fref);
}
// f is usable again
```

Functions simply accept references directly:

```
fn length(file: &File) -> Uint {
    ...
}
```

The checker enforces that a reference created inside a borrow region cannot escape that region.

For single-expression borrows, the region is anonymous:

```
let len = length(&f)  // borrows f for just this call
```

### Borrowing Rules

1. While borrowed, the original is unusable
2. Multiple immutable borrows allowed
3. Mutable borrows exclusive: one `&mut T` at a time, no simultaneous `&T`
4. References cannot escape their region
5. Nested borrows of the same owned value forbidden
6. Derived references can't outlive the original's region

## Capabilities

### What Capabilities Are

A capability is a static permission annotation on a function. It declares which effects the function may perform. Capabilities are not runtime values—they cannot be created, passed, stored, or inspected at runtime. They exist only at the type level, checked by the compiler and erased before execution.

Capabilities are predefined names. Users cannot define new capabilities or create composite capability types. Function signatures may combine predefined capabilities using `+` in the `with()` clause, but only among names exported by the platform's capability universe. The set of capabilities is fixed per target platform and finite—user code cannot extend it. There is no capability arithmetic, no capability inheritance, no way to forge a capability your caller didn't have.

Capabilities that can be manufactured at runtime aren't capabilities—they're tokens.

### Purity

Concrete is **pure by default**, following Austral's approach to effect tracking. A function without capability annotations cannot perform IO, cannot allocate, cannot mutate external state. It computes a result from its inputs, nothing more.

Purity in Concrete has a precise definition: a function is pure if and only if it declares no capabilities and does not require `Alloc`. Equivalently, purity means an empty capability set.

Pure functions may use stack allocation and compile-time constants—these are not effects. Pure functions may diverge—termination is orthogonal to purity. A non-terminating function that performs no IO and touches no heap is still pure. This separates effect-freedom (what Concrete tracks) from totality (which Concrete does not guarantee).

Purity enables equational reasoning: a pure function called twice with the same arguments yields the same result. Totality would enable stronger claims about program termination, but enforcing it would require restricting recursion, which conflicts with systems programming.

When a function needs effects, it declares them:

```
fn read_file(path: String) with(File) -> String {
    ...
}

fn process_data() with(File, Network, Alloc) -> Result {
    ...
}
```

Capabilities propagate monotonically. If `f` calls `g`, and `g` requires `File`, then `f` must declare `File` too. No implicit granting, no ambient authority. The compiler enforces this transitively.

### The Std Capability

For application entry points, Concrete provides a shorthand. The `!` suffix declares the `Std` capability:

```
fn main!() {
    println("Hello")
}
```

This desugars to `fn main() with(Std)`. `Std` includes file operations, network, clock, environment, random, console, process, and allocation, but excludes `Unsafe`.

**Library code should prefer explicit capability lists.** This is a social convention, not a mechanical enforcement. The compiler won't reject a library function that uses `Std`. But explicit capabilities make dependencies auditable. `Std` is a convenience for applications, not a license for libraries.

### Security Model

Capabilities don't sandbox code. If a dependency declares `with(Network)`, it gets network access. What they provide is **auditability**. You can grep for `with(Network)` and find every function that touches the network. You can verify that your JSON parser has no capabilities. You can review dependency updates by diffing capability declarations.

### Capability Polymorphism

Concrete supports capability polymorphism:

```
fn map<T, U, cap C>(list: List<T>, f: fn(T) with(C) -> U) with(C) -> List<U> {
    ...
}
```

A capability variable like `C` is inferred from the function argument at the call site, then propagated through the caller just like any concrete capability set. This avoids duplicating generic combinators for every effect combination while keeping effect requirements explicit in the type.

### Parametricity

Generic functions cannot accidentally become effectful depending on instantiation. A function `fn map<T, U>(list: List<T>, f: fn(T) -> U) -> List<U>` is pure regardless of what `T` and `U` are. If `f` requires capabilities, that must be declared in the signature.

Capabilities are checked before monomorphization. When generic code is specialized to concrete types, capability requirements don't change. A pure generic function stays pure at every instantiation.

## Allocation

Allocation deserves special attention because it's often invisible. In most languages, many operations allocate behind your back: string concatenation, collection growth.

Concrete treats allocation as a capability, with explicit allocator passing inspired by Zig. Functions that allocate declare `with(Alloc)`. The call site binds which allocator:

```
fn main!() {
    let arena = Arena.new()
    defer arena.deinit()
    
    let list = create_list<Int>() with(Alloc = arena)
    push(&mut list, 42) with(Alloc = arena)
}
```

Inside `with(Alloc)`, the bound allocator propagates through nested calls. At the boundary, you see exactly where allocation happens and which allocator serves it.

Stack allocation does not require `Alloc`:

```
fn example() {
    let x: Int = 42                    // stack
    let arr: [Uint8; 100] = zeroed()   // stack
}
```

Allocation-free code is provably allocation-free.

### Allocator Binding Scope

Allocator binding is lexically scoped. A binding applies within the static extent of the call being evaluated and any nested calls that require `with(Alloc)`.

A nested binding may shadow an outer binding:

```
fn outer() with(Alloc) {
    inner()                         // uses outer binding
    inner() with(Alloc = arena2)    // shadows within this call
}
```

### Allocator Types

```
// General-purpose heap allocator
let gpa = GeneralPurposeAllocator.new()
defer gpa.deinit()

// Arena allocator, free everything at once
let arena = Arena.new(gpa)
defer arena.deinit()

// Fixed buffer allocator, no heap
let buf: [Uint8; 1024] = zeroed()
let fba = FixedBufferAllocator.new(&buf)
```

All allocators implement a common `Allocator` trait.

### Allocator Interface

```
trait Allocator {
    fn alloc<T>(&mut self, value: T) -> Result<Heap<T>, AllocError>
    fn alloc_array<T>(&mut self, count: Uint) -> Result<HeapArray<T>, AllocError>
    fn free<T>(&mut self, ptr: Heap<T>) -> T
    fn free_array<T>(&mut self, arr: HeapArray<T>)
    fn realloc_array<T>(&mut self, arr: HeapArray<T>, new_count: Uint) -> Result<HeapArray<T>, AllocError>
}
```

The interface is minimal. `alloc` returns owned heap memory, not a borrow. `alloc_array` handles dynamically sized buffers. `free` consumes heap ownership and returns the stored value. All operations take `&mut self`: allocators are stateful resources, not ambient services.

Custom allocators implement this trait. The standard library allocators (`GeneralPurposeAllocator`, `Arena`, `FixedBufferAllocator`) are implementations, not special cases.

### Heap Ownership

Heap allocation is represented explicitly in the type system:

```
let p: Heap<Point> = alloc(Point { x: 1.0, y: 2.0 }) with(Alloc = arena)
defer destroy(p)

let x = p->x
p->y = 4.0
```

`Heap<T>` is a linear owned type. Access goes through `->`, which borrows the heap value and makes heap access visible at the use site. `HeapArray<T>` is the dynamically sized counterpart used by collections.

## Error Handling

Errors are values, using `Result<T, E>` and the `?` operator for propagation:

```
fn parse(input: String) -> Result<Config, ParseError> {
    ...
}

fn load_config!() -> Result<Config, Error> {
    let f = open("config.toml")?
    defer destroy(f)
    
    let content = read(&f)
    let config = parse(content)?
    Ok(config)
}
```

The `?` operator propagates errors. When `?` triggers an early return, all `defer` statements in scope run first. Cleanup happens even on error paths.

No exceptions. No panic.

### Abort

Abort is immediate process termination, outside normal control flow and outside the language's semantic model. Following Zig's approach:

- Out-of-memory conditions trigger abort
- Stack overflow triggers abort
- Explicit `abort()` terminates immediately
- **Deferred cleanup does not run on abort**

`defer` is for normal control flow, not catastrophic failure. Abort is the escape hatch when `Result` isn't enough. The process stops. There are no guarantees about state after abort begins.

## What You're Giving Up

Concrete is not a general-purpose language. It's for code that must be correct: cryptographic implementations, financial systems, safety-critical software, blockchain infrastructure.

**No garbage collection.** Memory is managed through linear types and explicit destruction. No GC pauses, no unpredictable latency, no hidden memory pressure.

**No implicit allocation.** Allocation requires the `Alloc` capability. `grep with(Alloc)` finds every function that might touch the heap.

**No interior mutability.** All mutation flows through `&mut` references. An immutable reference `&T` guarantees immutability, no hidden mutation behind an immutable facade. This forbids patterns like shared caches and memoization behind shared references. If you need a cache, pass `&mut`. If you need lazy initialization, initialize before borrowing. For advanced patterns that genuinely require interior mutability, the standard library provides `UnsafeCell<T>` gated by the `Unsafe` capability.

**No reflection, no eval, no runtime metaprogramming.** All code paths are determined at compile time. There is no way to inspect types at runtime, call methods by name dynamically, or generate code during execution.

If macros are added in a future version, they will be constrained to preserve the "can a machine reason about this?" principle:

- **Hygienic** — no accidental variable capture
- **Phase-separated** — macro expansion completes before type checking
- **Syntactic** — macros transform syntax trees, not strings
- **Capability-tracked** — procedural macros that execute arbitrary code at compile time will require capability annotations, extending effect tracking to the compile-time phase

**No implicit global state.** All global interactions (file system, network, clock, environment) are mediated through capabilities.

**No variable shadowing.** Each variable name is unique within its scope.

**No null.** Optional values use `Option<T>`.

**No undefined behavior in safe code.** Kernel semantics are fully defined and proven sound. The `Unsafe` capability explicitly reintroduces the possibility of undefined behavior for FFI and low-level operations.

**No concurrency primitives.** The language provides no threads, no async/await, no channels. Concurrency is a library concern. This may change, but any future concurrency model must preserve determinism and linearity, likely through structured or deterministic concurrency. This is a design constraint, not an open question.

### Anti-Features Summary

| Concrete does not have | Rationale |
|------------------------|-----------|
| Garbage collection | Predictable latency, explicit resource management |
| Hidden control flow | Auditability, debuggability |
| Hidden allocation | Performance visibility, allocator control |
| Interior mutability | Simple reasoning, verification tractability |
| Reflection / eval | Static analysis, all paths known at compile time |
| Global mutable state | Effect tracking, reproducibility |
| Variable shadowing | Clarity, fewer subtle bugs |
| Null | Type safety via `Option<T>` |
| Exceptions | Errors as values, explicit propagation |
| Implicit conversions | No silent data loss or coercion |
| Operator overloading | Operators are primitive, not trait methods |
| Uninitialized variables | Memory safety |
| Macros | Undecided; if added, will be hygienic and capability-aware |
| Closures | Hidden captures are implicit allocation and data flow |
| Concurrency primitives | Undecided; must preserve linearity and determinism |
| Undefined behavior (in safe code) | Kernel semantics fully defined |

## Pattern Matching

Exhaustive pattern matching with linear type awareness:

```
fn describe(opt: Option<Int>) -> String {
    match opt {
        Option#Some { value } => string_concat("Got ", int_to_string(value)),
        Option#None {} => "Nothing"
    }
}
```

Linear types in patterns must be consumed:

```
fn handle!(result: Result<Data, File>) {
    match result {
        Result#Ok { value } => use_data(value),
        Result#Err { error } => destroy(error)
    }
}
```

Borrowing in patterns:

```
fn peek(opt: &Option<Int>) -> Int {
    match opt {
        &Option#Some { value } => value,
        &Option#None {} => 0
    }
}
```

## Traits

Traits provide bounded polymorphism with explicit static dispatch:

```
trait Printable {
    fn print(&self) with(Console)
}

trait Describable {
    fn describe(&self) -> String
}

fn print_all<T: Printable>(list: &List<T>) with(Console) {
    ...
}
```

### Receiver Modes and Linear Types

Trait methods take the receiver in one of three forms:

- `&self` — borrows the value immutably
- `&mut self` — borrows the value mutably
- `self` — takes ownership, consuming the value

If a trait method takes `self`, calling it consumes the value. This follows linear consumption rules:

```
trait Consume {
    fn consume(self)
}

fn use_once<T: Consume>(x: T) {
    x.consume()  // x is consumed here
    // x.consume()  // ERROR: x already consumed
}
```

A trait implementation for a linear type must respect the receiver mode. An `&self` method cannot consume the value. An `&mut self` method cannot let the value escape. A `self` method consumes it.

## Type Inference

Type inference is **local only**. Function signatures must be fully annotated. Inside bodies, local types may be inferred:

```
fn process(data: List<Int>) with(Alloc) -> List<Int> {
    let doubled = map(data, double)  // return type inferred
    let filtered = filter(doubled, is_positive)  // return type inferred
    filtered
}
```

You can always understand a function's interface without reading its body.

## Modules

```
pub fn open(path: String) with(File) -> Result<File, IOError> {
    ...
}

fn read(file: &File) with(File) -> String {
    ...
}

fn validate(path: String) -> Bool {
    ...
}
```

Visibility is `pub` or private by default. Multi-file modules use `mod name;` plus `import name.{symbol}`. 

### Capabilities as Public Contract

Capabilities are part of a function's signature and therefore part of the public API contract. Changing the required capability set of a public function is a breaking change. This applies in both directions: adding a capability requirement breaks callers who don't have it; removing one changes the function's guarantees.

When reviewing dependency updates, diff the capability declarations. A library that adds `with(Network)` to a function that previously had none is a significant change, even if the types remain identical.

```
mod filesystem;

import filesystem.{open, read, write};
```

## Unsafe, Trusted, and FFI

Concrete splits low-level safety into four layers:

1. **Capabilities** declare semantic effects in public signatures (`with(File)`, `with(Alloc)`). They propagate through the call graph and are auditable with `grep`.
2. **`trusted fn` / `trusted impl`** mark code that uses raw pointers internally but exposes a safe API. Inside trusted code, raw pointer dereference, assignment, pointer arithmetic, and pointer casts are allowed without leaking `Unsafe` to callers. The trust boundary is explicit in the source and tracked through the full IR pipeline and audit reports.
3. **`trusted extern fn`** marks narrow audited foreign bindings such as libc-style math wrappers. This is intentionally narrower than general FFI and shows up separately in reports.
4. **`with(Unsafe)`** gates foreign or semantically dangerous boundaries. Ordinary `extern fn` calls still require `with(Unsafe)`, even inside trusted code.

The `Unsafe` capability gates operations the type system cannot currently verify: foreign function calls, raw pointer dereference (outside trusted code), raw pointer assignment (outside trusted code), and unsafe pointer casts (outside trusted code).

`Unsafe` propagates through the call graph like any other capability. Grep for `with(Unsafe)` to find all foreign boundaries. Grep for `trusted` to find all internal trust boundaries.

### Raw Pointers

Raw pointers exist for FFI and low-level memory manipulation:

```
*const T         // immutable raw pointer
*mut T           // mutable raw pointer
```

Raw pointers are `Copy`. They carry no lifetime information and no linearity guarantees. This is safe because:

- Creating a raw pointer from a reference is safe.
- Holding a raw pointer is safe. It's a number.
- Using a raw pointer requires `Unsafe`. Dereference, assignment, and unsafe casts are gated.

```
fn to_ptr<T>(r: &T) -> *const T {
    return r as *const T;
}

fn store<T>(ptr: *mut T, value: T) with(Unsafe) {
    *ptr = value;
}
```

The key boundary is deliberate:

- **Safe**: reference-to-pointer casts like `&x as *const T` or `&mut x as *mut T`
- **Unsafe**: pointer dereference, pointer assignment, pointer-to-pointer casts, integer-to-pointer casts, pointer-to-integer casts, and other provenance-breaking operations

`Copy` does not imply usable. Raw pointers can be freely duplicated because they carry no guarantees. Safety is enforced at the point of use, not at the point of creation.

### Foreign Functions

Declare foreign functions with `extern fn`. Calling them normally requires `Unsafe`:

```
extern fn malloc(size: Uint) -> *mut Unit;
extern fn free(ptr: *mut Unit);

fn alloc_raw(size: Uint) with(Unsafe) -> *mut Unit {
    return malloc(size);
}
```

The compiler generates calling convention glue and links the symbol. Foreign signatures are restricted to FFI-safe types. Today that means primitive scalars, raw pointers, unit, and `#[repr(C)]` structs whose fields are themselves FFI-safe. A narrow audited subset can be declared as `trusted extern fn` so callers do not need `with(Unsafe)` for pure, well-understood foreign symbols. This is not a general safe-FFI escape hatch; it is a deliberately small carve-out.

### Layout and `#[repr(C)]`

Concrete now has an explicit FFI/layout surface:

```text
#[repr(C)]
struct Header {
    len: Uint,
    kind: u32,
}
```

The current rules are intentionally strict:

- `#[repr(C)]` structs cannot have generics
- every field of a `#[repr(C)]` struct must itself be FFI-safe
- `extern fn` parameters and returns must be FFI-safe
- `#[repr(packed)]` and `#[repr(align(N))]` exist, but the broader ABI/layout model is still being tightened

This is one of the current implementation frontiers. The language now has a real low-level layout surface, but the long-term goal is to make the ABI model as explicit and mechanically trustworthy as the rest of the language.

## Implementation

### Determinism

Concrete aims for **bit-for-bit reproducible builds**: same source + same compiler = identical binary. No timestamps, random seeds, or environment-dependent data in output.

For debugging, **deterministic replay**: random generation requires `Random` with explicit seed, system time requires `Clock`. Same inputs produce identical execution.

### The Grammar

LL(1). Every parsing decision with a single token of lookahead. No ambiguity, no backtracking.

This is a permanent design constraint, not an implementation detail. Future language evolution is bounded by what LL(1) can express. We accept this constraint for tooling simplicity and error message quality.

### Compilation Targets

**Native** via direct LLVM IR emission today, with SSA as the backend boundary. MLIR and additional backends remain possible later, but the important architectural rule is that they should plug in after SSA rather than creating parallel semantic backend paths.

### Tooling

Today Concrete ships with the compiler, a built-in test runner (`--test`), project metadata, examples, and more than 370 end-to-end tests. The compiler exposes audit-focused inspection modes (`--report caps|unsafe|layout|interface|mono`) and internal stage outputs (`--emit-core`, `--emit-ssa`). The testing strategy has expanded well beyond smoke tests: fuzzing, property tests, trace tests, report-consistency tests, and selected codegen differential tests are now part of the project’s confidence story. A formatter, richer package workflow, linter, and REPL are better described as planned tooling than finished tooling. The standard library now covers more than 30 modules, so the next priority is less “add basics” and more “deepen, harden, and make the public surface cleaner while pushing formalization.”

### Profiling and Tracing

Profiling and tracing are first-class:

- Built into the runtime, not bolted on
- Low overhead when disabled
- Structured output for tooling integration

Code is read more often than written, but executed more often than read. Performance visibility matters for systems programming.

## What You Can Say About Programs

If a program type-checks:

**"This function is pure."** No capabilities declared. No side effects, no IO, no allocation.

**"This resource is used exactly once."** Linear type. No leaks, no double-free, no use-after-free.

**"These are the only effects this code can perform."** Capability set is explicit and complete.

**"This code cannot escape the type system."** Unsafe operations require `with(Unsafe)`.

**"Allocation happens here, using this allocator."** Call site binds the allocator.

**"Cleanup happens here."** `defer destroy(x)` is visible.

**"This build is reproducible."** Same inputs, same binary.

Mechanical guarantees from a type system proven sound in Lean. Not conventions, proofs.

## Example

```
import FileSystem.{open, read, write}
import Parse.{parse_csv}

fn process_file(input_path: String, output_path: String) with(File, Alloc) -> Result<Unit, Error> {
    let in_file = open(input_path)?
    defer destroy(in_file)
    
    let content = read(&in_file)
    let data = parse_csv(content)?
    let output = transform(&data)
    
    let out_file = open(output_path)?
    defer destroy(out_file)
    
    write(&mut out_file, output)
    Ok(())
}

fn transform(data: &List<Row>) -> String {
    ...
}

fn main!() {
    let arena = Arena.new()
    defer arena.deinit()
    
    match process_file("input.csv", "output.txt") with(Alloc = arena) {
        Ok(()) => println("Done"),
        Err(e) => println("Error: " + e.message())
    }
}
```

Everything is visible: resource acquisition, cleanup scheduling, error propagation, allocator binding.

## Influences

The kernel calculus is formalized in Lean 4. Coq could serve the same role; we chose Lean for its performance and active development.

Austral shaped the type system more than any other language. Linear types in Concrete are strict: every value must be consumed exactly once. The capability system for effect tracking also comes from Austral.

From the broader systems-language tradition come borrowing, traits, error handling, and pattern matching. Concrete uses lexical regions instead of lifetime annotations, which keeps the model smaller and more explicit.

Zig's influence shows in explicit allocator passing and defer. Zig functions that allocate take an allocator parameter; Concrete expresses the same idea through `with(Alloc)` and allocator binding at call sites.

Go had defer first. Go also shipped gofmt, which ended style debates by making one canonical format. We plan to ship a formatter.

The `!` syntax for impure functions comes from Roc. `fn main!()` marks impurity at a glance.

Koka, Eff, and Frank are the algebraic effects languages. Concrete's capabilities are a simplified version of their effect systems. Capability polymorphism is now part of the language design and current implementation, though the overall effect system is still intentionally much smaller and more explicit than those languages.

Haskell proved that pure-by-default is practical. Clean had uniqueness types (precursor to linear types) and purity before Haskell did.

Cyclone pioneered region-based memory, the research line that led to Rust's lifetimes and our lexical regions. ATS showed linear types and theorem proving can coexist. Ada/SPARK proved formal verification works in production: avionics, rail, security-critical systems.

CompCert and seL4 established that you can mechanically verify real systems software. A verified C compiler and a verified microkernel. That's the standard we're aiming for.

These ideas work. We're combining them and proving the combination sound.

## Who Should Use This

Concrete trades convenience for explicitness, flexibility for auditability. Prototyping is slower. Some patterns become verbose. You'll miss interior mutability for certain data structures.

But for cryptographic primitives, consensus protocols, financial transaction systems, medical device firmware, the trade is worth it. Strong claims about program behavior, mechanically verified.

A language you can trust the way you trust mathematics: not because someone promises it works, but because you can check the proof.

---

## Quick Reference

| Annotation | Meaning |
|------------|---------|
| `fn foo() -> T` | Pure function, no capabilities |
| `fn foo!() -> T` | Shorthand for `with(Std)` |
| `fn foo() with(C) -> T` | Requires capability set `C` |
| `with(Alloc)` | Function may allocate |
| `with(Alloc = a)` | Bind allocator `a` at call site |
| `T` | Linear type, consumed exactly once |
| `struct Copy T` | Unrestricted type, freely duplicated |
| `&T` | Immutable reference |
| `&mut T` | Mutable reference |
| `*const T` / `*mut T` | Raw pointer (unsafe to dereference) |
| `borrow x as y in R { }` | Explicit borrow with named region |
| `defer expr` | Run `expr` at scope exit |
| `destroy(x)` | Consume via destructor |
| `extern fn foo(...)` | Foreign function binding |

---

## Appendix A: Standard Capabilities

The `Std` capability (accessed via `!`) bundles these individual capabilities:

| Capability | Gates |
|------------|-------|
| `File` | Open, read, write, close files. Directory operations. |
| `Network` | Sockets, HTTP, DNS resolution. |
| `Alloc` | Heap allocation. Requires allocator binding at call site. |
| `Clock` | System time, monotonic time, sleep. |
| `Random` | Random number generation. Requires explicit seed for reproducibility. |
| `Env` | Environment variables, command line arguments. |
| `Process` | Spawn processes, exit codes, signals. |
| `Console` | Stdin, stdout, stderr. |

Capabilities not in `Std`:

| Capability | Gates |
|------------|-------|
| `Unsafe` | Raw pointer operations, FFI calls, transmute, inline assembly. Never implicit. |

A function with no capability annotation is pure. A function with `!` has access to everything except `Unsafe`. A function with explicit `with(File, Alloc)` has exactly those capabilities.

Capabilities are not hierarchical. `Std` is a shorthand for a set, not a super-capability. You cannot request "half of Std."

---

## Appendix B: Open Questions

These are unresolved design decisions:

**Concurrency**

No concurrency primitives exist. The language is currently single-threaded. Any future model must preserve:
- Linearity (no data races from aliasing)
- Determinism (reproducible execution)
- Effect tracking (concurrency as capability)

Candidates: structured concurrency (like Trio/libdill), deterministic parallelism (like Haskell's `par`), actor model with linear message passing. Not decided.

**Effect Handlers**

Capabilities track effects but don't handle them. Full algebraic effects would allow:
```
fn with_mock_filesystem<T>(f: fn() with(File) -> T) -> T {
    handle File in f() {
        open(path) => resume(MockFile.new(path))
        read(file) => resume(mock_data)
    }
}
```

This enables testing, sandboxing, effect interception. Significant implementation complexity. Not committed.

**Module System**

Current design is still intentionally minimal. Open questions:
- Parameterized modules (functors)?
- Module-level capability restrictions?
- Separate compilation units built on file summaries?
- How much semantic authority should remain file-local before Core IR?

**FFI and ABI Model**

The implementation now has `#[repr(C)]`, FFI-safe validation, and explicit unsafe gating, but the ABI model is not finished. Remaining questions:
- Integer mappings (is `Int` C's `int` or `intptr_t`?)
- Complete struct and enum layout guarantees
- Calling conventions
- Nullable pointer representation
- String encoding at boundaries

**Variance**

Generic types have variance implications. `List<T>` is covariant in `T`. `fn(T) -> U` is contravariant in `T`. The spec doesn't address this. For linear types, variance interacts with consumption. Needs formalization.

**Macros**

No macro system. Options:
- None (keep it simple)
- Hygienic macros (Scheme-style)
- Procedural macros (Rust-style)
- Compile-time evaluation (Zig-style comptime)

Procedural macros would need capability restrictions. Not decided.

---

## Appendix C: Glossary

**Affine type**: A type whose values can be used at most once. Rust's ownership model is affine: you can drop a value without consuming it.

**Capability**: A token that grants permission to perform an effect. Functions declare required capabilities; callers must have them. Capabilities propagate: if `f` calls `g`, and `g` needs `File`, then `f` needs `File`.

**Consumption**: Using a linear value in a way that fulfills its "exactly once" obligation. Methods of consumption: pass to a function taking ownership, return, destructure via pattern match, call `destroy()`.

**Copy type**: A type exempt from linearity. Values can be duplicated freely. Must be explicitly marked. Cannot have destructors or linear fields.

**Destruction**: Consuming a linear value by invoking its destructor. `destroy(x)` calls the type's destructor and consumes `x`.

**Effect**: An observable interaction with the world outside pure computation: IO, allocation, mutation, non-determinism. Concrete tracks effects through capabilities.

**Elaboration**: The compiler phase that transforms checked surface syntax into typed Core IR. In the current compiler, parsing, resolution, checking, elaboration, Core validation, monomorphization, lowering, SSA verification/cleanup, and code emission are separate passes.

**Kernel**: The core calculus formalized in Lean. A small language with mechanically verified properties. The surface language elaborates into it.

**Lexical region**: A scope that bounds reference lifetimes. References created in a region cannot escape it. Unlike Rust's lifetime parameters, regions are always lexical and never appear in signatures.

**Linear type**: A type whose values must be used exactly once. Not zero (leak), not twice (double-use). Concrete's default.

**Purity**: Absence of effects. A pure function computes a result from its inputs without IO, allocation, or mutation. In Concrete, functions without capability annotations are pure.

**Raw pointer**: A `*const T` or `*mut T` value. Carries no lifetime or linearity information. Safe to create and hold; unsafe to dereference.

**Reference**: A borrowed view of a value. `&T` for immutable, `&mut T` for mutable. The original value is inaccessible while borrowed.

**Region**: See lexical region.

**Std**: The standard capability set. Shorthand for `File`, `Network`, `Alloc`, `Clock`, `Random`, `Env`, `Process`, `Console`. Excludes `Unsafe`.

**Unsafe**: The capability that permits operations the type system cannot verify: FFI, raw pointer dereference, transmute.

---

## Appendix D: Comparison Table

| Feature | Concrete | Rust | Zig | Austral | Go |
|---------|----------|------|-----|---------|-----|
| Memory safety | Linear types | Ownership + borrow checker | Runtime checks (optional) | Linear types | GC |
| Linearity | Strict (exactly once) | Affine (at most once) | None | Strict | None |
| GC | None | None | None | None | Yes |
| Effect tracking | Capabilities | None | None | Capabilities | None |
| Pure by default | Yes | No | No | Yes | No |
| Explicit allocation | Capability + binding | Global allocator | Allocator parameter | No | GC |
| Null | None (`Option<T>`) | None (`Option<T>`) | Optional (`?T`) | None (`Option[T]`) | Yes (`nil`) |
| Exceptions | None | Panic (discouraged) | None | None | Panic |
| Error handling | `Result` + `?` | `Result` + `?` | Error unions | `Result` | Multiple returns |
| Lifetime annotations | None (lexical regions) | Yes | None | None | N/A (GC) |
| Formal verification | Kernel in Lean | External tools | None | None | None |
| Defer | Yes | No (RAII) | Yes | No | Yes |
| Interior mutability | None | `Cell`, `RefCell`, etc. | Pointers | None | Pointers |
| Unsafe escape hatch | `with(Unsafe)` | `unsafe` blocks | No safe/unsafe distinction | `Unsafe_Module` | No distinction |
| Macros | None (undecided) | Procedural + declarative | Comptime | None | None |
| Concurrency | None (undecided) | `async`, threads, channels | Threads, async | None | Goroutines, channels |
| Formatter | Planned | rustfmt (separate) | zig fmt | None | gofmt |
| Grammar | LL(1) | Complex | Simple | Simple | LALR |

---

## Appendix E: Error Messages

These are representative error messages. The actual compiler may differ.

**Linearity violation: value not consumed**
```
error[E0201]: linear value `f` is never consumed
  --> src/main.con:4:9
   |
 4 |     let f = open("data.txt")
   |         ^ this value has type `File` which is linear
   |
   = help: linear values must be consumed exactly once
   = help: add `defer destroy(f)` or pass `f` to a function that takes ownership
```

**Linearity violation: value consumed twice**
```
error[E0202]: value `f` consumed twice
  --> src/main.con:7:12
   |
 5 |     let content = read_all(f)
   |                           - first consumption here
 6 |     
 7 |     destroy(f)
   |            ^ second consumption here
   |
   = help: after passing `f` to `read_all`, you no longer own it
```

**Borrow escape**
```
error[E0301]: reference cannot escape its region
  --> src/main.con:3:12
   |
 2 |     borrow data as r in R {
   |                       --- region R starts here
 3 |         return r
   |                ^ cannot return reference with region R
 4 |     }
   |     - region R ends here
   |
   = help: references are only valid within their borrow region
```

**Missing capability**
```
error[E0401]: function requires capability `Network` which is not available
  --> src/main.con:8:5
   |
 8 |     fetch(url)
   |     ^^^^^^^^^^ requires `Network`
   |
   = note: the current function has capabilities: {File, Alloc}
   = help: add `Network` to the function's capability declaration:
   |
 2 | fn process(url: String) with(File, Alloc, Network) -> Result<Data, Error>
   |                                    +++++++++
```

**Mutable borrow conflict**
```
error[E0302]: cannot borrow `data` as immutable because it is already borrowed as mutable
  --> src/main.con:4:17
   |
 3 |     borrow mut data as m in R {
   |                       - mutable borrow occurs here
 4 |         let len = length(&data)
   |                          ^^^^^ immutable borrow attempted here
   |
   = help: mutable borrows are exclusive; no other borrows allowed
```

**Unsafe operation without capability**
```
error[E0501]: operation requires `Unsafe` capability
  --> src/main.con:6:5
   |
 6 |     ptr_read(addr)
   |     ^^^^^^^^^^^^^^ unsafe operation
   |
   = note: reading from raw pointers may cause undefined behavior
   = help: add `Unsafe` to the function's capabilities:
   |
 2 | fn dangerous(addr: *const Int) with(Unsafe) -> Int
   |                                  ++++++++++++
```

---

## References

### Languages

- [Lean 4](https://lean-lang.org/) — theorem prover and programming language
- [Austral](https://austral-lang.org/) — linear types and capabilities for systems programming
  - [Specification](https://austral-lang.org/spec/spec.html)
- [Rust](https://www.rust-lang.org/) — ownership, borrowing, traits
- [Zig](https://ziglang.org/) — explicit allocators, defer, no hidden control flow
- [Roc](https://www.roc-lang.org/) — pure functional, `!` for effects
- [Koka](https://koka-lang.github.io/koka/doc/index.html) — algebraic effects and handlers
- [Eff](https://www.eff-lang.org/) — algebraic effects research language
- [Frank](https://github.com/frank-lang/frank) — effects as calling conventions
- [Clean](https://clean.cs.ru.nl/) — uniqueness types, pure by default
- [ATS](https://www.ats-lang.org/) — linear types with theorem proving
- [Cyclone](https://cyclone.thelanguage.org/) — region-based memory for C
- [Ada/SPARK](https://www.adacore.com/about-spark) — formal verification in systems programming

### Verified Systems

- [CompCert](https://compcert.org/) — verified C compiler
- [seL4](https://sel4.systems/) — verified microkernel
- [CertiKOS](https://flint.cs.yale.edu/certikos/) — verified concurrent OS kernel
- [Iris](https://iris-project.org/) — higher-order concurrent separation logic

### Papers

- [Linear Logic](https://homepages.inf.ed.ac.uk/wadler/topics/linear-logic.html) — Wadler's papers on linear logic
- [Linearity and Uniqueness: An Entente Cordiale](https://granule-project.github.io/papers/esop22-paper.pdf) — linear vs unique vs affine
- [Cyclone](https://cyclone.thelanguage.org/) — region-based memory safety for C
- [An Introduction to Algebraic Effects and Handlers](https://www.eff-lang.org/handlers-tutorial.pdf) — Matija Pretnar
- [Capability Myths Demolished](https://srl.cs.jhu.edu/pubs/SRL2003-02.pdf) — what capabilities actually provide
- [The Next 700 Programming Languages](https://www.cs.cmu.edu/~crary/819-f09/Landin66.pdf) — Landin's classic
- [Hints on Programming Language Design](https://www.cs.yale.edu/flint/cs428/doc/HintsPL.pdf) — Tony Hoare
- [Growing a Language](https://www.cs.virginia.edu/~evans/cs655/readings/steele.pdf) — Guy Steele
- [RustBelt: Securing the Foundations of the Rust Programming Language](https://plv.mpi-sws.org/rustbelt/popl18/paper.pdf) — formal verification of Rust
- [Stacked Borrows: An Aliasing Model for Rust](https://plv.mpi-sws.org/rustbelt/stacked-borrows/paper.pdf) — Ralf Jung on aliasing
- [Ownership is Theft: Experiences Building an Embedded OS in Rust](https://patpannuto.com/pubs/levy15ownership.pdf) — Tock OS
- [A History of Haskell: Being Lazy with Class](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/history.pdf) — design decisions
- [Why Functional Programming Matters](https://www.cs.kent.ac.uk/people/staff/dat/miranda/whyfp90.pdf) — John Hughes
- [On the Criteria To Be Used in Decomposing Systems into Modules](https://www.win.tue.nl/~wstomv/edu/2ip30/references/criteria_for_modularization.pdf) — Parnas
- [Clean](https://clean.cs.ru.nl/) — uniqueness types specification
- [Using Lightweight Formal Methods to Validate a Key-Value Storage Node](https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3) — practical verification at AWS

### Blog Posts

**Language Design Philosophy**
- [Worse is Better](https://www.dreamsongs.com/RiseOfWorseIsBetter.html) — Richard Gabriel on simplicity vs correctness
- [The Hundred-Year Language](https://paulgraham.com/hundred.html) — Paul Graham
- [Less is more: language features](https://blog.ploeh.dk/2015/04/13/less-is-more-language-features/) — Mark Seemann on constraints
- [Out of the Tar Pit](https://curtclifton.net/papers/MosessonClifton06.pdf) — Moseley and Marks on complexity
- [Design Principles Behind Smalltalk](https://www.cs.virginia.edu/~evans/cs655/readings/smalltalk.html) — Dan Ingalls
- [What to Know Before Debating Type Systems](https://cdsmith.wordpress.com/2011/01/09/an-old-article-i-wrote/) — Chris Smith
- [Execution in the Kingdom of Nouns](https://steve-yegge.blogspot.com/2006/03/execution-in-kingdom-of-nouns.html) — Steve Yegge

**Austral and Linear Types**
- [Introducing Austral](https://borretti.me/article/introducing-austral) — Fernando Borretti's rationale
- [How Austral's Linear Type Checker Works](https://borretti.me/article/how-australs-linear-type-checker-works) — implementation decisions
- [How Capabilities Work in Austral](https://borretti.me/article/how-capabilities-work-austral) — how capabilities compose
- [Type Systems for Memory Safety](https://borretti.me/article/type-systems-memory-safety) — survey of approaches
- [Linear types can change the world!](https://homepages.inf.ed.ac.uk/wadler/topics/linear-logic.html) — Wadler
- [Retrofitting Linear Types](https://www.tweag.io/blog/2017-03-13-linear-types/) — adding linear types to Haskell

**Rust Design Decisions**
- [The Problem with Single-threaded Shared Mutability](https://manishearth.github.io/blog/2015/05/17/the-problem-with-shared-mutability/) — why Rust forbids it
- [Rust: A unique perspective](https://limpet.net/mbrubeck/2019/02/07/rust-a-unique-perspective.html) — ownership from first principles
- [The Edition Guide: Non-Lexical Lifetimes](https://doc.rust-lang.org/edition-guide/rust-2018/ownership-and-lifetimes/non-lexical-lifetimes.html) — why Rust moved beyond lexical scopes
- [Polonius: the future of the borrow checker](https://smallcultfollowing.com/babysteps/blog/2018/04/27/an-alias-based-formulation-of-the-borrow-checker/) — Niko Matsakis
- [After NLL: Moving from borrowed data](https://smallcultfollowing.com/babysteps/blog/2018/11/10/after-nll-moving-from-borrowed-data-and-the-sentinel-pattern/) — borrow checker limitations
- [Ralf Jung's Blog](https://www.ralfj.de/blog/) — Stacked Borrows, unsafe, formal semantics
- [Learn Rust With Entirely Too Many Linked Lists](https://rust-unofficial.github.io/too-many-lists/) — ownership through pain
- [The Rustonomicon](https://doc.rust-lang.org/nomicon/) — dark arts of unsafe Rust

**Graydon Hoare (Rust creator)**
- [The Rust I Wanted Had No Future](https://graydon2.dreamwidth.org/307105.html) — original vision
- [Not Rust](https://graydon2.dreamwidth.org/307291.html) — what Rust deliberately avoided
- [What next for compiled languages?](https://graydon2.dreamwidth.org/253769.html) — language evolution

**Zig Design Decisions**
- [Allocgate](https://github.com/ziglang/zig/issues/10052) — why Zig's allocator design changed
- [What is Zig's Comptime](https://kristoff.it/blog/what-is-zig-comptime/) — compile-time execution design

**Effects and Capabilities**
- [Algebraic Effects for the Rest of Us](https://overreacted.io/algebraic-effects-for-the-rest-of-us/) — Dan Abramov
- [What Color is Your Function?](https://journal.stuffwithstuff.com/2015/02/01/what-color-is-your-function/) — Bob Nystrom on effect tracking
- [Structured Concurrency](https://vorpus.org/blog/notes-on-structured-concurrency-or-go-statement-considered-harmful/) — Nathaniel Smith
- [Eff Programming Language](https://www.eff-lang.org/) — algebraic effects research language
- [Koka: Programming with Row-polymorphic Effect Types](https://koka-lang.github.io/koka/doc/book.html) — official book

**Roc and Purity**
- [Roc FAQ](https://www.roc-lang.org/faq) — official FAQ and design rationale
- [Why Roc Uses Platform/App Split](https://www.roc-lang.org/platforms) — effect isolation design

**Go Design Decisions**
- [Go at Google: Language Design in the Service of Software Engineering](https://go.dev/talks/2012/splash.article) — Rob Pike
- [Simplicity is Complicated](https://go.dev/talks/2015/simplicity-is-complicated.slide) — Rob Pike
- [Errors are values](https://go.dev/blog/errors-are-values) — Rob Pike
- [Go Proverbs](https://go-proverbs.github.io/) — design philosophy
- [Toward Go 2](https://go.dev/blog/toward-go2) — Russ Cox on language evolution

**Memory and Allocators**
- [Untangling Lifetimes: The Arena Allocator](https://www.rfleury.com/p/untangling-lifetimes-the-arena-allocator) — Ryan Fleury
- [Always Bump Downwards](https://fitzgeraldnick.com/2019/11/01/always-bump-downwards.html) — Nick Fitzgerald
- [Memory Allocation Strategies](https://www.gingerbill.org/series/memory-allocation-strategies/) — Bill Hall's series

**Error Handling Design**
- [The Error Model](https://joeduffyblog.com/2016/02/07/the-error-model/) — Joe Duffy on Midori's approach
- [Error Handling in a Correctness-Critical Rust Project](https://sled.rs/errors) — sled database

**Formal Methods in Practice**
- [Proofs About Programs](https://www.hillelwayne.com/post/theorem-prover-showdown/) — Hillel Wayne
- [Formal Methods Only Solve Half My Problems](https://brooker.co.za/blog/2022/06/02/formal.html) — Marc Brooker at AWS
- [How AWS Uses Formal Methods](https://lamport.azurewebsites.net/tla/amazon-excerpt.html) — Amazon's TLA+ experience

**Lean 4**
- [Functional Programming in Lean](https://lean-lang.org/functional_programming_in_lean/) — official book
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) — official book
- [Metaprogramming in Lean 4](https://github.com/leanprover-community/lean4-metaprogramming-book) — macros and tactics

**Type System Design**
- [Parse, Don't Validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) — Alexis King
- [Names Are Not Type Safety](https://lexi-lambda.github.io/blog/2020/11/01/names-are-not-type-safety/) — Alexis King
- [Types as Axioms, or: Playing God with Static Types](https://lexi-lambda.github.io/blog/2020/08/13/types-as-axioms-or-playing-god-with-static-types/) — Alexis King
- [The Expression Problem](https://homepages.inf.ed.ac.uk/wadler/papers/expression/expression.txt) — Philip Wadler

**Bob Harper**
- [Dynamic languages are static languages](https://existentialtype.wordpress.com/2011/03/19/dynamic-languages-are-static-languages/)
- [Modules matter most](https://existentialtype.wordpress.com/2011/04/16/modules-matter-most/)

### Talks

- [Effects for Less](https://www.youtube.com/watch?v=0jI-AlWEwYI) — Alexis King on effects (essential)
- [The Road to Zig 1.0](https://www.youtube.com/watch?v=Unq712gqu2U) — Andrew Kelley
- [Is It Time to Rewrite the OS in Rust?](https://www.youtube.com/watch?v=HgtRAbE1nBM) — Bryan Cantrill
- [Propositions as Types](https://www.youtube.com/watch?v=IOiZatlZtGU) — Philip Wadler
- [Correctness by Construction](https://www.youtube.com/watch?v=nV3r1rB5_6E) — Derek Dreyer on RustBelt
- [Simple Made Easy](https://www.infoq.com/presentations/Simple-Made-Easy/) — Rich Hickey
- [Constraints Liberate, Liberties Constrain](https://www.youtube.com/watch?v=GqmsQeSzMdw) — Runar Bjarnason
- [Growing a Language](https://www.youtube.com/watch?v=_ahvzDzKdB0) — Guy Steele (watch this)
- [Why Algebraic Effects Matter](https://www.youtube.com/watch?v=7GcrT0SBSnI) — Daan Leijen
- [Outperforming Imperative with Pure Functional Languages](https://www.youtube.com/watch?v=vzfy4EKwG_Y) — Richard Feldman
- [Why Roc?](https://www.youtube.com/watch?v=cpQwtwVKAfU) — Richard Feldman
- [Preventing the Collapse of Civilization](https://www.youtube.com/watch?v=pW-SOdj4Kkk) — Jonathan Blow on why new languages matter
- [Ideas about a new programming language for games](https://www.youtube.com/watch?v=TH9VCN6UkyQ) — Jonathan Blow on Jai
- [Linear Types for Low-latency, High-throughput Systems](https://www.youtube.com/watch?v=t0mhvd3-60Y) — Jean-Philippe Bernardy
- [seL4 and Formal Verification](https://www.youtube.com/watch?v=Sj3b8Sltx1s) — Gernot Heiser

### Books

- [Types and Programming Languages](https://www.cis.upenn.edu/~bcpierce/tapl/) — Pierce
- [Practical Foundations for Programming Languages](https://www.cs.cmu.edu/~rwh/pfpl/) — Harper
- [Certified Programming with Dependent Types](https://adam.chlipala.net/cpdt/) — Chlipala
- [Software Foundations](https://softwarefoundations.cis.upenn.edu/) — interactive Coq textbook
- [Programming Language Foundations in Agda](https://plfa.github.io/) — Wadler and Kokke
- [The Little Typer](https://mitpress.mit.edu/9780262536431/the-little-typer/) — Friedman and Christiansen
- [Crafting Interpreters](https://craftinginterpreters.com/) — Bob Nystrom
