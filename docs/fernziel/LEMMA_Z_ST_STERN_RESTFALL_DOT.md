# Lemma Z: Schwache Form im Raummodell — Restfall

27.12.2026 · OpenAI ChatGPT (Dot) · außerhalb der Stufen, ungeprüft, kein Status.

## 0. Ergebnis zuerst

Schreibe \(Z=Z(K)\) für die Projektivpunkte auf **keiner** Sekante von \(K\), \(S=\operatorname{Sec}(K)\) und \(B_d=\binom{d+1}{2}\). Die asymptotischen Aussagen gelten für festes \(d\) (gleichmäßig für \(1\le d\le D\)) und hinreichend große Primzahlen \(p\).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Allgemeines Konfliktbudget: höchstens \(6B_d p^{3/2}\) Konfliktpaare | hergeleitet | alle \(K,W\), sogar über Primzahlpotenzen |
| Ohne sicheren Punkt \(Z=\varnothing\) existiert für großes \(p\) keine W-Schicht | hergeleitet | alle \(K\), jedes feste \(d\) |
| \(p-1\) kollineare Spalten plus eine: \(\tau_W=d+h\), \(0\le h\le d\); Maximum \(2d\) erreichbar | hergeleitet, nachgerechnet | \(p>2d+1\), beliebiges festes \(d\) |
| Bei höchstens einer reichen Spalte, außerhalb dieses fast kollinearen Falles: \(n(\lfloor p^{0.51}\rfloor)>\lfloor p^{0.51}\rfloor\) | hergeleitet mit Stevens–de Zeeuw | alle ausreichend großen Primzahlen |
| **Ebenenabschälung:** Liegen alle bis auf \(r=O_d(\sqrt p)\) W-Punkte in einer affinen Ebene, dann \(\tau_W=d\) | hergeleitet, Nr. 419 übernommen, nachgerechnet | unter der vorigen Momentenvoraussetzung; jedes feste \(d\), kein Ausschluss hochgradiger Faktoren nötig |
| Genau eine reiche Spalte, nicht \(p-1\) kollinear plus eine: \(\tau_W=d\) | hergeleitet mit Nr. 418/419 | ganzer Ein-Reich-Zweig des Auftrags, jedes feste \(d\) |
| **Fast kollineare sichere Richtungen:** Existiert eine Projektivgerade \(\ell\) mit \(\lvert Z\setminus\ell\rvert+1\le\sqrt p/(64B_d)\), dann \(\tau_W=d\) | hergeleitet | gleichfalls jedes feste \(d\), außer dem separat behandelten \(p-1\)-Fall |
| Insbesondere genügen \(0<\lvert Z\rvert=o(\sqrt p)\) oder kollineares \(Z\) beliebiger Größe | hergeleitet | wie zuvor |
| Eine echte, nicht fast kollineare Restfamilie: kubische Untergruppe auf den drei Dreiecksseiten plus eine Ecke; keine W-Schicht für große \(p\equiv1\bmod3\) | hergeleitet, nachgerechnet | jedes feste \(d\) |
| Nukleuskriterium über Graphpolynome: Grad \(e\) mit \(e(e-1)<p-1\) impliziert kollineares \(Z\) | hergeleitet, nachgerechnet | Primkörper, Graphdarstellung aus einem sicheren Punkt |
| Allgemeiner verbleibender Fall | offen | keine reiche Spalte, zahlreiche nicht auf einer Geraden konzentrierte sichere Richtungen, keine fast vollständige Ebene von \(W\) |

**Der allgemeine Auftrag ist noch nicht ganz erledigt.** Die schwache Form folgt für die gesamte Ein-Reich-Linie mit \(f(d)=2d\), einschließlich des ausdrücklich gewünschten \(p-1\)-Falles. Für keine reiche Spalte fällt ein beträchtlicher weiterer Teil weg: kleine Kernzahl, kollineare und fast kollineare Kerne, sämtliche kernlosen Mengen. Die neue Ebenenabschälung ist unabhängig vom Grad des Überschusspolynoms. Sie läuft daher gleichermaßen für \(d=2,3\) und festes höheres \(d\).

Der verbleibende Rest ist jetzt ein geometrisches Konzentrationsproblem über **sichere Richtungen**, nicht mehr primär die hochgradige Annullatorfrage aus Nr. 422. Eine vollständige Klassifikation der noch stark verteilten sicheren Richtungen ist mir nicht gelungen; die notwendigen Bedingungen dafür stehen präzise in §8.

### Quellenstand

Nur gelesen, nichts im Repo geändert. Haupttext [LEMMA_Z_ST_STERN_RAUM_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/12cd5a4bf915677b09a03e57ab0bc78444d1d38a/docs/fernziel/LEMMA_Z_ST_STERN_RAUM_OPUS.md), auf dem abgeglichenen main-Stand 12cd5a4bf915677b09a03e57ab0bc78444d1d38a (Datei SHA256 11f38784d0d242cd0e349d29e4ffbd055781e7c1404b8435bab09afd391ff601). Gelesen: Nr. 418, 419, 422 in THEOREMS; Opus §§1–3; Astras LEMMA_Z_ST_STERN_KORANG_ASTRA; LEMMA_Z_GROSS_PHANTOME §6; eigene Gegenlese als Kontext. Nr. 419 (ebener Satz, alle festen d für großes p) wird **übernommen**, nicht erneut hergeleitet. Nr. 422 Lemma 4 wird unten kurz unabhängig kontrolliert.

