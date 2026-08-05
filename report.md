# Technical Report - Mini Blockchain and Ethereum Transaction Analysis

## 1. Overview

For this assignment I built a small blockchain simulation in Python that
shows how blocks get created, hashed with SHA-256, mined with a basic
proof-of-work, and checked for validity - including what happens when
someone tampers with a block after the fact (Part A). I also picked a
real, successful Ethereum transaction from a public block explorer and
went through its fields one by one (Part B).

## 2. Design decisions

**Language and dependencies.** I kept `src/blockchain.py` to just the
standard library - `hashlib`, `json`, `time`. There's no need for an
external hashing library since `hashlib` already gives me SHA-256, and
the brief is explicit that this doesn't need networking or real
cryptocurrency. The only third-party package I installed is `jupyter`,
and that's only for the demo notebook, not the actual blockchain logic.

**Block structure.** A `Block` holds `index`, `timestamp`, `data`,
`previous_hash`, `nonce`, and its own computed `hash`. For `data` I used
a plain dict - `{"sender": ..., "receiver": ..., "amount": ...}` - since
the scenario in the brief is a fintech training tool, so it made sense
to model something transaction-shaped instead of a generic string.

**Hashing.** `calculate_hash()` dumps all of a block's fields (nonce
included) to JSON with sorted keys, then runs SHA-256 over that string.
Sorting the keys matters more than it looks like at first - without it,
Python doesn't guarantee dict ordering stays the same between when a
block is mined and when `is_valid()` recomputes the hash later to check
it, and a different key order would silently produce a different hash
for identical data.

**Proof of work.** `mine(difficulty)` just keeps bumping the nonce and
recalculating the hash until it starts with `difficulty` zeros. I made
difficulty a constructor argument on `Blockchain` instead of a constant
buried in the mining function, defaulting to 2 (so hashes start with
"00" as required), so it's actually configurable like the brief asks.

**Validation.** `is_valid()` goes through the chain once and checks two
things per block: does its stored hash match what you'd get by
recalculating it from scratch, and does its `previous_hash` actually
equal the previous block's hash. I needed both checks, not just one -
if you only checked the stored hash, someone could edit a block's data,
recompute its hash to match, and the chain would still look valid even
though the link to it is now describing different data than what the
next block "remembers." Checking the link too catches that.

**Genesis block.** Built automatically when you create a `Blockchain`,
with `previous_hash` set to `"0"`, and it goes through the same mining
step as every other block. I didn't want to special-case it in
`is_valid()`, so it just behaves like a normal block that happens to be
first.

## 3. Testing

`test_blockchain.py` has eight checks using plain `assert` statements,
run from an `if __name__ == "__main__"` block - I didn't bring in pytest
since this is small enough that it wasn't worth the extra dependency.
What's covered:

- Hashing is deterministic, and changes when the data changes.
- `mine()` actually produces a hash with the right prefix.
- The genesis block gets created correctly.
- `add_block()` links to the previous block's hash and meets the PoW
  target.
- Five blocks can be added without issues.
- The chain reports valid before anything is tampered with.
- The chain reports invalid once a block's data is changed directly
  without recalculating its hash - this is the main thing the whole
  assignment is trying to demonstrate.

Running `python test_blockchain.py` prints `All tests passed`. I also
ran the whole notebook end to end with `jupyter nbconvert --execute` to
make sure it runs cleanly outside of just clicking through cells
manually, then took screenshots of the mining output and the
before/after tampering result - those are in `screenshots/`.

## 4. Part B - Ethereum transaction analysis

I picked one real, successful transaction -
`0xa6fe3a99af39f1c5add52af0df9708b65e0325577107f4a0a9722b5380c9917a`
from block 25,676,079 - and wrote up every required field (sender,
recipient, value, gas limit/used/price, fee, status, input data) with a
short explanation of what each one means. That's all in
`transaction-analysis/ethereum-transaction-analysis.md`, along with the
explorer link.

## 5. Limitations

- No networking, no multiple nodes talking to each other, nothing gets
  saved to disk - the chain only exists while the notebook or test is
  actually running. That's on purpose, the brief says this doesn't need
  P2P.
- Transactions aren't signed and there's no balance tracking, so `data`
  is really just a record, not something cryptographically proven to
  come from whoever it says it's from.
- Difficulty is set low (2) so mining finishes instantly for the demo -
  a real system would need it much higher and adjusted dynamically.
- `is_valid()` re-hashes every block every time it's called, which is
  totally fine for a chain of five or six blocks but wouldn't scale to
  a chain with millions of them.

## 6. Conclusion

Everything the brief asks for in Part A is there: genesis block, SHA-256
hashing, configurable proof-of-work, a validation function, and a clear
before/after demonstration of tampering breaking the chain. Together
with the Part B writeup, it covers both sides of the assignment - how a
small hash-linked ledger enforces its own integrity, and what a real
transaction on a public chain actually looks like under the hood.

## AI usage note

I used Claude (Anthropic) while working on this assignment - mainly for
brainstorming the design before writing any code, getting suggestions on
the `Block`/`Blockchain` implementation and tests, and looking up a real
Ethereum transaction through a public explorer API instead of scrolling
Etherscan by hand. I read through and ran everything myself (tests,
notebook) before treating it as done, and cross-checked the transaction
fields against the explorer link in the analysis file.
