// This is a Typst project (https://typst.app/)

#let input = read("input.txt")

// Store the number of times each id shows up.

#let counts = (:)
#for num in str.split(input) [
  #let count = counts.at(num, default:0)
  #counts.insert(num, count + 1)
]

#let sorted_counts = counts.pairs().sorted(key: x => x.at(1))


// Find and display the product of the three
//    part 1: most common IDs
//    part 2: least common IDs

#let product = 1
#for num in sorted_counts.rev().slice(0, 3) [
  #(product = product * int(num.at(0)))
]
The answer to Part 1 is #product.

#let product = 1
#for num in sorted_counts.slice(0, 3) [
  #(product = product * int(num.at(0)))
]
The answer to Part 2 is #product.
