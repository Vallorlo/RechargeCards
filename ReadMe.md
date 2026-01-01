# Recharge Card Management System

A small Python-based desktop application that simulates a prepaid recharge card ecosystem.  
The project covers **card generation, validation, expiration handling, duplication prevention, and balance charging**, implemented using object-oriented design and file-based persistence.

## Features
- **Recharge Card Generation**
  - Generates prepaid card numbers for multiple denominations (5, 10, 20, 50, 100).
  - Cards include type identifier, serial number, and expiration date.
  - Duplicate prevention using seed-based randomization and validation logic.

- **Card Validation & Security**
  - Validates card type, serial integrity, and expiration date.
  - Prevents reuse of previously charged cards.
  - Rejects invalid or expired cards.

- **Desktop GUI**
  - Tkinter-based user interface for:
    - Charging recharge cards
    - Viewing account name and balance
    - Generating recharge numbers sequentially
  - User-friendly status messages and error handling.

- **Persistent Storage**
  - Account balance and user data stored in text files.
  - Used card numbers are logged to prevent reuse.
  - Recharge numbers are stored and consumed sequentially.

## Project Structure