Neue Literaturgrundlage: Stevens–de Zeeuw, *An improved point-line incidence bound over arbitrary fields* (2017), [arXiv 1609.06284, Theorem 3](https://arxiv.org/pdf/1609.06284), im Volltext gelesen; benutzt nur der Spezialfall \(m=n=p\). Die frühere Schranke von Jones, [arXiv 1206.4517, Theorem 1](https://arxiv.org/pdf/1206.4517), ebenfalls im Volltext gelesen, würde mit einem etwas anderen Exponenten genügen. Blokhuis aus Nr. 418 wird übernommen. Keine neue Lean-Formalisierung.

## 1. Spaltenstruktur: Was heißt hier „Restfall“?

Notation wie Nr. 422: \(K\subset PG(2,p)\), \(|K|=p\), spannend; \(m_k\) Anzahl der Sekanten durch \(k\), reich falls \(2m_k\ge p+2d\), \(n(t)=|\{k:m_k>t\}|\). \(W\subset\mathbf F_p^3\) hat Größe \(p+d\). (B) trifft jede Nebenklasse der zur Sekante gehörenden linearen Ebene, (G) verbietet jede Differenz in einer Spaltenrichtung. Konflikt ist eine Differenz in irgendeiner Sekantenebene.

**Herleitung.** Sei \(d\le2\) und \(p\) groß, so dass \(t_0=\lceil(p+4)/3\rceil\le p-2\). Weil \(n(t)\) fällt, ist das Versagen der Satz-5-Voraussetzung exakt äquivalent zu \(n(t_0)\le t_0\). Sei \(M_0=\max_A|K\cap A|\). Ist \(M_0>t_0\), dann sieht jeder Außenpunkt einer maximalen Geraden mindestens \(M_0\) verschiedene Sekanten. Also hat diese Gerade höchstens \(t_0\) Außenpunkte. Nun ist \(M_0\ge p-t_0\), und daher sind alle Außenpunkte reich. Nach der Restfall-Voraussetzung gibt es nur einen. Andererseits gilt bei \(M_0\le3\) für jede Spalte \(m_k\ge(p-1)/2>t_0\), also kein Restfall.

Es bleibt exakt die folgende **notwendige Zweiteilung**:
* \(M_0=p-1\), genau eine reiche Spalte (vollständig behandelt in §3);
* \(4\le M_0\le t_0\) und mindestens \(p-t_0\) Spalten mit \(m_k\le t_0\) (nicht automatisch fast kollinear).

Bei jeder kleinen Spalte gilt \(\sum_{L\ni k}(|K\cap L|-1)=p-1\), wobei über Sekanten summiert wird. Insbesondere bei \(M_0=4\):
\[
 \sum_{L\ni k}(4-|K\cap L|)=3m_k-(p-1)\le 6
\]
für \(p>3\) und \(t_0=\lceil(p+4)/3\rceil\). Fast alle Sekanten durch jede dieser mindestens \(p-t_0\) Spalten sind dann Vierersekanten. Das ist eine zusätzliche genaue lokale Restriktion, keine Klassifikation.

**Nichtkollinearität allein reicht nicht**, um den Restfall auszuschließen. §6 liefert eine unendliche Familie mit maximaler Geradenbesetzung nur \((p+2)/3\) und \(n(t_0)=0\), obwohl die schwache Form dort gilt. Der Grund ist Kernlosigkeit, nicht Reichtum.

## 2. Zwei neue Eingänge

### 2.1 Satz P: globales Paarbudget mit Inzidenzvarianz

**Hergeleitet.** Für eine Sekante \(L\) seien \(a_{L,c}\ge1\) die W-Belegungszahlen ihrer \(p\) Klassen. Wegen \(\sum_c(a_{L,c}-1)=d\) gilt \(\sum_c\binom{a_{L,c}}2\le B_d\), etwa durch Zusammenlegen der Überschüsse in eine Klasse.

Schreibe \(s(P)=|\{L\in S:P\in L\}|\), \(e(P)=\#\{\{w,w'\}\subset W:[w-w']=P\}\), \(L_0=|S|\) und \(E=\sum_{s(P)>0}e(P)\), die Zahl der Konfliktkanten. Für jede Konfliktrichtung einzeln ist \(e(P)\le B_d\), da sie auf mindestens einer Sekante liegt. Außerdem
\[
 \sum_P s(P)e(P)\le B_d L_0,\qquad E\le B_d L_0. \tag{P1}
\]
Das ist das bekannte Paarbudget in einer Form, die keine Informationen über einzelne W-Faktoren benötigt.

Der neue Schritt ist die **Varianz der Sekanteninzidenz**. Setze \(N=p^2+p+1\), \(\mu=(p+1)L_0/N\). Die projektiven Zählidentitäten geben
\[
 \sum_P s(P)=(p+1)L_0,\quad
 \sum_P s(P)^2=pL_0+L_0^2,\quad
 \sum_P(s(P)-\mu)^2=pL_0(1-L_0/N).
\]
In der zweiten Gleichung zählt jedes Paar verschiedener Sekanten genau einen Schnittpunkt. Daher gibt es höchstens \(4pL_0/\mu^2\) Punkte mit \(s(P)<\mu/2\). Für die Konfliktpaare in diesen Richtungen benutze \(e(P)\le B_d\); für alle übrigen benutze (P1). Das ergibt
\[
 E\le B_d\min\left\{L_0,\,
 \frac{4pN^2}{(p+1)^2L_0}+\frac{2N}{p+1}\right\}. \tag{P2}
\]
Hier wurde kein Primkörperresultat benutzt. Durch Fallunterscheidung bei \(L_0=2\sqrt p(p+1)\), und \(N/(p+1)\le p+1\), folgt für \(p\ge3\):
\[
 \boxed{E\le 6 B_d p^{3/2}.} \tag{P3}
\]
Der Gewinn gegenüber einer bloßen \(O(p^2)\)-Paarzählung: die Zahl der Konflikte ist stets subquadratisch bei festem d, ohne jede Voraussetzung an \(m_k\) oder an den Rang der Momentenfaktoren.

**Korollar Z0.** Ist \(Z=\varnothing\), so sind alle \(\binom{p+d}2\) Paare Konflikte. Das widerspricht (P3) für großes \(p\) (beispielsweise \(p\ge(48B_d)^2\)). Keine W-Schicht. Das löst alle kernlosen Spaltenkonfigurationen gleichzeitig, ohne Sekantendichte-Annahme, Klassifikation oder Primkörperhypothese.

Die schärfere endliche Version ist (P2). In den Programmen wird zusätzlich das tatsächlich mögliche Richtungsbudget ganzzahlig nachgerechnet: sortiere die \(s(P)>0\) und verteile maximal \(B_d\) Paare pro Richtung, bis der gesamte Inzidenzpreis \(B_d L_0\) verbraucht ist. Dies ist eine exakte obere Schranke für \(E\), **nicht** ein Existenztest einer W-Schicht.

### 2.2 Satz I: ein Momentenfenster knapp über √p ohne reiche Spalten

**Hergeleitet mit Literaturinput.** Für festes \(d\), \(p\) prim, höchstens eine reiche Spalte, \(K\) nicht vom Typ \(p-1\) kollinear plus eine, setze
\[
 t=\lfloor p^{51/100}\rfloor.
\]
Für alle hinreichend großen \(p\) gilt \(n(t)>t\).

Beweis: Angenommen \(n(t)\le t\). Dann sind mindestens \(p-t\) Spalten klein mit \(m_k\le t\). Ist \(M_0>t\), folgen wie in §1 höchstens \(t\) Außenpunkte, also \(M_0\ge p-t\); für großes \(p\) ist jeder Außenpunkt reich, folglich genau ein Außenpunkt. Das ist der ausgeschlossene Typ.

Also \(M_0\le t\). Durch jede kleine Spalte gibt es höchstens \(t\) Sekanten. Die kurzen, die weniger als \((p-1)/(2t)\) **weitere** K-Punkte enthalten, decken weniger als die Hälfte der \(p-1\) weiteren K-Punkte. Nenne die anderen Sekanten groß; sie enthalten wenigstens \((p-1)/(2t)+1\) K-Punkte. Da keine mehr als \(t\) Punkte enthält, hat jede kleine Spalte mindestens \((p-1)/(2t)\) große Sekanten. Für die Menge \(\mathcal L\) aller großen Sekanten erhalten wir
\[
 I(K,\mathcal L)\gg p^2/t,\qquad |\mathcal L|\ll t^2.
\]
Die zweite Schranke zählt K-Paare auf großen Sekanten; kein Paar liegt auf zweien.

Verwende einen affinen Chart mit Ferngerade disjunkt K (es gibt eine, denn die \(p\) K-Punkte sind zusammen auf höchstens \(p(p+1)<N\) Geraden inzident). In diesem Chart wenden wir Theorem 3 von Stevens–de Zeeuw auf \(m=n=p\) an: \(p^{7/8}<p<p^{8/7}\) und \(p^{-2}p^{13}=p^{11}\ll p^{15}\). Je Block von höchstens \(p\) Geraden (notfalls mit anderen Geraden aufgefüllt) ist also \(I\ll p^{22/15}\). Folglich
\[
 I(K,\mathcal L)\ll (1+t^2/p)p^{22/15}\ll t^2p^{7/15}.
\]
Untere Potenz: \(p^{1.49}\). Obere Potenz: \(p^{1.02+7/15}=p^{1.48666\ldots}\). Widerspruch bei großem p. ∎

Damit stehen **mehr als \(t\)** Büschel mit jeweils **mehr als \(t\)** Sekanten zur Verfügung. \(t/\sqrt p\to\infty\), wenn auch langsam. Insbesondere genügt jedes feste, von d abhängige Vielfache von \(\sqrt p\). Der Satz behauptet bewusst nicht \(t\ge p/3\), und ersetzt daher nicht Nr. 422 Satz 5 direkt.

**Herleitung des Momenteneingangs.** Definiere \(G(T,u)\) als monisches Grad-d-Polynom aus den obersten \(d+1\) Koeffizienten von \(R(T,u)=\prod_{w\in W}(T-u(w))\). An jeder Sekantennormalen ist
\[
 R(T,u)=(T^p-T)G(T,u)
\]
wegen (B) (für jede nichtnull \(u\) mit Kern einer Sekante). Für festes \(d<p-1\) sind die Koeffizienten korrekt identifiziert. Für \(d<j\le t\le p-2\) verschwinden deshalb die j-ten elementarsymmetrischen Koeffizienten an allen Sekantennormalen. Sie sind auf jeder der \(>t\) dualen Geraden guter Büschel identisch null (homogene binäre Form vom Grad j mit \(>j\) Nullstellen). Somit sind sie ternär identisch null. Newton liefert im ganzen Formenraum, auch über dem algebraischen Abschluss:
\[
 \sum_{w\in W}u(w)^n=\sum_{\alpha:\,G(\alpha,u)=0}\alpha^n
 \quad(0\le n\le t). \tag{M}
\]
Bei \(n=0\) stimmen die Werte modulo p überein. Das ist Nr. 422 Lemma 4, nun mit Satz I als Eingang; frei von Zerfallsannahmen an \(G\). Translation und affine Koordinatenwechsel sind erlaubt, weil (B)/(G) invariant bleiben.

## 3. Der Fall p−1 kollinear plus eine vollständig

**Hergeleitet.** Sei \(A\) die Gerade mit \(p-1\) Spalten und \(x\) die einzige Außenspalte. Normalisiere
\[
 A=(z=0),\quad K\cap A=\{(1,t,0):0\le t\le p-2\},\quad x=(0,0,1).
\]
Die zwei fehlenden Punkte sind \(n_1=(1,-1,0),\,n_2=(0,1,0)\). Die Sekanten sind \(A\) und die \(p-1\) Geraden durch \(x\) zu K auf A. Daher ist x reich für \(p>2d+1\). (B)/(G) im Quotienten nach \(\langle x\rangle\) liefern die in Nr. 418 benutzte blockierende Menge; sie hat \(p+d+2<3(p+1)/2\) Punkte. Blokhuis liefert eine volle affine Gerade mit Richtung einer der zwei fehlenden Richtungen \(n_1,n_2\). Ihre Rückhebung ist eine affine Ebene \(\Pi\), deren Fernlinie \(xn_i\) ist. Genau p Punkte \(W_0=W\cap\Pi\), denn (G) erzwingt Injektivität längs x, und \(d\) Punkte \(R=W\setminus\Pi\) bleiben außen.

Unter \(W_0\) sind Konflikte nur zur Sekante A möglich: jede Sekante durch x schneidet \(\Pi\) in Richtung x, also nach (G) ohne Konflikte. Setze \(h=p-|z(W_0)|\). Wegen (B) für A müssen die d Außenpunkte alle fehlenden h Werte abdecken, also \(0\le h\le d\). Die größte konfliktfreie Teilmenge von \(W_0\) hat genau \(p-h\) Punkte.

Jeder Außenpunkt \(w\in R\) ist mit mindestens \(p-1\) **verschiedenen** Punkten von \(W_0\) in Konflikt: in der Projektion längs x steht der projizierte Außenpunkt außerhalb der vollen affinen Geraden, und die \(p-1\) Sekantenrichtungen liefern \(p-1\) verschiedene Schnittpunkte mit ihr. Damit enthält jede unabhängige Menge mit einem Außenpunkt höchstens \(d+1\) Punkte. Weil \(p-h\ge p-d>d+1\) für \(p>2d+1\), ist \(\alpha=p-h\). Also
\[
 \boxed{\tau_W=p+d-(p-h)=d+h\le2d.}
\]

**Scharfe Konstruktion.** Wähle \(n_2\), \(\Pi=(x_1=0)\) und \(W_0=\{(0,t,f(t)):t\in\mathbf F_p\}\). Für \(1\le h\le d\) sei \(f(t)=t+h\) für \(0\le t<h\) und \(f(t)=t\) sonst. Es fehlen h Werte \(0,\ldots,h-1\), die \(h\) Werte \(h,\ldots,2h-1\) sind doppelt. Setze
\[
 R=\{(1,t,t\bmod h):0\le t<d\}.
\]
(B) zu x-Sekanten folgt schon aus \(W_0\); die fehlenden A-Werte werden von R abgedeckt. Bei gleichen z-Werten kommen Differenzen innerhalb jeder Familie nur in Richtung \(n_2\) vor, zwischen Familien keine (disjunkte z-Werte). Alle xy-Projektionen sind verschieden, also (G). Bei \(h=0\) setze f(t)=t und R={(1,t−1,t):0≤t<d}; zwischen gleicher z-Klasse ist die Differenz \(n_1\), zulässig. So werden alle h erreicht. In diesen Beispielen gilt für \(p\ge3d+1\) auch \(M_W=\tau_W=d+h\): wähle die h disjunkten A-Doppelpaare und matche danach jeden Außenpunkt mit einem der übrig gebliebenen W₀-Punkte. Jeder hat mindestens \(p-1-2h\ge d\) Nachbarn. Hall genügt. Kein Anspruch auf M=τ für jede beliebige W-Schicht dieses Typs.

Damit ist der schwache Satz in diesem wichtigsten Teilfall scharf, ohne eine Obergrenze für d außer den genannten p-Bedingungen. Der Lift aus Nr. 418 gibt \(M(T)/c_T\le2\); in den Zeugen mit h=d Gleichheit.

## 4. Das neue Werkzeug: Abschälen einer fast vollständigen Ebene

Dies ist der für höhere feste Grade wichtigste Teil: Es ist **nicht** nötig, global alle irreduziblen Faktoren von G zu behandeln.

**Satz E (hergeleitet).** Eine W-Schicht erfülle (M) bis \(t<p-1\). Sei \(\Pi\) eine affine Ebene, \(r=|W\setminus\Pi|<p\), mit \(r+d\le t\). Dann ist \(r\le d\), und \(W_0=W\cap\Pi\) ist selbst eine W-Schicht bezüglich *aller* Sekanten von K, mit Überschuss \(d-r\). Für festes d und großes p folgt \(\tau_W=d\) anhand des ebenen Satzes Nr. 419.

**E1: Die tatsächlichen Außenpunkte sind in G sichtbar.** Wähle affine Punktkoordinaten, in denen \(\Pi\) die dritte Punktkoordinate null hat. An der Normalen \(u=(0,0,1)\) tragen die r Außenpunkte nichtnull Werte bei. Vergleiche diese Multimenge mit den nichtnull Wurzeln von \(G(T,u)\) über dem Abschluss. Höchstens \(r+d\) verschiedene nichtnull Werte \(\lambda_i\). Die ersten \(r+d\) Momente stimmen nach (M). Schon die Matrix \((\lambda_i^n)_{1\le n\le k,1\le i\le k}\) bei k verschiedenen Werten ist eine invertierbare Vandermonde-Matrix (jede \(\lambda_i\ne0\)). Die Vielfachheiten stimmen modulo p, wegen r,d<p auch ganzzahlig. Also \(r\le d\).

Sogar die schärfere Voraussetzung genügt, dass die Zahl verschiedener nichtnull Außenwerte plus d höchstens t ist, solange \(r<p\).

**E2: Die Außenfaktoren lassen sich global abziehen.** Schreibe \(u=(v,z)\) für die ersten zwei und die dritte Formkoordinate, \(R=W\setminus\Pi\). Setze
\[
 F(X,v,z)=X^d G(X^{-1},u),\qquad
 Q(X,v,z)=\prod_{w\in R}(1-Xu(w)).
\]
Beide Polynome haben konstanten Koeffizienten 1. Aus (M) folgt, dass die Differenz der Potenzsummen der G-Wurzeln und der r Außenwerte in Grad \(1,\ldots,t\) nur von v abhängt: sie ist die Potenzsumme auf \(W_0\). Vergleiche zwei unabhängige dritte Koordinaten z,z′ im Funktionenkörper. Die rationalen Funktionen F/Q zu z und z′ haben daher ihre logarithmischen Ableitungen bis Grad t−1 gleich; da t<p und konstantes Glied beider Quotienten 1 ist, sind ihre Reihenkoeffizienten bis einschließlich t gleich. Explizit erhält man einen Koeffizienten in Ordnung n aus der logarithmischen Ableitung durch Rekursion mit Divisor n, der invertierbar ist. Kein Logarithmus außerhalb des formalen Gradfensters wird benötigt.

Die Kreuzdifferenz
\[
 F(X,v,z)Q(X,v,z')-F(X,v,z')Q(X,v,z)
\]
hat Grad höchstens \(d+r\le t\) in X und verschwindet bis Grad t, also identisch. Wegen der nichtnull dritten Punktkoordinate jedes Außenpunkts sind die beiden Q zu unabhängigen z,z′ im Funktionenkörper teilerfremd. Jeder ihrer linearen Faktoren hat eine wirklich von der jeweiligen Variablen abhängige Wurzel. Also \(Q(X,v,z)\mid F(X,v,z)\). Äquivalent in T teilt \(\prod_{w\in R}(T-u(w))\) das Polynom G. Monische Division zeigt, dass der Quotient im Polynomring liegt (keine Nenner in v,z); die Kreuzidentität zeigt, dass er **unabhängig von z** ist. Nenne ihn \(G_0(T,v)\), monisch vom Grad \(d-r\).

Dieser Schluss ist eine reine rationale Identität, er benutzt weder die binäre noch die ternäre Annullatorform von Quadriken. Auch irreduzible Faktoren vom Grad 3 oder höher im ebenen Rest verursachen hier kein Problem.

**E3: Die Deckung gehört der Ebene selbst.** Evaluieren an einer Sekantennormalen u liefert über dem Grundkörper aus (B):
\[
 \prod_{w\in W_0}(T-u(w))\prod_{w\in R}(T-u(w))
 =(T^p-T)\prod_{w\in R}(T-u(w))G_0(T,v).
\]
Die Faktoren sind monisch und nie null als Polynome. Kürzen ergibt die Teilbarkeit des W₀-Produkts durch \(T^p-T\). Damit trifft W₀ jede Klasse *jeder* Sekante, nicht lediglich die Klassen einer ausgewählten Richtung. (G) erbt es.

Ist die Ferngerade von \(\Pi\) selbst Sekante, wäre diese Teilbarkeit wegen konstanter u-Werte auf W₀ unmöglich. Enthält sie genau eine K-Spalte, erzwingt (G) \(|W_0|\le p\); also \(|W_0|=p\), konfliktfrei. Andernfalls liegt K vollständig affin relativ zu der Ferngeraden. Die Sekanten schneiden diese in genau den von K bestimmten Richtungen. Der Schnitt ihrer Nebenklassen mit \(\Pi\) sind jeweils die affinen Geraden dieser Richtung. Das ist genau der günstige Eingang zu Nr. 419 (K affiner p-Punkte-Satz, nicht kollinear, Überschuss \(d-r\)). Bei Überschuss 0 folgt Konfliktfreiheit direkt; sonst liefert Nr. 419 die Löschung von \(d-r\) Punkten. Zusammen mit den r Außenpunkten genügen d Löschungen. Weil \(\tau_W\ge d\), ist die Gleichheit erreicht. ∎

**Zusatz zur Struktur (übernommene Richtungsgrenze).** Für K≠\(p-1\) kollinear plus eine ergibt sich sogar, dass W dann eine ganze sichere affine Gerade enthält und insgesamt planar ist. Die konfliktfreie p-Menge in \(\Pi\) muss eine Gerade sein: wenn K relativ zur Ferngeraden affin ist, hätten sonst beide p-Punkt-Mengen nach Rédei–Megyesi mindestens \((p+3)/2\) bestimmte Richtungen, die nach Konfliktfreiheit disjunkt sein müssten. Bei genau einer K-Spalte auf der Ferngeraden verwende für die verbleibenden p−1 affinen, nichtkollinearen K-Punkte die Szőnyi-Schranke \((p+2)/2\) (auf ganze Zahlen aufrunden). Dieselbe Disjunktheit ist unmöglich. Dies ist der klassische Satz, zitiert etwa in Somlai, [A new proof of Rédei's theorem on the number of directions](https://doi.org/10.1007/s00013-024-01979-x), Einleitung; Originalarbeit Szőnyi 1996, [DOI](https://doi.org/10.1006/jcta.1996.0042), Originalbeweis hier nicht erneut geprüft. Bei einer vollen sicheren Geraden g kann jeder weitere W-Punkt nur in der Ebene liegen, deren Ferngerade die **einzige** K-freie Projektivgerade durch die Richtung von g ist: jede andere der p+1 Geraden durch diese Richtung enthält eine K-Spalte, die als Differenzrichtung mit einem Punkt von g auftreten würde. Dieses Zusatzargument ist für die Schranke τ=d nicht nötig.

## 5. Anwendung: ganze Ein-Reich-Linie und Z nahe einer Geraden

### 5.1 Genau eine reiche Spalte (hergeleitet)

Ist K fast kollinear wie in §3, gilt τ≤2d scharf. Sonst liefert Satz I ein Momentenfenster bis \(t=\lfloor p^{0.51}\rfloor\). Eine reiche Spalte genügt, um genau wie im ersten Teil von Nr. 418 Satz 6 eine Ebene \(\Pi\) mit p W-Punkten zu erhalten: in ihrem Quotienten ist die blockierende Menge von Größe \(2p+1+d-m_k<3(p+1)/2\), die volle Gerade nach Blokhuis liegt nicht im Unendlichen, und der Lift ist eine affine Ebene. (G) macht die Projektion injektiv. Also \(r=d\le t-d\). Satz E liefert τ=d.

Dies behandelt gerade die Lücke „eine reiche Spalte, mehrere sichere Punkte auf der Tangente“ aus LEMMA_Z_GROSS_PHANTOME §6. Kein Abzählen einzelner Tangentialrichtungen, keine zweite reiche Spalte. Die Aussage gilt für alle festen d.

### 5.2 Satz ZL (hergeleitet): wenige sichere Richtungen außerhalb EINER Projektivgeraden

Sei K nicht der Typ aus §3, höchstens eine reiche Spalte. Existiere \(\ell\subset PG(2,p)\) mit
\[
 b=|Z\setminus\ell|,\qquad b+1\le \frac{\sqrt p}{64 B_d}. \tag{ZL}
\]
Für festes d und großes primales p gilt \(\tau_W=d\).

**Geometrischer Schritt.** Sei \(n=p+d\) und E wie in (P3). Wähle \(w\in W\) mit Konfliktgrad höchstens \(2E/n\le12B_d\sqrt p\le p/4\) für hinreichend großes p. Fast alle W-Punkte liegen dann in der Vereinigung der affinen Ebene \(A=w+\widetilde\ell\) und der b Geraden \(g_i=w+\langle z_i\rangle\) für die sicheren Richtungen \(z_i\in Z\setminus\ell\). Einschließlich w sind es mindestens \(3p/4\) Punkte. Eine dieser \(b+1\) Komponenten C enthält
\[
 m=|W\cap C|\ge \frac{3p}{4(b+1)}.
\]

Für jeden Punkt außerhalb C gibt es **höchstens \(b+1\) konfliktfreie Partner in C**:
* Ist C die Ebene, so sind die in \(\ell\) liegenden Richtungen unmöglich; jede der b außerplanaren sicheren Richtungen gibt höchstens einen Schnittpunkt.
* Ist C eine der außerplanaren Geraden, so gibt die affine Ebene der \(\ell\)-Richtungen durch den Außenpunkt höchstens einen Schnittpunkt, jede außerplanare Richtung ebenfalls höchstens einen (bei paralleler Gerade keinen). 
Damit, für \(r=n-m\),
\[
 E\ge r(m-b-1).
\]
Unter (ZL) ist \((b+1)^2\le 3p/8\), also \(m-b-1\ge 3p/(8(b+1))\). (P3) liefert zunächst
\[
 r\le 16B_d(b+1)\sqrt p\le p/4.
\]
Somit ist \(m\ge3p/4\), \(m-b-1\ge p/2\), und erneut dieselbe Ungleichung:
\[
 r\le 12 B_d\sqrt p.
\]
Falls C eine Gerade ist, lege eine beliebige Ebene durch sie; die Anzahl der dort fehlenden Punkte kann nur kleiner werden.

Nun liefert Satz I das Momentenfenster \(t=p^{0.51}+O(1)\). Für festes d gilt schließlich \(t\ge12B_d\sqrt p+d\), also greift Satz E. ∎

Die Konstanten 64 und 12 sind grobe, handliche Sicherheitswerte; kein praktischer kleiner p-Bereich wird daraus beansprucht. Die eigentliche skalierende Aussage ist eine Toleranz von \(c_d\sqrt p\) sicheren Richtungen außerhalb einer Geraden und ein \(O_d(\sqrt p)\)-Ebenenverlust.

**Folgerungen:**
* Kollineares Z beliebiger Kardinalität ist erledigt. Auch \(|Z|=O(\sqrt p)\) mit kleiner Konstante bzw. \(|Z|=o(\sqrt p)\).
* In Verbindung mit Satz P fällt für hinreichend großes p insbesondere jeder Fall \(|Z|=O_d(1)\), einschließlich \(|Z|=0\); letzterer hat überhaupt keine W-Schicht.
* Die Methode gibt im gesamten Bereich τ≤2d und außerhalb des scharfen §3 sogar τ=d. Der Lift liefert daher \(M(T)/c_T\le2\) (bzw. ≤1) gemäß Nr. 418 Satz A.

## 6. Eine wirklich nicht fast kollineare Restfamilie

**Hergeleitet.** Für \(p\equiv1\bmod3\), \(a=(p-1)/3\), nehme die kubische Untergruppe \(H=(\mathbf F_p^*)^3\), \(|H|=a\). Die Spalten sind
\[
 \{(1,h,0):h\in H\}\ \cup\
 \{(0,1,k):k\in H\}\ \cup\
 \{(-l,0,1):l\in H\}\ \cup\{(1,0,0)\}.
\]
Je ein Punkt der ersten beiden Seiten verbindet sich mit genau einem der dritten Seite (Determinante \(1-hkl=0\)). Die Sekanten sind die drei Seiten, \(a^2\) verschiedene Dreiergeraden und \(a\) Verbindungen der zusätzlichen Ecke mit der zweiten Seite. Spalten auf der ersten und dritten Seite haben \(m=a+1\); die zweite Seite und die Ecke \(m=a+2\). Maximalbesetzung \(M_0=a+1\) für \(a\ge3\). Für große p ist niemand reich, und mit \(t_0=\lceil(p+4)/3\rceil=a+2\) gilt \(n(t_0)=0\). Also ein echter asymptotischer Restfall, nicht nur ein p unterhalb der Satz-5-Schwelle.

**Kernlosigkeit:** Jeder Punkt auf den drei Seiten liegt auf einer Sekante. Für \(P=(x,y,z)\) mit xyz≠0 ist die Zahl der Dreiergeraden durch P wenigstens die Anzahl \(h,k\in H\) mit
\[
 h x-y+z/k=0.
\]
Äquivalent \(X+Y=1\) mit \(X\in(x/y)H,Y\in(z/y)H\). Über \(\mathbf F_p\) ist die zugehörige projektive Fermat-Kubik \((x/y)u^3+(z/y)v^3=w^3\) glatt (p≠3), vom Geschlecht 1. Hasse–Weil (Standardresultat wie in Astra §2) gibt ≥\(p+1-2\sqrt p\) rationale Punkte. Höchstens neun liegen auf den Koordinatenachsen oder der Ferngeraden; alle übrigen liefern neunfach gezählt die gesuchten Paare. Also wenigstens \((p-8-2\sqrt p)/9>0\) Paare für p>16. Für p=13 bestätigt der eigene Volltest dasselbe.

Damit ist \(Z=\varnothing\) für diese Familie bei großen p. Satz P schließt jede W-Schicht mit festem d aus. Das ist ein struktureller Ausschluss einer Familie im dünnen Rest, nicht bloß eine arithmetische Verletzung einer Schwelle.

## 7. Weitere Struktur der sicheren Richtungen: Graphpolynomtest

**Hergeleitet.** Ist Z nichtleer, wähle \(z_\infty\in Z\). Die p Spalten besetzen p der p+1 Geraden durch \(z_\infty\) je einmal, die übrige ist K-frei. Nimm sie als Ferngerade und \(z_\infty\) als Vertikalrichtung. Dann ist K exakt ein Graph \(\{(x,f(x)):x\in\mathbf F_p\}\), mit eindeutigem Polynom f vom Grad \(e\le p-1\). Die sicheren Punkte auf der Ferngeraden sind die nichtbestimmten Richtungen des Graphen.

Ein affiner Punkt \(P=(a,b)\), \(b\ne f(a)\), ist genau dann sicher, wenn die \(p-1\) Steigungen
\[
 (f(x)-b)/(x-a),\quad x\ne a
\]
alle verschieden sind. Die eine fehlende Steigung muss \(f'(a)\) sein: schreibe \(g(x)=(f(x)-f(a))/(x-a)\) (Grad≤p−2). Dann \(\sum_{x\ne a}g(x)=-f'(a)\), und \(\sum_{x\ne a}1/(x-a)=0\). Die Summe aller Steigungen in \(\mathbf F_p\) ist null.

Noch genauer, setze \(c=f(a)-b\ne0\) und \(f_j(a)\) als Hasse-Koeffizienten der Taylorentwicklung. Mit \(s=1/(x-a)\), der Ergänzung \(s=0\) zur fehlenden Steigung und Abzug der Konstante \(f'(a)\) ist die Nukleusbedingung äquivalent dazu, dass
\[
 H_{a,c}(s)=c s+\sum_{j=2}^{e} f_j(a)s^{p-j}
\]
ein Permutationspolynom auf \(\mathbf F_p\) ist.

Sei \(r=\min\{j\ge2:f_j(a)\ne0\}\) (f ist nichtlinear). Falls \(r=p-1\), liegen p−1 Graphpunkte auf der Geraden vom linearen Taylorteil plus der führenden Konstante: genau der Typ §3. Sonst \(2\le r\le p-2\).

Betrachte das r-te Potenzmoment der angeblichen Permutation. Es muss null sein. In der Expansion mod p sammelt die Summation in s nur positive Exponenten, die Vielfache von \(p-1\) sind. Der Term mit genau einem nichtlinearen Faktor und \(r-1\) linearen Faktoren kann nur j=r verwenden: Exponent \(p-j+r-1\), also genau p−1. Sein Beitrag ist \(-r f_r(a)c^{r-1}\), ungleich null als Polynom in c. Alle Beiträge mit mehreren nichtlinearen Faktoren haben kleinere c-Potenz, und der rein lineare Faktor summiert zu null. Also höchstens \(r-1\) mögliche c an dieser vertikalen Geraden.

Darüber hinaus: Wenn \(r(e-1)<p-1\), kann es überhaupt keinen weiteren Beitrag geben. In der Form mit l nichtlinearen Faktoren ist der Exponent modulo \(p-1\) gleich \(r-\sum_{i=1}^l j_i\). Bei \(l\ge1\) liegt die Summe zwischen r und \(re<r+p-1\). Der einzige zulässige Wert ist also r, erreicht nur mit l=1,j=r. Der nichtnull Beitrag oben kann nicht verschwinden, solange \(c\ne0\). Widerspruch.

**Korollar:** Bei \(e(e-1)<p-1\) hat K in diesem Chart keinerlei affine Nuklei, Z liegt auf der Ferngeraden. Satz ZL deckt somit alle solchen K ab, auch wenn Satz 5 wegen zu weniger Sekanten nicht greift. Im verbliebenen schwierigen Fall muss in **jedem** so aus einem Nukleus gebildeten Graphchart der Grad wenigstens \(\min\{e:e(e-1)\ge p-1\}\) betragen. Zudem liegen die affinen Kandidaten pro vertikaler Geraden unter der gerade hergeleiteten r−1-Schranke und müssen das Permutationskriterium erfüllen. Dies ist eine genaue algebraische Beschreibung der Nuklei, noch keine Klassifikation dieser hochgradigen Graphen.

## 8. Was bleibt tatsächlich offen?

Für \(d\le2\), \(p\) hinreichend groß, im Auftrag (höchstens eine reiche Spalte, Satz-5-Voraussetzung verletzt) kann ein noch nicht behandeltes Modell nur folgende **gleichzeitige** Eigenschaften besitzen:

1. Keine reiche Spalte (Ein-Reich-Zweig §3/§5.1 erledigt).
2. \(4\le M_0\le t_0(p)\), \(n(t_0)\le t_0\) und \(n(\lfloor p^{0.51}\rfloor)>\lfloor p^{0.51}\rfloor\). Mindestens \(p-t_0\) niedrige Büschel, doch nicht alle Büschel niedrig im \(\sqrt p\)-Maßstab.
3. \(Z\ne\varnothing\). Auf **jeder** projektiven Geraden \(\ell\) gilt \(|Z\setminus\ell|+1>\sqrt p/(64B_d)\); kein nahezu auf eine Gerade konzentrierter Kern. Die Graphchart-Beschränkungen aus §7 greifen ebenfalls. Eine externe klassische obere Schranke ist \(|Z|\le2(p-1)\), Gács–Sziklai–Szőnyi, *Two Remarks on Blocking Sets and Nuclei in Planes of Prime Order* (1996), [Corollary 3.5 im Artikeltext](https://www.academia.edu/84691852/Two_Remarks_on_Blocking_Sets_and_Nuclei_in_Planes_of_Prime_Order), p-Punkte-Fall der \(p+1-r\)-Schranke mit r=1. Gelesen, nicht für die neuen Ausschlüsse benötigt.
4. Eine W-Schicht mit τ>d muss zu **jeder** affinen Ebene mehr als \(t-d\) Außenpunkte haben, sonst greift Satz E; insbesondere höchstens \(p+2d-t-1\) W-Punkte je Ebene. Die schärfere Momentenversion verlangt außerdem viele verschiedene nichtnull Außenwerte unter jeder Normalen, für welche r<p gilt.
5. Dennoch nur \(O_d(p^{3/2})\) Konfliktpaare durch (P3). Also sind fast alle W-Paare sicher in genau dem verteilten Kern Z. Der noch fehlende Schluss ist eine geometrische Konzentration (oder ein anderer τ-Test) in dieser Lage.

Für allgemeines festes d gelten die neuen Eingänge 1 und 3–5 ebenfalls (ohne die besondere t₀-Obergrenze aus Satz 5); die Ausnahme \(p-1\) plus eine ist separat erledigt. Die schwache Form ist in diesen Teilfamilien vollständig, nicht für alle K. Ich habe keinen Gegenbeispieltyp mit wachsendem τ/d über Primkörpern gefunden. Die obige Liste ist eine nach den Ausschlüssen vollständige **notwendige Restbedingung**, keine Parametrisierung aller K mit diesen Bedingungen. Eine vollständige Strukturbeschreibung des verteilten Kerns bleibt offen.

**Nächster sinnvoller Schritt (vermutet):** eine Konzentrationsaussage für W aus (P3), den vielen Sekantenbedingungen von K und dem Nukleus-Permutationssystem §7. Es genügt bereits, eine Ebene mit \(p+d-O_d(\sqrt p)\) Punkten zu liefern. Dies würde mit Satz E alle festen Grade gleichzeitig erfassen. Ein Angriff allein auf hochgradige Faktoren des G-Polynoms erscheint nach diesem Befund weniger vordringlich.

## 9. Eigenständige exakte Rechnungen

Alle Prüfer sind Python-3-Standardbibliothek, ohne Solver und ohne Zufallsentscheidung über ein Ergebnis. Das ZIP enthält Quelltexte, POSIX-run.sh und Referenzdateien. Es wurden **nicht** alle K oder W für p=11,13,17 aufgezählt. Es sind exakte Einzelfalltests, Teilausschlüsse und eine vollständige normalisierte Kleinaufzählung der in §7 genannten niedriggradigen Graphen.

### 9.1 \(p-1\)-Fall und Ebenenabschälung (layers.py)

Für jede der sechs Kombinationen \(p=11,13,17\), \(d=2,3\) werden **alle h=0,…,d** der Konstruktion erzeugt: 21 W-Schichten insgesamt. Geprüft werden B auf sämtlichen Sekantenklassen, G an sämtlichen Paaren sowie τ und M mit eigenständiger exakter Rekursion auf Bitmengen (Unabhängigkeitszahl und Matching). Bei d=2 stets τ=M=2,3,4; bei d=3 stets τ=M=3,4,5,6. Damit ist die schwache Konstante 2 in diesen Fällen nicht nur theoretisch scharf, sondern die ganze Wertreihe realisiert. 
Für h=d ist das universelle Momentenfenster tatsächlich verletzt: z.B. p=11,d=2 weichen von den 1331 Formen 1080 im Test bis Grad 5 ab; p=13,d=3 1800 von 2197 im Test bis Grad 7. Das überprüft, warum der \(p-1\)-Fall separat stehen muss.

Daneben je p,d zwei nicht nahe kollineare K (Gitter, zwei besetzte Geraden), je mit voller sicherer W-Geraden und d Zusatzpunkten im einzigen zulässigen Ebenenlift: 12 W-Schichten. Alle liefern τ=M=d. Für jeden einzelnen Test werden **alle** \(p^3\) Linearformen gerechnet (1331,2197,4913). Das aus oberen Koeffizienten ermittelte G stimmt mit den tatsächlichen Zusatzfaktoren überein; die Momente und die Faktorabschälung in einer zweiten Ebene durch die volle Gerade (r=d) stimmen. Ein absichtlich verletzter (B)/(G)-Datensatz wird verworfen. Die universelle Herleitung von Satz E ist aber nicht auf diese linearen Zeugen beschränkt.

### 9.2 Kernlose Datensätze und Inzidenzbudget (geometry.py)

Der Prüfer bestimmt exakt alle Sekanten, die volle Funktion s(P), die Kernpunktzahl, die Inzidenzvarianzidentität und das ganzzahlige Paarbudget auf allen Projektivrichtungen. Für p≤17 zweiter, direkter Inzidenzweg (Punkt gegen jede Sekante). Je eine ausgewählte kernlose Menge mit höchstens einer reichen Spalte ergibt:

| p | d | tatsächliche obere Schranke für E aus dem Richtungsbudget | erforderliche Paarzahl | Urteil |
|---:|---:|---:|---:|---|
|11|2|63|78|keine W-Schicht|
|11|3|126|91|Test nicht entscheidend|
|13|2|69|105|keine W-Schicht|
|13|3|138|120|Test nicht entscheidend|
|17|2|106|171|keine W-Schicht|
|17|3|213|190|Test nicht entscheidend|

Der mittlere K ist das kubische Dreieck aus §6. Die beiden anderen K sind explizite fest abgelegte 3-Geraden-Kandidaten; ihre Koordinaten sind im Prüfer enthalten. Weitere Rechnungen für die kubische Familie bei p=19,31,43,61,97,127; der Budgettest schließt dort d=2 überall und d=3 ab 31 auf diesen sechs geprüften Werten aus (p=19,d=3 noch nicht). Bei kleinem p bedeutet ein nicht entscheidender Test **keinen** W-Zeugen. Die asymptotischen Aussagen beruhen auf den Herleitungen, nicht auf einer Hochrechnung der Tabelle.

### 9.3 Nukleus-Graphen (nuclei.py)

Für die drei p werden alle nach Translation/linearem Anteil und vertikaler Skalierung normalisierten monischen Graphpolynome mit \(2\le e,\ e(e-1)<p-1\) über Fₚ geprüft: 12 (p=11), 14 (p=13), 307 (p=17). **Alle** affinen P außerhalb des Graphen werden exakt durch direkte Steigungsmengen und unabhängig durch die Permutationsform von §7 geprüft. In allen diesen niedriggradigen Fällen keine affinen Nuklei. Zusätzlich fest gesäte Stichproben bei höherem Grad, die Schranke r−1 je Vertikaler, sowie zwei Vergleichsgraphen: \(f=x^{(p+1)/2}\) mit zwei Geraden und \(f=x^{p-1}\) als Ausnahme \(p-1\) plus eine. Letzterer hat 19,23,31 affine Nuklei und bestätigt, dass die hochgradige Ausnahme nicht stillschweigend wie ein niedriggradiger Graph behandelt werden darf.

Run im entpackten ZIP:

    sh run.sh

Prüft die drei Referenzdateien mit diff; PYTHONSAFEPATH=1 wird gesetzt und ist verträglich. Keine Repo-Änderung.


Vollständiger eigener Referenzlauf: etwa 4 Sekunden, Rückgabecode 0. Das Archiv enthält ausschließlich die drei Prüfer, die drei Referenzdateien und das Startskript.
