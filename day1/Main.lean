import Day1

def main : IO Unit := do
  let lines ← IO.FS.lines "../input.txt"
  let nums : Array Int := lines.filterMap (fun s => s.trimAscii.toString.toInt?)

  let mut counts : Std.HashMap Int Nat := {}
  for n in nums do
    counts := counts.insert n (counts.getD n 0 + 1)

  let pairs := counts.toArray

  let mostCommon  := (pairs.qsort (fun a b => a.2 > b.2)).extract 0 3
  let leastCommon := (pairs.qsort (fun a b => a.2 < b.2)).extract 0 3

  let prodMC  := mostCommon.foldl  (fun acc (num, _) => acc * num) 1
  let prodLC := leastCommon.foldl (fun acc (num, _) => acc * num) 1

  IO.println s!"Product Largest : {prodMC}"
  IO.println s!"Product Smallest: {prodLC}"
