# 4. Estimate

**Goal.** Decide how far a search must go before finding nothing means something.

- **Count expected failures.** Model the property as random where that is reasonable: if each object of size n fails
  with probability p(n), the expected number of failures up to size N is the sum of p(n) times the number of objects.
  For "every term is squarefree" claims about fast-growing sequences, p is about the sum of 1/q^2 over primes q:
  `nontheorems.squarefree.expected_square_hits` gives the number.
- **Use the small cases.** Fit how the margin (bound minus value) behaves as the size grows. A margin that shrinks
  suggests a failure at a size you can estimate; a margin that grows means search elsewhere.
- **Compare with what was already checked.** A search below the published bound is only a reproduction.

**Output.** A target range, and a sentence saying what a negative result over that range would show.
If the target is out of reach, go back to Prove for a narrower family.
