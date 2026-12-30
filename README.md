# Todo Application Project

A feature-driven development web application for task management.

## Project Structure

```
todo-app/
├── README.md                    # This file - project overview and instructions
├── requirements.txt             # Python dependencies (if applicable)
├── .gitignore                   # Git ignore patterns
├── LICENSE                      # Project license
└── module-01-long-running-harness/
    ├── agent/
    │   ├── initializer.py       # Initializer script for AI agents
    │   ├── tools.py             # Available tool definitions
    │   └── smoke_llm.py         # LLM smoke test configuration
    ├── prompts/
    │   └── initializer.md        # Initialization prompt template
    ├── features.json            # 20 independently implementable features
    ├── progress.md              # Feature completion tracker
    └── [implementation files...]
```

## Setup Instructions

### Prerequisites

- **Node.js 18+** or **Python 3.9+** (choose your preferred technology stack)
- **Git** (for version control)
- A code editor with extension support

### Installation

1. Clone the repository: `git clone <repository-url>`
2. Navigate to the project directory: `cd todo-app`
3. Initialize Git if not already done: `git init`
4. Install dependencies: `npm install` or `pip install -r requirements.txt`

## Development Approach

### Feature-First Development

This project uses a **feature-first development approach**. Each feature in `features.json`:

- Is **independently implementable** by AI agents
- Has **clear acceptance criteria** for validation
- Can be **tested in isolation** without affecting other features
- Should pass all acceptance criteria before being considered "done"

### Implementation Guidelines

1. **Read the Feature Definition**
   - Review the `features.json` file for the feature you want to implement
   - Note the feature ID, description, steps, and acceptance criteria

2. **Choose Your Tech Stack**
   - **Frontend**: HTML, CSS, JavaScript (or React/Vue as appropriate)
   - **Backend**: Node.js/Express or Python Flask/FastAPI
   - **Database**: SQLite or PostgreSQL (based on choice)
   - **Testing**: Jest/Vitest or PyTest

3. **Implement the Feature**
   - Create clean, maintainable code
   - Follow established patterns from other features
   - Ensure your implementation passes all acceptance criteria

4. **Track Progress**
   - Update the `passes` field in `features.json` when the feature is complete
   - Mark the feature as done in `progress.md` with completion date and notes

5. **Test Your Work**
   - Run the feature steps manually to verify functionality
   - Use the smoke tests in `smoke_llm.py` for automated validation
   - Implement unit tests as defined in features.json (feat-020)

## Running the Application

### Basic Setup (Node.js/Express example)

```bash
# Install dependencies
npm install

# Run the development server
npm start
```

### Testing

```bash
# Run all tests
npm test

# Run a specific feature's tests
npx jest --testPathPattern="feat-001"
```

## Technology Stack Options

| Component | Option A | Option B |
|:----------|:---------|:---------|
| **Frontend** | HTML/CSS/JavaScript | React/Vue |
| **Backend** | Node.js/Express | Python Flask/FastAPI |
| **Database** | SQLite (local) | PostgreSQL |
| **Testing** | Jest/Vitest | PyTest |

Choose your preferred stack and configure accordingly. Documentation for each technology will be available in the respective README files.

## Feature Checklist

| # | Feature ID | Status |
|:-:|:-----------|:-------|
| 1 | feat-001 - Create task | ⬜ Pending |
| 2 | feat-002 - View tasks | ⬜ Pending |
| 3 | feat-003 - Edit tasks | ⬜ Pending |
| 4 | feat-004 - Delete tasks | ⬜ Pending |
| 5 | feat-005 - Complete tasks | ⬜ Pending |
| 6 | feat-006 - Filter by completion | ⬜ Pending |
| 7 | feat-007 - Filter by priority | ⬜ Pending |
| 8 | feat-008 - Search tasks | ⬜ Pending |
| 9 | feat-009 - Sort by date (created) | ⬜ Pending |
| 10 | feat-010 - Sort by due date | ⬜ Pending |
| 11 | feat-011 - Sort by priority | ⬜ Pending |
| 12 | feat-012 - Task priorities | ⬜ Pending |
| 13 | feat-013 - Due dates validation | ⬜ Pending |
| 14 | feat-014 - Categories | ⬜ Pending |
| 15 | feat-015 - Input validation | ⬜ Pending |
| 16 | feat-016 - Persistence | ⬜ Pending |
| 17 | feat-017 - Responsive design | ⬜ Pending |
| 18 | feat-018 - Empty state | ⬜ Pending |
| 19 | feat-019 - Error handling | ⬜ Pending |
| 20 | feat-020 - Unit tests | ⬜ Pending |

**Total Features:** 20  
**Completed:** 0  
**Remaining:** 20

## Completion Criteria

This repository is considered ready for development when:

- All 20 features are defined in `features.json`
- A feature can be implemented and tested independently
- The project structure supports incremental development
- Documentation is clear and up-to-date

## Strict Constraints

- **Do not implement all 20 features** - Each AI worker agent should tackle one feature at a time
- **Do not mark any feature as passing** until acceptance criteria are verified
- **Do not remove or merge requirements** from the original specification
- **Make features independently testable** without affecting others
- **Keep the application simple** enough for incremental development
- **Preserve existing project files** - Only modify within permitted paths

## Contact & Support

For issues, questions, or feature requests related to this project:

1. Check existing documentation in the `module-01-long-running-harness/prompts/` directory
2. Review the initialization prompts for guidance
3. Consult with your AI agent coordinator for implementation support

---

*This project uses a feature-first development approach designed for multi-agent, incremental development.*

*Last updated: Feature definitions complete - 20 features ready for implementation*
