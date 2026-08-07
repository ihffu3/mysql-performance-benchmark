-- Benchmark categories and recorded times from the completed test.
-- Exact tables, predicates, index definitions, and affected-row counts are TODO.

-- INPUT
-- Batch INSERT, 30,000 rows per commit.
-- Approximately 300 million records: 11,982.13 s.
-- TODO: restore the original INSERT statement and column order.

-- SELECT: table scan without index, 13.067 s.
-- TODO: restore the original SELECT statement and predicate.

-- SELECT: indexed query, 12.678 s.
-- TODO: restore the original index definition and matching SELECT statement.

-- SELECT: COUNT using a covering index, 0.546 s.
-- TODO: restore the original covering index and COUNT statement.

-- UPDATE
-- DECIMAL(12,2) produced data-truncation warnings.
-- The field was changed to DECIMAL(14,4); update test: 144.76 s.
-- TODO: restore the original UPDATE statement and affected-row count.

-- OUTPUT
-- Performance results, charts, and analysis data were generated.
-- TODO: restore the original export statement and standalone timing, if any.

