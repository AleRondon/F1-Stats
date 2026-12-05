# F1 Stats App Development Plan

## Iterations

### ✅ Completed
*(None yet  - this section will track completed iterations with feedback)*

### 🚧 In Progress
*(None yet  - this section will track active iterations)*

### 📋 Pending

1. **Update data input mode from static CSV to OpenF1 API**
   - *Rationale*: API provides real-time data, making the app more dynamic
   - *Tasks*:
    1. Refactor `api_functions.py` to handle OpenF1 API endpoints
    2. Create `data_api.py` for data retrieval and caching
    3. Update `main.py` to use new data pipeline
   - *Dependencies*: None
   - *Testing*: Verify API responses and error handling

2. **Update data storage from SQLite to PostgreSQL**
   - *Rationale*: Better scalability for future features
   - *Tasks*:
    1. Create Dockerfile for PostgreSQL container with schema from `database_functions_sqlite3.py`
    2. Implement `database_functions_postgresql.py` with connection pooling
    3. Update `main.py` for new database backend
   - *Dependencies*: Iteration 1 (API data structure)
   - *Testing*: Data migration script and connection stability

3. **Add championship probability calculations**
   - *Rationale*: Core analytical feature for users
   - *Tasks*:
    1. Implement percentage difference logic in `calculations.py` (new file)
    2. Add visualization methods for probability trends
   - *Dependencies*: Iteration 2 (PostgreSQL for historical data)
   - *Testing*: Edge cases (tie scenarios, last race calculations)

4. **Create Web Interface (Flask)**
   - *Rationale*: User accessibility
   - *Tasks*:
    1. Basic routes for standings and probabilities
    2. Static file serving for charts
   - *Dependencies*: Iteration 3 (calculations API)
   - *Testing*: Browser compatibility and responsive design

5. **Implement Testing Framework**
   - *Rationale*: Code reliability
   - *Tasks*:
    1. Unit tests for calculation logic
    2. Integration tests for API/database
   - *Dependencies*: All previous iterations
   - *Testing*: Test coverage reports

6. **Create Application Dockerfile**
   - *Rationale*: Deployment readiness
   - *Tasks*:
    1. Multi-stage build for production
    2. Health checks and environment variables
   - *Dependencies*: Iteration 4 (web interface)
   - *Testing*: Container startup and resource limits

