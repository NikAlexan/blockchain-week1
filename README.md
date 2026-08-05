# Assignment 1 - Blockchain Foundations and Hash-Linked Ledger

A small blockchain simulation for Part A, plus a writeup of a real Ethereum
transaction for Part B.

## Requirements

- Python 3.10+

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the tests

```bash
python test_blockchain.py
```

Expected output: `All tests passed`.

## Running the demo

```bash
source .venv/bin/activate
jupyter notebook demo.ipynb
```

Run all cells top to bottom. It mines 5 blocks on top of the genesis block,
prints out each block's hash/previous hash/nonce, checks that the chain is
valid, then tampers with one block's data and shows the chain flips to
invalid. Screenshots of that output are in `screenshots/`.

## Project structure

```
Week 1/
├── src/blockchain.py          Block, Blockchain, PoW, validation
├── test_blockchain.py         assert-based self-check
├── demo.ipynb                 mining + tamper demonstration
├── screenshots/                required output screenshots
├── transaction-analysis/      Part B - Ethereum transaction writeup
├── requirements.txt
└── report.md
```

## AI usage declaration

| Field | Value |
|---|---|
| AI tool used | Yes - Claude |
| Purpose | Brainstorming the design, suggestions on the Block/Blockchain code and tests, pulling a real transaction from a block explorer |
| Student verification | Ran the tests and the notebook myself, checked the transaction fields against the explorer link |
