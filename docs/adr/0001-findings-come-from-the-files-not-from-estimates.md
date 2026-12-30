# ADR 0001: Findings come from the files, not from estimates

**Status:** Accepted
**Date:** 2026-12-30

## Context

The ledger printed an age for every dependency. The number was one of two constants, 400 or 500 days, whatever the package.

## Decision

1. Every finding points to a file and a line, or to a dependency declaration.
2. Dependency findings report what the declaration shows: no version constraint.
3. Findings are sorted, so two runs on the same tree are identical.

## Consequences

The ledger says less about dependency age. A tool that reads the package registry is the right place for it.
