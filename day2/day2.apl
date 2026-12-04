⍝ Dyalog APL

i ← 'roygbv' ⍳ ∊⊃⎕NGET 'input.txt' 1    ⍝ Load input data and map to integers
F ← {+/{⍵+6×⍵≤0}⍵-1,((⍴⍵)-1)↑⍵}         ⍝ Sums the distances between consecutive numbers

F i                     ⍝ Part 1
F i[⍋1 6 5 4 3 2[i]]    ⍝ Part 2
