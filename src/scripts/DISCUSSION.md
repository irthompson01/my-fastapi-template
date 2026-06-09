# Solution Design Discussion Questions

Five system-design prompts for MORSE Corp fullstack interview prep. MORSE builds cloud-hosted applications for DoD customers in areas like autonomous vehicle mission planning, situational awareness, simulation, and decision support.

These are **not** tied to the Python problems in `PRACTICE.md`. Practice talking through architecture, API design, frontend structure, cloud deployment, and tradeoffs out loud — the way you would in a whiteboard or conversational design round.

**Typical stack context:** React frontend, Python backend (FastAPI or similar), PostgreSQL or object storage, AWS/Azure, Docker/Kubernetes, Agile + DevSecOps.

---

## 1. Mission Planning Workbench

**Scenario:** Operators need a web application to build, validate, and submit autonomous vehicle missions. A mission consists of ordered waypoints, timing constraints, sensor tasks, and battery/feasibility checks computed by backend services.

**Design a fullstack solution. Discuss:**

- How do you split responsibilities between the React UI, backend API, and existing planning/validation services?
- What does the REST (or GraphQL) API surface look like for creating, editing, validating, and submitting a mission?
- How do you model mission state (draft, validating, valid, submitted, rejected) on the backend and reflect it in the UI?
- Where do expensive feasibility checks run — synchronously on save, async job queue, or on submit only?
- How do you handle partial saves, undo, and preventing two operators from clobbering the same mission?

---

## 2. Live Situational Awareness Dashboard

**Scenario:** Analysts monitor a map-based dashboard showing vehicle position, sensor coverage, alerts, and telemetry health for an active operation. Data arrives continuously from field systems; dozens of users may watch the same operation concurrently.

**Design a fullstack solution. Discuss:**

- WebSockets vs server-sent events vs polling — what do you use for position updates, alerts, and stale-sensor warnings, and why?
- How do you structure the React app (state management, map layer, alert panel) so the UI stays responsive under high update rates?
- What do you cache at the edge vs compute on every update? What belongs in Redis vs the browser?
- How do you define and expose "stale telemetry" or coverage gaps to the frontend?
- What happens when a client disconnects and reconnects mid-mission — how do they catch up without replaying the entire stream?

---

## 3. Simulation Results Explorer

**Scenario:** Engineers run large batch simulations (thousands of scenarios) that produce time-series outputs, summary metrics, and geospatial overlays. Users need to search past runs, compare scenarios side-by side, and drill into a single run's timeline.

**Design a fullstack solution. Discuss:**

- Where do raw simulation artifacts live (S3/blob storage, database, both)? What metadata do you index for search?
- How do you avoid loading multi-gigabyte result files into the API layer or browser?
- What API endpoints and pagination strategy support "list runs → open run → scrub timeline → compare two runs"?
- How do you render geospatial overlays and charts performantly in React when a single run has millions of points?
- How would you add a "share this view" link that reproduces the same filters, time range, and comparison selection?

---

## 4. Cloud Deployment and DevSecOps

**Scenario:** Your team is ready to deploy the mission planning and dashboard applications to a government cloud environment. Containers exist locally via Docker Compose; production requires Kubernetes, CI/CD, and compliance with security guidelines.

**Design the delivery pipeline and runtime architecture. Discuss:**

- How do you structure services (frontend static hosting, API, workers, database) for Kubernetes?
- What does the CI/CD pipeline enforce before merge vs before deploy (tests, SAST, container scan, IaC validation)?
- How are secrets, TLS certificates, and environment-specific config managed?
- What health checks, logging, and metrics do you expose so operators can diagnose failures during a live mission?
- How do you approach zero-downtime deploys and rollback when a bad release hits production during an exercise?

---

## 5. Role-Based Access and Audit for Multi-Tenant Operations

**Scenario:** The platform serves multiple customer programs from shared infrastructure. Users have different roles (viewer, planner, approver, admin). Some missions and telemetry feeds are classified or compartmented; every view and state change must be auditable.

**Design auth, authorization, and audit across frontend and backend. Discuss:**

- Where does authentication live (IdP integration, session tokens, JWT)? What does the React app store and how do you prevent token leakage?
- How do you enforce authorization — middleware, per-route policies, row-level security in the database?
- How do you prevent a viewer from calling a planner-only API directly, even if they craft the HTTP request themselves?
- What audit events do you record, where do they land, and how do you keep audit writes from blocking user-facing latency?
- How does the UI adapt when a user lacks permission — hide controls, disable actions, or show explicit "access denied" states?
