# Module 5 – Implementation Decision Note

## Feature Implemented
Memory Bank – Allows learners to add and view up to 10 saved math problems.

## Requirement
This feature allows learners to store and save math problems for future practice.

## Acceptance Criteria
- Users can add valid math problems.
- Duplicate problems are rejected.
- Invalid problems display an error message.
- The Memory Bank holds a maximum of 10 problems.
- Saved problems remain available after restarting Flask.

## Implementation Changes

**Flask (app.py)**
- Added the `/memory-bank` route.
- Added a Memory Bank link to the home page.
- Handles form submissions and displays feedback.

**Business Logic (dataman/logic.py)**
- Reused the existing MemoryBank class.
- Reused problem validation and the 10-problem limit.

**Storage (dataman/store.py)**
- Reused JsonFileStore.
- Saved problems in dataman_store.json.
- Verified saved problems remain after restarting Flask.

**Interface (templates/memory_bank.html)**
- Added a form for entering problems.
- Displays saved problems and the problem count.

## Testing Evidence
- Original Flask practice tests: 2 passed.
- New Memory Bank tests: 4 passed.
- Total automated tests: 6 passed.
- Browser testing confirmed adding problems, duplicate prevention, and invalid-input feedback.
- Verified saved problems remained after restarting Flask.

## Implementation Decision
**Kept:** Existing business logic and JSON storage.
**Added:** Flask route, Memory Bank features, and automated tests.
**Deferred:** Practicing saved problems through GO, the final score, and clock ticks. These features are outside the scope of this implementation.

## Evaluation
The Memory Bank save-and-list feature extends the existing application while keeping the interface, business logic, and storage responsibilities separate.
The original practice functionality remains intact, and all six automated tests pass.
