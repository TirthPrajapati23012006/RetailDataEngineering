
flowchart TD
    A["DummyJSON API"] --> B["Extract: Python Requests"]
    B --> C["Raw JSON Files"]
    C --> D["JSON to CSV: Pandas"]
    D --> E["Transform: Pandas"]
    E --> F["Data Validation"]
    F --> G["Clean CSV"]
    F --> H["Rejected CSV"]
    F --> I["Data Quality Report"]
    G --> J["Load: SQLAlchemy"]
    J --> K[("Neon PostgreSQL")]

    L["Prefect Cloud"] -. "Schedules and orchestrates" .-> B
    L -.-> D
    L -.-> E
    L -.-> J

    M["Docker"] -. "Containerized execution" .-> B
    N["Pytest"] -. "Automated tests" .-> E
    N -.-> J
    O["GitHub Actions"] -. "Runs tests on push" .-> N
