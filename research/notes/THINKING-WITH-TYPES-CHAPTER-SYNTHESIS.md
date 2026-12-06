# Thinking with Types — Chapter Synthesis

## Source identity and evidence boundary

- **Source:** Sandy Maguire, *Thinking with Types: Type-Level Programming in Haskell*.
- **Supplied file:** `Thinking_with_Types_Type_level_Progr_z_library_sk,_1lib_sk,.pdf`.
- **Edition evidence:** The supplied copyright page identifies the first edition, copyright 2018.
- **Locator convention:** Printed-page chapter starts below are transcribed from the supplied table of contents. They are not PDF physical-page indices.
- **Synthesis basis:** Supplied PDF table of contents, introduction, and extracted chapter text. The book targets intermediate-to-proficient Haskell programmers; it is not a beginner Haskell text.
- **Currency warning:** The source reflects the GHC/type-level programming ecosystem around 2018. Language extensions, compiler behavior, package APIs, and examples must be checked against current GHC and library documentation before reuse.

## Central thesis

Types can encode invariants and relationships that would otherwise be checked only at runtime. Haskell's kind system, promoted data, type families, GADTs, constraints, and indexed abstractions allow programs to move selected correctness conditions into compile-time reasoning. This increases expressive power but also increases complexity, compile-time cost, and the importance of understandable error messages.

## Chapter-by-chapter synthesis

### 1. The Algebra Behind Types — printed p. 7

**Core idea:** Type constructors can be understood through algebraic structure, cardinality, and isomorphism.

- Sum types represent alternatives; product types represent combinations; function types have exponential structure.
- Isomorphisms reveal when two representations encode the same information in different forms.
- The Curry–Howard correspondence connects propositions with types and proofs with programs, providing a conceptual basis for using types to express invariants.
- Canonical representations can simplify reasoning by choosing one normalized form for a concept.

**Application:** Model domain alternatives with explicit sum types and required fields with product types. Use type-level encodings only when the invariant materially improves correctness and remains understandable to maintainers.

### 2. Terms, Types and Kinds — printed p. 19

**Core idea:** Haskell has multiple levels of classification: values have types, and types have kinds. Data kinds and promotion allow selected values to participate in type-level computation.

- Kinds classify type constructors and describe how they accept type arguments.
- DataKinds promotes data constructors and built-in types such as symbols, natural numbers, lists, and tuples into the type level.
- Type-level functions compute types or constraints from type-level inputs.
- Type applications and kind signatures make otherwise implicit relationships explicit.

**Application:** Read kind signatures before writing advanced type families. Keep type-level APIs small and document the relationship between promoted domain values and runtime values.

### 3. Variance — printed p. 35

**Core idea:** Variance describes how a type constructor's behavior changes when its type argument is replaced by a subtype or related type.

- Covariant, contravariant, and invariant positions constrain safe substitution.
- Function arguments and results have different variance behavior.
- Understanding variance helps explain which abstractions can be generalized safely and why some coercions are invalid.

**Application:** Use variance reasoning when designing generic APIs, wrappers, and type constructors. Do not use coercion as a shortcut around a type relationship that has not been proved safe.

### 4. Working with Types — printed p. 43

**Core idea:** Type scoping, explicit type applications, ambiguity, and non-injective type families affect how GHC resolves type-level programs.

- Type variables have scope and may need explicit quantification or applications.
- Type applications let callers choose type arguments that inference cannot determine reliably.
- Ambiguous types and non-injective families can make a function's intended type underdetermined.

**Application:** Make type-level dependencies explicit at API boundaries. Prefer a design that supports inference where possible, but use explicit applications and scoped variables when they clarify intent.

### 5. Constraints and GADTs — printed p. 51

**Core idea:** Constraints and Generalized Algebraic Data Types let constructors carry evidence that refines the types available in a branch.

- GADTs can encode indexed alternatives whose constructors establish different type equalities.
- Pattern matching can reveal evidence and refine the type of values.
- Heterogeneous lists illustrate how type-level structure can describe collections whose elements have different types.

**Application:** Use GADTs for closed sets of states or operations where each constructor carries a meaningful invariant. Keep the runtime representation and pattern-match behavior simple enough to audit.

### 6. Rank-N Types — printed p. 61

**Core idea:** Higher-rank polymorphism allows universally quantified type variables to appear inside function arguments, enabling stronger abstraction boundaries.

- Rank describes the nesting of universal quantification in a type.
- Rank-N types can express functions that accept polymorphic callbacks rather than one monomorphic instantiation.
- Continuation-style abstractions demonstrate how higher-rank types constrain resource use and control flow.

**Application:** Use higher-rank types when a callback must remain polymorphic or when a scope-bound API needs to prevent values escaping. Avoid introducing them solely for theoretical generality.

### 7. Existential Types — printed p. 71

**Core idea:** Existential types hide a type while preserving a package of values and evidence about that hidden type.

- Existential packaging allows heterogeneous values to share a common outer representation.
- Eliminators control how hidden values can be used without exposing their concrete type.
- Dynamic types and generalized constraint-kinded existentials illustrate different ways to carry hidden type information and evidence.

**Application:** Use existential packaging for plugin registries or heterogeneous collections only when the abstraction boundary is explicit. Preserve the operations needed by consumers and avoid unsafe unpacking assumptions.

### 8. Roles — printed p. 85

**Core idea:** Roles describe how type parameters participate in representational equality and determine when `Coercible` can safely reuse a representation.

