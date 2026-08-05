# Ethereum Transaction Analysis

**Explorer link:** https://etherscan.io/tx/0xa6fe3a99af39f1c5add52af0df9708b65e0325577107f4a0a9722b5380c9917a
(also viewable on Blockscout: https://eth.blockscout.com/tx/0xa6fe3a99af39f1c5add52af0df9708b65e0325577107f4a0a9722b5380c9917a)

## Transaction fields

| Field | Value |
|---|---|
| Transaction hash | `0xa6fe3a99af39f1c5add52af0df9708b65e0325577107f4a0a9722b5380c9917a` |
| Sender (From) | `0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97` |
| Recipient (To) | `0x388C818CA8B9251b393131C08a736A67ccB19297` |
| Transferred value | 8,700,271,176,442,897 wei ≈ 0.0087 ETH |
| Block number | 25,676,079 |
| Gas limit | 22,111 |
| Gas used | 22,111 |
| Gas price | 162,102,988 wei ≈ 0.162 Gwei |
| Transaction fee | 3,584,259,167,668 wei ≈ 0.0000036 ETH |
| Transaction status | Success |
| Input data | `0x` (empty - plain ETH transfer, no contract call) |

## Field explanations

**Transaction hash.** This is basically the transaction's fingerprint - a SHA-3/Keccak-256 hash of its contents, and it's what you use to look the transaction up anywhere (explorer, wallet, API).

**Sender (From).** The account that actually signed this and paid for it. It's an externally-owned account, so it's backed by a private key, not contract code.

**Recipient (To).** Who got the ETH. The input data field below is empty, so this is just a regular wallet address, not a smart contract being called.

**Transferred value.** How much ETH moved - 8,700,271,176,442,897 wei, which works out to about 0.0087 ETH (1 ETH = 10^18 wei).

**Block number.** Block 25,676,079 is the one that included this transaction, which is what fixes its position and ordering in the chain permanently.

**Gas limit vs. gas used.** The sender set a gas limit of 22,111 as the most they were willing to pay for; the transaction actually used exactly that much. That's a bit above the 21,000 baseline for a plain transfer, probably from EIP-1559/access-list overhead.

**Gas price.** 162,102,988 wei (~0.162 Gwei) per unit of gas - this times gas used gives you the fee below.

**Transaction fee.** 3,584,259,167,668 wei (~0.0000036 ETH), paid to the validator for including the transaction. It's just gas used × gas price.

**Transaction status.** Success - the transaction executed and wasn't reverted.

**Input data.** Empty (`0x`), which is how you can tell this was a plain ETH transfer rather than a call into a contract function.
