/-!
# Smith's Conjecture 5.2 (arXiv 1806.01821) fails: rank counts checked by the Lean kernel

Conjecture 5.2 says every interval of the poset of graphs under induced containment, and of its subposet of connected
graphs, is rank-unimodal. For a graph G, the interval [K₁, G] has, at rank k, the isomorphism classes of k-vertex induced
subgraphs of G (connected ones, for the connected poset).

Here the isomorphism class of an induced subgraph on vertex set S is identified by its canonical code: the smallest
adjacency code over all orderings of S that list vertices by nondecreasing degree (in the induced subgraph). Isomorphic
subgraphs have the same degree sequence, so the same set of admissible codes; equal codes give an isomorphism. So two
vertex sets get the same code exactly when their induced subgraphs are isomorphic, and counting distinct codes counts classes. Lean core only; every fact is closed by `decide +kernel`.
-/
namespace GraphPoset

def mem (v S : Nat) : Bool := Nat.testBit S v

def insertAll (x : Nat) : List Nat → List (List Nat)
  | [] => [[x]]
  | y :: ys => (x :: y :: ys) :: (insertAll x ys).map (y :: ·)
def perms : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => (perms xs).flatMap (insertAll x)

structure G where
  n : Nat
  adj : List Nat

variable (g : G)
def G.verts : List Nat := List.range g.n
def G.edge (u v : Nat) : Bool := mem v (g.adj.getD u 0)
def G.card (S : Nat) : Nat := g.verts.countP (fun v => mem v S)
def G.elems (S : Nat) : List Nat := g.verts.filter (fun v => mem v S)

/-- adjacency code of the ordering `l`: bit i·k + j set when l[i] ~ l[j], for i < j -/
def G.code (l : List Nat) : Nat :=
  let k := l.length
  (List.range k).foldl (fun acc i => (List.range k).foldl (fun acc j =>
    if i < j && g.edge (l.getD i 0) (l.getD j 0) then acc ||| (1 <<< (i * k + j)) else acc) acc) 0
def G.deg (S v : Nat) : Nat := g.card (g.adj.getD v 0 &&& S)
def insertBy (f : Nat → Nat) (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if f x ≤ f y then x :: y :: ys else y :: insertBy f x ys
def sortBy (f : Nat → Nat) (l : List Nat) : List Nat := l.foldr (insertBy f) []
/-- split a list into maximal runs with equal `f` value -/
def runs (f : Nat → Nat) : List Nat → List (List Nat)
  | [] => []
  | x :: xs => match runs f xs with
    | (y :: ys) :: rest => if f x == f y then (x :: y :: ys) :: rest else [x] :: (y :: ys) :: rest
    | _ => [[x]]
/-- orderings of S by nondecreasing degree: any order inside each block of equal degree -/
def G.orderings (S : Nat) : List (List Nat) :=
  (runs (g.deg S) (sortBy (g.deg S) (g.elems S))).foldr (fun b acc => (perms b).flatMap (fun p => acc.map (p ++ ·))) [[]]
def G.canon (S : Nat) : Nat := ((g.orderings S).map g.code).foldl min (2 ^ 64)

/-- vertices of S reachable inside S from its smallest vertex -/
def G.grow (g : G) (S : Nat) : Nat → Nat → Nat
  | 0, T => T
  | k + 1, T => g.grow S k (g.verts.foldl (fun U v => if mem v T then U ||| (g.adj.getD v 0 &&& S) else U) T)
def G.connected (S : Nat) : Bool :=
  match g.elems S with
  | [] => false
  | v :: _ => g.grow S g.n (1 <<< v) == S

def G.classes (onlyConnected : Bool) (k : Nat) : Nat :=
  (((List.range (2 ^ g.n)).filter (fun S => g.card S == k && (!onlyConnected || g.connected S))).map g.canon).eraseDups.length

def G.ranks (onlyConnected : Bool) : List Nat := (List.range g.n).map (fun k => g.classes onlyConnected (k + 1))

/-- `FEhf?`: the 6-cycle a1 b1 a2 b2 a3 b3 plus a vertex joined to a1, a2, a3 -/
def g7 : G := ⟨7, [88, 104, 112, 3, 5, 6, 7]⟩
/-- connected induced subgraphs by order: 1, 1, 1, 3, 2, 3, 1 — not unimodal (3, 2, 3) -/
theorem g7_connected_ranks : g7.ranks true = [1, 1, 1, 3, 2, 3, 1] := by decide +kernel
theorem g7_is_connected : g7.connected (2 ^ 7 - 1) = true := by decide +kernel

-- The all-graphs counterexample `G?zVf_` (ranks 1, 2, 3, 6, 5, 6, 2, 1) is checked by `verify/check_graph_poset.py` and the
-- nauty search; `decide +kernel` on it needed more memory than the machine had spare.

end GraphPoset

#print axioms GraphPoset.g7_connected_ranks
#print axioms GraphPoset.g7_is_connected