- Nominal, representational, and phantom roles constrain which type arguments may be coerced.
- Coercions can be efficient, but exposing representational equality can violate invariants if a wrapper's parameter is semantically significant.
- Role annotations can strengthen abstraction boundaries.

**Application:** Review role inference for newtypes and public abstractions. Use role annotations to protect invariants; never treat `coerce` as proof that two domain concepts are interchangeable.

### 9. Associated Type Families — printed p. 97

**Core idea:** Associated type families connect type-level results to class instances and can derive types from schemas or other type-level descriptions.

- Type families compute type-level results from inputs.
- Associated families tie those results to a class-level abstraction.
- The book demonstrates building types from schemas and generating associated terms.

**Application:** Use associated families when a type-class operation has a natural type-level result. Define clear equations, keep reductions tractable, and test compile-time behavior across representative instances.

### 10. First Class Families — printed p. 107

**Core idea:** Defunctionalization represents type-level functions as first-class symbols that can be passed, composed, and evaluated through a common interface.

- Type-level functions do not behave exactly like ordinary runtime functions.
- Defunctionalization provides a representation for higher-order type-level programming.
- Ad-hoc polymorphism can be expressed through families and evaluation machinery.

**Application:** Use this machinery when reusable higher-order type-level abstractions are genuinely needed. Document evaluation steps and avoid opaque type-level indirection that makes compiler errors unreadable.

### 11. Extensible Data — printed p. 119

**Core idea:** Open sums and open products support extensible heterogeneous data structures whose available alternatives or fields are represented at the type level.

- Open sums represent a value selected from a type-level list of alternatives.
- Open products represent keyed heterogeneous fields.
- Type-level lookup and uniqueness constraints can prevent invalid access or duplicate keys.
- Overloaded labels can improve the ergonomics of keyed data.

**Application:** Use extensible records or variants when compile-time schema composition is a real requirement. Preserve invariants between the type-level schema and runtime storage, and test duplicate/missing-key errors.

### 12. Custom Type Errors — printed p. 133

**Core idea:** Advanced type-level APIs should explain invalid programs in terms that users can act on.

- Compiler errors are part of the user experience of a type-level library.
- Custom type errors can replace obscure reduction failures with domain-specific explanations.
- Error messages should identify the violated constraint and, where possible, the expected alternative.

**Application:** Design negative compile-time tests for common misuse and assert that errors remain understandable after refactoring. Treat diagnostics as part of API quality.

### 13. Generics — printed p. 141

**Core idea:** Generic representations expose datatype structure so reusable operations can be derived across many types.

- Generic representations encode constructors and fields in a uniform form.
- Structural polymorphism can derive behavior from that representation.
- Metadata can expose constructor and selector information.
- Performance and abstraction costs must be measured; generalized representations are not automatically free.
- Kan extensions provide a more abstract mathematical perspective on generic programming.

**Application:** Use generics to remove genuine duplication in serialization, validation, or traversal. Benchmark generated implementations and inspect representation costs for performance-sensitive paths.

### 14. Indexed Monads — printed p. 169

**Core idea:** Indexed monads extend ordinary monadic sequencing with state indices that describe how an operation changes the program's state or protocol.

- The type of a computation can encode its precondition and postcondition.
- Indexed operations can prevent invalid sequences from typechecking.
- Linear allocation examples show how resource state can be reflected in types.

**Application:** Consider indexed abstractions for protocols, resource lifecycles, and state machines where invalid ordering is costly. Keep runtime checks where external input or effects can violate assumptions.

### 15. Dependent Types — printed p. 181

**Core idea:** Dependent-style programming connects types more closely to values, enabling richer invariants and proofs within Haskell's available type-level machinery.

- The chapter surveys practical and generalized encodings, the singletons package, and dependent pairs.
- Singleton values bridge runtime values and type-level representations.
- Structured logging illustrates how dependent pairs can keep a value associated with type-level information.
- These techniques are powerful but can increase compiler complexity and maintenance burden.

**Application:** Use dependent-style techniques selectively for domain invariants that benefit from compile-time enforcement. Isolate advanced machinery behind small APIs and retain runtime validation at trust boundaries.

## Cross-chapter engineering principles

1. Encode invariants only when the compile-time guarantee is worth the abstraction cost.
2. Keep type-level APIs and representations small, documented, and testable.
3. Prefer safe abstractions and explicit evidence over unchecked coercion.
4. Treat compiler diagnostics as part of the developer experience.
5. Use negative compile-time tests to prove that invalid states are rejected.
6. Measure compile time, binary/runtime performance, and maintenance cost.
7. Keep external data validation at runtime even when internal types are strongly constrained.

## Applied checklist for type-level libraries

- [ ] Domain invariants are written down before encoding them in types.
- [ ] Kind signatures and type-family equations are documented.
- [ ] Coercion and role behavior preserve abstraction boundaries.
- [ ] GADT/existential APIs expose only safe eliminators.
- [ ] Type-level reductions remain tractable for expected use cases.
- [ ] Negative compile-time tests cover invalid states and misuse.
- [ ] Custom errors are understandable and stable enough to be useful.
- [ ] Generic/type-level abstractions are benchmarked where performance matters.
- [ ] Runtime inputs are validated before they are converted into trusted typed values.
- [ ] Current GHC and package versions are checked before adopting examples.

## Currency note

The book is a 2018 first edition. Verify language extensions, compiler support, type-family behavior, GHC diagnostics, and package APIs against current GHC and Haskell library documentation. Treat code snippets as educational patterns until compiled against the project's pinned toolchain.
