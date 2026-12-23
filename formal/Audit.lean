import Basic
open Sixty

example (j : Nat) (hj : j < 4021) : tab0.count j ≤ 6 := aligned j hj

example (j : Nat) (hj : j < 4021) : tab1.count j ≤ 5 := twistedEven j hj

example (j : Nat) (hj : j < 4021) : tab2.count j ≤ 3 := twistedOdd j hj

example (j : Nat) (hj : j < 4021) : shortTwist.count j ≤ 2 := twistedTwo j hj

example (j : Nat) (hj : j < 4021) (hi : other j = true) :
    tab0.count j ≤ 5 := sixKeys j hj hi

example (d : Nat) (hd : d ∈ [1,3,4,5,8,9]) :
    360 / d * d = 360 := denominators d hd

example :
    259^60 % 4021 = (1:Nat) ∧ 259^30 % 4021 ≠ (1:Nat) ∧
    259^20 % 4021 ≠ (1:Nat) ∧ 259^12 % 4021 ≠ (1:Nat) := orderCheck

example (xs : List Nat) (j : Nat) (h : xs.length < 4096) :
    (pack xs / 4096^j) % 4096 = xs.count j := packCount xs j h

#print axioms Sixty.aligned
#print axioms Sixty.twistedEven
#print axioms Sixty.twistedOdd
#print axioms Sixty.twistedTwo
#print axioms Sixty.sixKeys
#print axioms Sixty.denominators
#print axioms Sixty.orderCheck
#print axioms Sixty.packCount
