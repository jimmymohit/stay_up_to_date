# Week 1 Workbook

## Objective

Build the first layer yourself:

- solve 5 array problems
- write your own notes
- design the first database schema

## Deliverables

Create these files yourself:

- `notes/two_sum.md`
- `notes/best_time_to_buy_and_sell_stock.md`
- `notes/contains_duplicate.md`
- `notes/product_of_array_except_self.md`
- `notes/maximum_subarray.md`

Create these code files yourself:

- `src/stay_up_to_date/db.py`
- `src/stay_up_to_date/dsa/progress.py`

For each DSA note, use the standard structure from `notes/README.md`:

- question
- example
- constraints
- brute-force idea
- optimized idea
- why it works
- complexity
- mistakes
- revision prompt

Reference questions are available in `notes/blind75_week1_questions.md`.

## Tasks

### Task 1: DSA

For each of the first 5 problems, write:

- brute-force idea
- optimized idea
- time complexity
- space complexity
- common mistake

### Task 2: Schema Design

Design these tables before writing SQL:

- `problems`
- `attempts`

Questions to answer:

- What is the primary key of each table?
- How do attempts link to problems?
- Should status be free text or constrained?
- What fields will help you analyze weak areas later?

### Task 3: Python

Implement one function at a time:

1. connect to a SQLite database
2. create tables
3. insert one problem
4. log one attempt
5. fetch latest attempts

## Review Standard

When you send me your version, I will review:

- schema quality
- naming
- correctness
- edge cases
- whether your design can support later RAG work
