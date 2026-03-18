# Stay Up To Date

This repo is now a learning workspace, not a finished implementation.

You said you want to learn `DSA`, `RAG`, and `advanced SQL` yourself. That means the repo should give you:

- structure
- exercises
- milestones
- review checkpoints

It should not give you completed solutions.

## Goal

Build your own interview-prep project in Python that combines:

1. `Blind 75` DSA practice
2. tokenization, chunking, vector search, and RAG
3. complex SQL over your own learning data

## How We Will Work

For each topic, I will help you in this order:

1. define the problem clearly
2. give you the minimum theory you need
3. break implementation into small steps
4. review your code
5. point out bugs, tradeoffs, and missing pieces

I will not prebuild the full solution unless you explicitly ask for it.

## Current Repo State

The completed starter implementation has been removed.

What remains is a guided structure:

- `notes/` for your own understanding
- `src/` for your own implementation
- `workbooks/` for weekly tasks

## First Project

Build an **Interview Prep Knowledge Engine**.

It should eventually do this:

- store DSA problems and attempts
- store your notes
- tokenize and chunk documents
- generate embeddings
- search similar chunks
- answer questions using retrieved context
- log usage data
- expose that data for SQL analysis

## Build Order

Do not build everything at once.

### Phase 1

- DSA problem tracker
- SQL schema design
- first 10 Blind 75

### Phase 2

- tokenizer
- chunker
- note ingestion

### Phase 3

- embeddings
- vector similarity
- retrieval pipeline

### Phase 4

- answer generation
- evaluation
- analytics queries

## Week 1

Your tasks:

1. Solve these 5 Blind 75 problems in Python:
   - Two Sum
   - Best Time to Buy and Sell Stock
   - Contains Duplicate
   - Product of Array Except Self
   - Maximum Subarray
2. Write one markdown note for each problem in `notes/`.
3. Design a SQL schema on paper first:
   - `problems`
   - `attempts`
   - `documents`
   - `chunks`
4. Implement only the DSA tracker first.

## What I Should Do Next

I can help you in one of these ways:

1. design the first DB schema with you, without writing it for you
2. give you the exact Week 1 file structure and TODOs
3. start with DSA and walk you through the first Blind 75 problem properly
4. start with RAG fundamentals: tokenization and chunking

Pick one. The best starting point is usually `DB schema + project structure`, because it gives you a base to build on.
