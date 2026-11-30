# Module 04 – Integrity Notes

## Surprising observations
The unconstrained table can accept invalid or inconsistent data. Constraints prevent many of these problems directly at the database level.

## Most challenging constraint
The STRICT table behavior was important to understand. SQLite rejected the text value 'hot' in the REAL column with a datatype error.

## CHECK constraint observation
The CHECK constraint rejected a value of 9000 because it was outside the permitted range.

## Key takeaway
Constraints such as CHECK, UNIQUE and FOREIGN KEY help protect data integrity. They reduce the risk of invalid data entering the database.

## Pod discussion
A pod discussion has not yet taken place. Agreed points and unresolved questions are therefore pending.
