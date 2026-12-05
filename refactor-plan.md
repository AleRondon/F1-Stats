# Refactor Plan for DriverRanking and ConstructorRanking Updates

## Overview
The `DriverRanking` and `ConstructorRanking` classes have been updated with new attributes. This document outlines the necessary changes to ensure consistency across the entire codebase.

## Current State Analysis

### Classes Updated
1. **DriverRanking** - Added: `championship_probability`, `p1-p22`, `dnf`, `dsq`
2. **ConstructorRanking** - Added: `championship_probability`, `p1-p22`, `dnf`, `dsq`

### Files Requiring Updates
1. `database_functions_sqlite3.py` - Database schema and CRUD operations
2. `helper_functions.py` - Helper functions for position calculations
3. `main_functions.py` - Main ranking calculation logic

## Detailed Refactor Plan

### Phase 1: Database Schema Updates
**Status**: Not Started  
**Estimated Time**: 1 hour

#### Tasks:
1. Update `DriversRanking` table schema in `initialize_db()` to include new columns:
   - `championship_probability` (INT) - *Placeholder: Set to 0 initially*
   - `p1`, `p2`, ..., `p22` (INT)
   - `dnf` (INT)
   - `dsq` (INT)

2. Update `ConstructorsRanking` table schema in `initialize_db()` to include new columns:
   - `championship_probability` (INT) - *Placeholder: Set to 0 initially*
   - `p1`, `p2`, ..., `p22` (INT)
   - `dnf` (INT)
   - `dsq` (INT)

3. Update `add_constructor_ranking_toDB()` function to insert all new attributes
4. Update `add_drivers_ranking_toDB()` function to insert all new attributes

### Phase 2: Helper Functions Updates
**Status**: Not Started  
**Estimated Time**: 2 hours

#### Tasks:
1. Update `calculate_position_counts()` to properly handle the new position attributes
2. Create placeholder function `calculate_championship_probability()` that returns 0
   - *Note: This will be implemented in a future iteration*
3. Update any existing functions that reference ranking attributes

### Phase 3: Main Functions Updates
**Status**: Not Started  
**Estimated Time**: 3 hours

#### Tasks:
1. Update `calculate_drivers_rankings()` to:
   - Calculate position distribution (p1-p22, dnf, dsq)
   - Call placeholder probability function (returns 0)
   - Pass all new attributes when creating DriverRanking instances

2. Update `calculate_constructors_rankings()` to:
   - Calculate position distribution (p1-p22, dnf, dsq)
   - Call placeholder probability function (returns 0)
   - Pass all new attributes when creating ConstructorRanking instances

### Phase 4: Testing and Validation
**Status**: Not Started  
**Estimated Time**: 1 hour

#### Tasks:
1. Create test data with the new attributes
2. Verify database schema accepts new data
3. Verify ranking calculations produce expected results
4. Check log outputs for accuracy

## Implementation Order

1. **Phase 1**: Database Schema Updates
   - Complete before moving to Phase 2
   - Ensures database can store new attributes

2. **Phase 2**: Helper Functions Updates
   - Complete before moving to Phase 3
   - Provides necessary functions for main logic

3. **Phase 3**: Main Functions Updates
   - Complete before testing
   - Implements core ranking logic

4. **Phase 4**: Testing and Validation
   - Final phase
   - Ensures all changes work correctly

## Risk Assessment

### High Risk Items
1. **Database Schema Changes**: Altering existing tables could break existing data
   - Mitigation: Backup database before changes
   - Consider creating new tables with updated schema

2. **Data Migration**: Existing rankings won't have new attributes
   - Mitigation: Set default values for existing records
   - Consider script to populate new attributes from historical data

### Medium Risk Items
1. **Helper Function Changes**: May affect multiple parts of the codebase
   - Mitigation: Test each helper function in isolation

2. **Main Logic Changes**: Complex ranking calculations
   - Mitigation: Add detailed logging for debugging

## Completion Criteria

1. All database operations work with new schema
2. Ranking calculations produce accurate results
3. No data loss or corruption
4. All existing functionality preserved
5. New attributes properly calculated and stored

## Notes

- Maintain backward compatibility where possible
- Preserve existing code style and patterns
- Add comprehensive logging for new calculations
- Document any assumptions made during refactoring
- **Probability Calculation**: Placeholder function will return 0 initially. This will be implemented in a future iteration when the probability calculation logic is finalized.