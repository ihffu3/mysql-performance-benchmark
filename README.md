# Large-scale MySQL Storage and Performance Benchmark

## Overview

A large-scale MySQL storage and performance benchmark project built around data generation, batch insertion, SQL query analysis, index optimization, and update testing. A game-revenue data scenario was used to construct the relational dataset for storage and query measurements; this repository presents the engineering workflow and recorded results, not a commercial system.

The original executable scripts and complete schema were not retained in the available project materials. The Python and SQL files in this public version therefore preserve confirmed parameters and provide clearly marked `TODO` integration points instead of reconstructing unverified details.

## Dataset

- Database: MySQL 8.4
- Tables: 30
- Records per table: 10 million
- Total completed dataset: approximately 300 million records
- Original target: 30 tables x 50 million records; this was a design target, not the completed dataset

No large-scale dataset or database dump is included in this repository.

## Implementation

- Python-based data generation
- Batch `INSERT` with 30,000 rows per commit
- Relational SQL schema design for MySQL 8.4
- Query comparison with no index, a regular index, and a covering index
- Update testing after correcting a decimal precision issue

The public code keeps database-specific table names, columns, connection settings, and query predicates as `TODO` items because those details are not available in the confirmed source material.

## Benchmark Tasks

### Input

Data was written with Batch `INSERT`, committing 30,000 rows per batch.

- Dataset: approximately 300 million records
- Recorded elapsed time: **11,982.13 s**

### Select

The query tests compared different access paths and index structures:

- Table scan without index: **13.067 s**
- Select with index: **12.678 s**
- `COUNT` using a covering index: **0.546 s**

The exact SQL predicates and execution plans are not present in the available materials and remain `TODO` items.

### Update

The initial `DECIMAL(12,2)` definition produced data-truncation warnings. The field precision was changed to `DECIMAL(14,4)` before the update test was completed.

- Recorded update time: **144.76 s**
- Exact update statement and affected-row count: **TODO**

## Results

| Task | Variant | Recorded time (s) |
| --- | --- | ---: |
| Input | Batch INSERT | 11,982.13 |
| Select | Table scan without index | 13.067 |
| Select | Indexed query | 12.678 |
| Select | Covering-index COUNT | 0.546 |
| Update | After changing the field to DECIMAL(14,4) | 144.76 |

The machine configuration, MySQL server parameters, standalone Output-task timing, and original chart filenames are not confirmed. The values above should therefore be read as recorded results from the original test environment, not as hardware-independent benchmarks. Machine-readable values are available in [`results/performance_result.csv`](results/performance_result.csv).

## Project Structure

```text
.
├── benchmark/
│   ├── insert_test.py
│   ├── select_test.py
│   └── update_test.py
├── generator/
│   └── generate_data.py
├── results/
│   ├── charts/
│   └── performance_result.csv
├── sql/
│   ├── benchmark_queries.sql
│   ├── create_database.sql
│   └── create_tables.sql
├── README.md
└── requirements.txt
```

## Usage

This snapshot is not yet an end-to-end rerunnable benchmark because the original schema, connector package, connection configuration, and query text are unavailable.

1. Search the repository for `TODO` and restore the original database name, schema, columns, and SQL statements.
2. Add the confirmed MySQL Python driver to `requirements.txt`.
3. Connect the generic batch and timing helpers to that driver.
4. Run only against a dedicated test database and record the hardware and MySQL configuration with any new results.

The confirmed scale and batch configuration can be inspected without generating data:

```bash
python generator/generate_data.py
```

