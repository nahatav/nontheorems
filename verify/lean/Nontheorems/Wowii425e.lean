/-!
# WOWII 425e is false: a 12-vertex counterexample, checked by the Lean kernel

Conjecture 425e (Graffiti.pc, *Written on the Wall II*): for every connected graph G on n > 3 vertices,
  i(G) ≤ 4·|T_min(G)| + |E(G[D])|,
where i is the independent domination number, T_min(G) the set of vertices lying in the fewest triangles, and D the set of
neighbour dominators (v such that N[u] ⊆ N[v] for some vertex u ≠ v).

The graph below (graph6 `K_??ww[XJNNd`) is connected, has |T_min| = 1 and D a single vertex, so the right side is 4,
but every independent dominating set has at least 5 vertices. Lean core only (no Mathlib); every fact is closed by `decide`.
Sets of vertices are bitmasks below 2^12.
-/
namespace Wowii425e

def n : Nat := 12
/-- adjacency bitmask of each vertex 0..11 -/
def adjList : List Nat := [2, 3585, 3584, 2496, 2496, 4032, 1080, 1080, 3640, 294, 2534, 1342]
def adj (v : Nat) : Nat := adjList.getD v 0
def verts : List Nat := List.range n
def mem (v S : Nat) : Bool := Nat.testBit S v
def edge (u v : Nat) : Bool := mem v (adj u)
def card (S : Nat) : Nat := verts.countP (fun v => mem v S)
def closedNbhd (v : Nat) : Nat := adj v ||| (1 <<< v)

/-- the adjacency is symmetric and loopless, so it is a simple graph -/
theorem simple : verts.all (fun u => !edge u u && verts.all (fun v => edge u v == edge v u)) = true := by decide +kernel

/-- connected: the vertices reachable from 0 within 12 steps are all 12 vertices -/
def grow : Nat → Nat → Nat
  | 0, S => S
  | k + 1, S => grow k (verts.foldl (fun T v => if mem v S then T ||| adj v else T) S)
theorem connected : grow n 1 = 2 ^ n - 1 := by decide +kernel

def independent (S : Nat) : Bool := verts.all (fun v => !mem v S || (adj v &&& S) == 0)
def dominating (S : Nat) : Bool := verts.all (fun v => mem v S || (adj v &&& S) != 0)

/-- number of triangles containing v -/
def tri (v : Nat) : Nat :=
  verts.foldl (fun acc a => verts.foldl (fun acc b =>
    if a < b && edge v a && edge v b && edge a b then acc + 1 else acc) acc) 0
def triMin : Nat := verts.foldl (fun m v => min m (tri v)) (tri 0)
def tminCount : Nat := verts.countP (fun v => tri v == triMin)

def neighbourDominator (v : Nat) : Bool :=
  verts.any (fun u => u != v && (closedNbhd u &&& closedNbhd v) == closedNbhd u)
def edgesInD : Nat :=
  verts.foldl (fun acc a => verts.foldl (fun acc b =>
    if a < b && neighbourDominator a && neighbourDominator b && edge a b then acc + 1 else acc) acc) 0

def rhs : Nat := 4 * tminCount + edgesInD

theorem tmin_card : tminCount = 1 := by decide +kernel
theorem d_edges : edgesInD = 0 := by decide +kernel
theorem rhs_eq : rhs = 4 := by decide +kernel

/-- every independent dominating set has more than `rhs` = 4 vertices -/
theorem every_ids_large :
    (List.range (2 ^ n)).all (fun S => !(independent S && dominating S) || decide (rhs < card S)) = true := by
  decide +kernel

/-- and one with exactly 5 exists, so i(G) = 5 -/
theorem i_eq_five : (List.range (2 ^ n)).any (fun S => independent S && dominating S && card S == 5) = true := by
  decide +kernel

/-- The conjecture, specialised to this graph, fails. -/
theorem not_425e : ¬ (∃ S, S < 2 ^ n ∧ independent S = true ∧ dominating S = true ∧ card S ≤ rhs) := by
  intro ⟨S, hS, hi, hd, hc⟩
  have h := every_ids_large
  rw [List.all_eq_true] at h
  have := h S (List.mem_range.mpr hS)
  simp [hi, hd] at this
  omega

end Wowii425e

#print axioms Wowii425e.not_425e
