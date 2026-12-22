/-! Core-only copies of the checker definitions of mds-q9 (MdsQ9/Chain/{Words,Color,Cover,Closed}.lean),
word for word, for kernel measurements without Mathlib. -/
notation "ℕ" => Nat
namespace M

def dgt9 (e j : Nat) : Nat := e / 9 ^ j % 9
def slotW (P B v : Nat) : Nat := (P >>> (B * v)) % 2 ^ B
def rbBits (rb : List Nat) : Nat := rb.foldr (fun r D => D ||| 2 ^ r) 0

abbrev ECRec := List (Nat × Nat) × List Nat

def ecChild (conf : Nat → Nat) (S A u : Nat) : Nat × Nat := (S ||| 2 ^ u, A ^^^ (A &&& conf u))

def ecNode (H : List (Nat × Nat) → Nat) (okP : List (Nat × Nat) → Bool) (S A : Nat) (r : ECRec) : Bool :=
  okP r.1 && S &&& H r.1 == 0 && A &&& H r.1 == rbBits r.2

def ecTo (H : List (Nat × Nat) → Nat) (conf : Nat → Nat) (okP : List (Nat × Nat) → Bool)
    (fin : List (Nat × Nat)) : List ECRec → List (Nat × Nat) → Bool
  | [], st => st == fin
  | _ :: _, [] => false
  | r :: cs, (S, A) :: st => ecNode H okP S A r && ecTo H conf okP fin cs (r.2.map (ecChild conf S A) ++ st)

def colMask (M : List (List Nat)) (j v : Nat) : Nat := (M.getD j []).getD v 0

def patMask (M : List (List Nat)) (full : Nat) : List (Nat × Nat) → Nat
  | [] => full
  | p :: P => colMask M p.1 p.2 &&& patMask M full P

def patOf (w : Nat) (T : List Nat) : List (Nat × Nat) := T.map fun j => (j, dgt9 w j)

def confMask (M : List (List Nat)) (full : Nat) (w : Nat) : List (List Nat) → Nat
  | [] => 0
  | T :: Ts => patMask M full (patOf w T) ||| confMask M full w Ts

def patOk (n k : Nat) (P : List (Nat × Nat)) : Bool :=
  P.length == k && decide (P.map Prod.fst).Nodup && P.all fun p => decide (p.1 < n) && decide (p.2 < 9)

def noHitM (MR : List (List Nat)) (fullR : Nat) (P : List (Nat × Nat)) : Bool :=
  patMask MR fullR P == 0

end M

namespace M
def dfsS (TOP : ℕ) : List (List ℕ) → ℕ → ℕ → ℕ → List ℕ → Option (List ℕ)
  | [], _, e, _, r => match r with
    | a :: r' => bif Nat.beq a e then some r' else none
    | [] => none
  | row :: rows, p, e, S, r => (List.range 9).foldl (fun acc v => acc.bind fun r =>
      bif (S + row.getD v 0) &&& TOP != 0 then some r
      else dfsS TOP rows (9 * p) (e + p * v) (S + row.getD v 0) r) (some r)

def doneS : Option (List ℕ) → Bool
  | some [] => true
  | _ => false

def branch3 (TOP : ℕ) (rows : List (List ℕ)) (S0 v w x : ℕ) (r : List ℕ) : Bool :=
  (S0 + (rows.headD []).getD v 0 + (rows.tail.headD []).getD w 0 +
      (rows.tail.tail.headD []).getD x 0) &&& TOP != 0 ||
    doneS (dfsS TOP rows.tail.tail.tail 729 (v + 9 * w + 81 * x)
      (S0 + (rows.headD []).getD v 0 + (rows.tail.headD []).getD w 0 +
        (rows.tail.tail.headD []).getD x 0) r)
end M
