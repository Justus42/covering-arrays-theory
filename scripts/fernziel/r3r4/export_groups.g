# R3R4-RECHNUNG A2: alle Gruppen der Ordnung <= 60 (SmallGroups) als Multiplikationstafel,
# dazu alle Untergruppen H mit Index in [6, 43] (alle Konjugierten je Klasse).
# Aufruf: gap -q export_groups.g > groups60.txt
ExportAll := function()
  local n, i, G, els, pos, cls, x, c, H;
  for n in [1..60] do
    for i in [1..NrSmallGroups(n)] do
      G := SmallGroup(n, i);
      els := Concatenation([One(G)], Filtered(AsSSortedList(G), y -> y <> One(G)));
      pos := y -> Position(els, y) - 1;
      cls := Filtered(ConjugacyClassesSubgroups(G), c -> Index(G, Representative(c)) >= 6 and Index(G, Representative(c)) <= 43);
      Print("G ", n, " ", i, " ", IsAbelian(G), " ", Length(cls), " ", StructureDescription(G), "\n");
      for x in els do
        Print(JoinStringsWithSeparator(List(els, y -> String(pos(x*y))), " "), "\n");
      od;
      for c in cls do
        Print("C ", Size(Representative(c)), " ", Size(c), "\n");
        for H in AsList(c) do
          Print(JoinStringsWithSeparator(List(AsList(H), y -> String(pos(y))), " "), "\n");
        od;
      od;
    od;
  od;
end;
SetPrintFormattingStatus("*stdout*", false);
ExportAll();
QUIT;
