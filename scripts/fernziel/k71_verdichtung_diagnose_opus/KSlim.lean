/-! Messung 2: schlanke Checker-Variante „ein Nat je Zustand“ (nur Kernelkosten; ohne Korrektheitsbeweis).

* Kandidat `i` belegt das 4-Bit-Feld `i`: Bit `4i` = verfügbar (A), Bit `4i+1` = gewählt (S).
  Ein Zustand ist **eine** Zahl `z` (statt des Paars `(S, A)` von `ecTo`).
* Spaltentabellen als 54 Scheiben: Scheibe `a = 9j+v` (Breite `W`) hat Bit `4i` gesetzt
  genau dann, wenn Ziffer `j` von Wort `i` gleich `v` ist. Zugriff als Funktion `col`: entweder `colShift` (Verschiebung in einer großen Zahl `BIG`) oder ein balancierter Entscheidungsbaum über die 54 Scheiben-Konstanten (`colT`, je Spezies erzeugt).
* Ein Record ist `(c, ds)`: Muster als Zahl `c = a₁ + 64 a₂ + 4096 a₃`, Kinder als Wortcodes
  `d = Σ_j (9j + w_j) · 64^j` (die 6 Ziffern des Kindworts). Das Vertexbit eines Kinds ist das UND seiner
  6 Scheiben; die Konfliktmaske sind 4-Bit-Zähler wie in `confP` (Feld = 8 − k + Übereinstimmungen).
* Zulässigkeit des Musters (3 verschiedene Spalten, von `X` nicht getroffen) als Bit `c` einer
  Tabelle `ADM` (statt `patOk`/`noHitM`). -/
namespace KZ

/-- Variante „Verschiebung“: Scheibe `a` aus einer großen Zahl (jede Abfrage kopiert den Rest von `BIG`). -/
def colShift (BIG W a : Nat) : Nat := (BIG >>> (W * a)) % 2 ^ W

variable (col : Nat → Nat)

def hit3 (c : Nat) : Nat := col (c % 64) &&& col (c / 64 % 64) &&& col (c / 4096)

/-- Vertexbit (Bit `4u`) des Worts mit Code `d` (UND der 6 Scheiben). -/
def vbit (d : Nat) : Nat :=
  col (d % 64) &&& col (d / 64 % 64) &&& col (d / 4096 % 64) &&&
    col (d / 262144 % 64) &&& col (d / 16777216 % 64) &&& col (d / 1073741824)

/-- Konfliktmaske (Bits `4i`): Zähler `OFF + Σ_j [Ziffer j gleich]` je Feld, Bit 3 gesetzt ab `8`. -/
def confZ (E8 OFF d : Nat) : Nat :=
  ((OFF + col (d % 64) + col (d / 64 % 64) + col (d / 4096 % 64) +
    col (d / 262144 % 64) + col (d / 16777216 % 64) + col (d / 1073741824)) &&& E8) >>> 3

def orv : List Nat → Nat
  | [] => 0
  | d :: ds => vbit col d ||| orv ds

def childZ (E8 OFF z d : Nat) : Nat :=
  (z ||| vbit col d <<< 1) ^^^ (z &&& confZ col E8 OFF d)

def nodeZ (ADM z h c : Nat) (ds : List Nat) : Bool :=
  (ADM >>> c) % 2 == 1 && z &&& h <<< 1 == 0 && z &&& h == orv col ds

def ecZ (E8 OFF ADM : Nat) (fin : List Nat) : List (Nat × List Nat) → List Nat → Bool
  | [], st => st == fin
  | _ :: _, [] => false
  | r :: cs, z :: st => nodeZ col ADM z (hit3 col r.1) r.1 r.2 &&
      ecZ E8 OFF ADM fin cs (r.2.map (childZ col E8 OFF z) ++ st)

end KZ
