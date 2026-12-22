# open-rental-ledger

**Developer preview · MIT**

## Purpose

Record rent charges and payments in a replay-safe local ledger.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

The application saves state atomically in `open-rental-ledger.json`. Use `show` to inspect it, `backup` to replace the previous snapshot, and `restore` to replace current state from that trusted local snapshot.

## Commands

`charge ID UNIT AMOUNT`, `pay ID UNIT AMOUNT`, and `balance UNIT`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

Integer minor units in one currency. No contracts, interest, payment processing, or tenant information. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

