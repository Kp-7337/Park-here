# PARK HERE — Updated Inspection, Discovery & Implementation Plan

**Tagline:** Find Your Slot. Book Your Space. Park Smart.  
**Workspace:** `d:\Park Here`  
**Status:** Step 0 & Step 1 Complete (All 8 Legacy Tests 64/64 Passed); Final Step 2 Plan Ready — Awaiting Explicit Approval to Start Phase 1 (No Application Code Written)

---

## Step 0 — Updated Inspection Report (Read-Only)

### 1. Repository & Workspace State
- **Git & Root:** `d:\Park Here` contains `legacy/` and is not yet a Git repository (`git status` returns `fatal: not a git repository`; Git `2.49.0.windows.1` is installed). `docs/prompts/` (`B`, `C`, `D`, `E`) is not present in the workspace.
- **Complete `legacy/` Contents Verified:**
  - **Entry points:** `legacy/main.py` (583 lines, 17-option CLI), `legacy/gui.py` (1611 lines, 8-tab Tkinter GUI).
  - **Data:** `legacy/data/__init__.py`, `legacy/data/sample_data.py` (362 lines).
  - **Structures:** `legacy/structure/__init__.py`, `stack.py`, `queue.py`, `priority_queue.py`, `linked_list.py`, `binary_search_tree.py`, `graph.py`.
  - **Parking Logic & Algorithms:** `legacy/parking/__init__.py`, `parking_functions.py` (492 lines), `search_sort.py` (252 lines).
  - **8 Test Suites:** `test_binary_search_tree.py`, `test_stack.py`, `test_linked_list.py`, `test_priority_queue.py`, `test_search_sort.py`, `test_queue.py`, `test_parking.py`, `test_graph.py`.
  - **Documents & Media:** `Smart_Parking_Management_and_Navigation_System.docx`, `Smart_Parking_Management_and_Navigation_System.pdf` (18 pages), `Smart_Parking_Management_and_Navigation_System_Mini_Project_Presentation.pptx` (12 slides), `Smart_Parking_System_Presentation.pptx` (13 slides), and `legacy/screenshots/` (11 PNG images).
- **Environment Tooling (Independently Verified):**
  - **Node.js / npm / Angular CLI:** `Node.js v22.23.5`, `npm 11.7.0`, `Angular CLI 21.0.4` (`ng version` passes cleanly on Node `22.23.5` with no warnings).
  - **Python:** `Python 3.14.7` verified at `C:\Users\Asus\AppData\Local\Programs\Python\Python314\python.exe` (target for `backend/.venv`); default `python` on Machine PATH is `Python 3.15.2`.
  - **Git:** `git version 2.49.0.windows.1` (workspace not yet initialized as a Git repo).
  - **PostgreSQL (`17.12` on `localhost:5432`):** `C:\Program Files\PostgreSQL\17\bin` is present in Windows User `PATH`. Full-path invocation verified `psql (PostgreSQL) 17.12` and `pg_isready` reported `localhost:5432 - accepting connections` *(note: bare `psql` requires a refreshed terminal session PATH; `docker` is not installed)*.
  - **`btree_gist` (`1.7`):** User-reported enabled in `postgres`; direct `psql` query by the agent returned `fe_sendauth: no password supplied` (awaiting local DB credentials in `.env` during Phase 1).
  - **Ports `8000` & `4200`:** Verified free (no active TCP listeners).

### 2. Legacy Execution & Test Results
- **Import Check:** `python -c "import sys; sys.path.insert(0, 'legacy'); import main, gui; print('Imports OK:', main.setup_navigation_graph().get_locations().__len__())"` exited with code `0` (`Imports OK: 10`).
- **All 8 Legacy Test Suites Executed** (with `PYTHONPATH=d:\Park Here\legacy` on Python `3.15.2`):

| Test File | Assertions | Exit Code | Result |
|---|---:|---:|---|
| `test_binary_search_tree.py` | 9 / 9 | 0 | **PASSED** |
| `test_stack.py` | 8 / 8 | 0 | **PASSED** |
| `test_linked_list.py` | 10 / 10 | 0 | **PASSED** |
| `test_priority_queue.py` | 6 / 6 | 0 | **PASSED** |
| `test_search_sort.py` | 8 / 8 | 0 | **PASSED** |
| `test_queue.py` | 7 / 7 | 0 | **PASSED** |
| `test_parking.py` | 10 / 10 | 0 | **PASSED** |
| `test_graph.py` | 6 / 6 | 0 | **PASSED** |
| **Total** | **64 / 64** | **0** | **100% PASSED** |

---

## Step 1 — Updated Discovery Report

### 1. Legacy Data Structures & Algorithms

| File | Class / Module | Public Methods / Functions | Time & Space Complexity | Built-ins & Rule 4 Check | Naming / Logic / Doc Mismatches |
|---|---|---|---|---|---|
| `structure/stack.py` | `ParkingOperationStack` | `__init__`, `push`, `pop`, `peek`, `is_empty`, `size`, `display`, `clear`, `get_all` | `push`/`pop`/`peek`/`is_empty`/`size`: O(1); `display`/`get_all`/`clear`: O(n); Space: O(n) | Python `list`; no banned imports | `pop()` prints underflow message to stdout. |
| `structure/queue.py` | `VehicleQueue` | `__init__`, `enqueue`, `dequeue`, `peek`, `is_empty`, `size`, `display`, `get_all`, `remove_by_vehicle`, `clear` | `enqueue`: O(1) amort.; **`dequeue`: O(n)** (`pop(0)`); `remove_by_vehicle`: O(n); Space: O(n) | Python `list`; no banned imports | **Shadows Python stdlib `queue` module** if `structure/` is on `sys.path`. Uses `list.pop(0)` (O(n)) instead of O(1) linked/circular queue. |
| `structure/priority_queue.py` | `PriorityVehicleQueue` | `__init__`, `enqueue`, `dequeue`, `dequeue_item`, `peek`, `peek_item`, `is_empty`, `size`, `display`, `get_all`, `remove_by_vehicle`, `clear` | `enqueue`: O(n) (`list.insert`); `dequeue`/`dequeue_item`: O(n) (`pop(0)`); `peek`: O(1); Space: O(n) | Python `list`, `dict`; no `heapq` | Preserves FIFO tie-breaking within ranks (`1`=Emergency, `2`=VIP, `3`=Standard). |
| `structure/linked_list.py` | `ParkingNode`, `ActiveParkingLinkedList` | `add_record`, `insert_at_beginning`, `display_records`, `search_by_parking_id`, `search_by_vehicle_number`, `search_by_slot_id`, `delete_record`, `get_all_records`, `is_empty`, `count`, `clear` | `insert_at_beginning`/`is_empty`/`clear`: O(1); **`add_record`: O(n)**; **`count`: O(n)**; search/delete: O(n); Space: O(n) | Manual node pointers; `list` only in `get_all_records` | **Doc mismatch:** PDF §11.2 claims O(1) insertion, but `add_record` walks from `head` to tail in O(n) (no `tail` pointer). Unused `deleted_rec` in `delete_record`. |
| `structure/binary_search_tree.py` | `BSTNode`, `BinarySearchTree` | `insert`, `search`, `search_with_path`, `delete`, `inorder`, `preorder`, `postorder`, `display_inorder`, `count`, `clear` | `insert`/`search`/`delete`: O(h) — O(log n) avg, **O(n) worst**; traversals/`count`: O(n); Space: O(n) + O(h) rec | Manual `BSTNode`; `list` for traversal output & path | **Doc mismatch:** `main.py`/`gui.py` insert `#1001..#1010` sequentially (right-skewed O(n) chain, not balanced tree in PDF Fig. 2); `gui.py:1431` wrongly labels worst-case `O(log n)`; `inorder()` falls back to `parking_id` if `record` is falsy. |
| `structure/graph.py` | `ParkingNavigationGraph` | `add_location`, `add_path`, `get_locations`, `get_neighbors`, `display_graph`, `get_bfs_order`, `bfs`, `get_dfs_order`, `dfs`, `dijkstra` | BFS/DFS: O(V + E) time, O(V) space; Dijkstra (linear scan): O(V²) time, O(V) space | **Rule 4 violation:** line 11 imports `from collections import deque` for BFS | PDF §17 claims zero third-party DS dependency while §8 lists `collections (deque)`. New `backend/dsa/` must replace `deque` with manual FIFO queue. |
| `parking/search_sort.py` | Module functions | `linear_search_slot_by_id`, `linear_search_record_by_vehicle`, `linear_search_record_by_id`, `binary_search_record_by_id`, `binary_search_slot_by_id`, `bubble_sort_slots`, `insertion_sort_records_by_duration`, `insertion_sort_records_by_vehicle_no`, `insertion_sort_records_by_id` | Linear Search: Best O(1), Worst O(n), Space O(1); Binary Search: Best O(1), Worst O(log n), Space O(1) (+O(log n) `path`); Bubble Sort: Best O(n) (early exit), Worst O(n²); Insertion Sort: Best O(n), Worst O(n²) | Pure Python `list`/`dict`; no banned imports (`bisect`, etc.) | **Docstring mismatch:** `bubble_sort_slots` and `insertion_sort_records_by_duration` claim `Space Complexity: O(1) in-place`, but copy the input list (`[s.copy() for s in ...]`), making auxiliary space **O(n)**. |
| `parking/parking_functions.py` | Module functions | `display_slots`, `find_slot_by_id`, `add_parking_slot`, `update_parking_slot`, `delete_parking_slot`, `get_available_slots`, `get_occupied_slots`, `find_suitable_slot`, `generate_parking_id`, `calculate_parking_fee`, `allocate_slot`, `release_slot`, `display_parking_ticket`, `display_exit_bill`, `display_all_active_vehicles`, `get_system_summary` | Linear O(n) scans over slot/history lists | `datetime`, unused `math.ceil` (line 16); no banned DS imports | **Logic gaps:** (1) `get_available_slots` line 169 falls back to *any* available slot across zones when category is full instead of queueing; (2) `release_slot` deletes from linked list but **omits `bst.delete(parking_id)`**; (3) auto-reassign ignores vehicle category and skips `action_stack`. |

### 2. Additional Document & Output Mismatches Observed
- **Dijkstra Route Distance (113m vs 120m):** Both PPTX decks and PDF §11.7 / Fig. 2 / Fig. 9 state the shortest path from `Main Entrance Gate` to `Zone D (EV & Priority)` is **120 meters** (`Main Entrance -> Security -> Zone B -> Zone C -> Zone D`). Executing `test_graph.py` actually finds **113 meters** via `Main Entrance Gate (15) -> Security & Ticket Booth (25) -> Zone A (Two-Wheelers) (30) -> Elevator & Stairwell Hub (18) -> Automated Payment Kiosk (25) -> Zone D (EV & Priority)`.
- **Presentations & Institution:** Two PPTX files exist (`Mini_Project_Presentation.pptx` with 12 slides matching PDF §10, and `Smart_Parking_System_Presentation.pptx` with 13 slides). PDF page 1 lists `MIT-ADT UNIVERSITY, PUNE`, whereas PDF ref [6] and Mini PPTX Slide 12 list `Gujarat Technological University`.
- **Minor UI/BST Notes:** `gui.py:111` has `self.root.geometry("1240 exposed" if False else "1280x760")`; PDF Fig. 8 shows a 3-step BST path `1005 -> 1008 -> 1007` while PDF §11.6 shows 4 steps `1005 -> 1008 -> 1006 -> 1007`.

### 3. Zone, Slot, Sample Record & Graph Summary (`legacy/data/sample_data.py`)
- **24 Slots Across 4 Zones (10 occupied, 14 available):**
  - **Zone A (`Two-Wheeler`, Rs. 20.00/hr):** 6 slots (`A-01`–`A-06`; 2 occupied `#1001`, `#1002`; 4 free)
  - **Zone B (`Sedan`, Rs. 40.00/hr):** 8 slots (`B-01`–`B-08`; 4 occupied `#1003`–`#1006`; 4 free)
  - **Zone C (`SUV`, Rs. 60.00/hr):** 6 slots (`C-01`–`C-06`; 2 occupied `#1007`, `#1008`; 4 free)
  - **Zone D (`Electric Vehicle`, Rs. 80.00/hr):** 4 slots (`D-01`–`D-04`; 2 occupied `#1009`, `#1010`; 2 free)
- **Sample Records:**
  - `initial_active_parked`: **10** active sessions (`#1001`–`#1010`, dated `2026-11-18`; includes Priority 2 `#1009` and Priority 1 `#1010` City Emergency Care).
  - `initial_completed_history`: **5** completed records (`#996`–`#1000`; revenue Rs. 80 + 35 + 120 + 160 + 70 = **Rs. 465.00**).
  - `initial_waiting_queue`: **2** FIFO vehicles (`GJ-01-WQ-8811` Sedan, `MH-12-WQ-9922` SUV).
  - `initial_priority_queue`: **2** priority vehicles (Rank 1 `GJ-01-EMS-001` EV; Rank 2 `GJ-01-VIP-0007` Sedan).
- **Facility Navigation Graph (10 nodes, 14 bidirectional weighted edges):**
  - **Nodes:** `Main Entrance Gate` (Entrance), `Security & Ticket Booth` (Kiosk), `Zone A (Two-Wheelers)` (Zone), `Zone B (Sedans & Compact)` (Zone), `Zone C (SUVs & Vans)` (Zone), `Zone D (EV & Priority)` (Zone), `Elevator & Stairwell Hub` (Facility), `Automated Payment Kiosk` (Kiosk), `Exit Gate 1 (North)` (Exit), `Exit Gate 2 (South)` (Exit).
  - **Edges (meters):** Main Entrance–Security (`15`), Security–Zone A (`25`), Security–Zone B (`40`), Zone A–Elevator (`30`), Zone B–Zone C (`35`), Zone B–Elevator (`20`), Zone C–Zone D (`30`), Zone C–Payment Kiosk (`45`), Zone D–Payment Kiosk (`25`), Elevator–Payment Kiosk (`18`), Payment Kiosk–Exit Gate 1 (`35`), Payment Kiosk–Exit Gate 2 (`40`), Zone B–Exit Gate 1 (`55`), Zone C–Exit Gate 2 (`50`).

---

## Step 2 — Final Implementation Plan (Awaiting Approval to Start Phase 1)

### 0. Product Identity & Commercial Branding Policy
- **Independent Commercial Brand:** **PARK HERE** (*Find Your Slot. Book Your Space. Park Smart.*) is an independent commercial smart parking reservation, operator management, and platform administration product.
- **Zero Academic / Institutional Affiliation:** No college, university, faculty, student, roll number, or course branding, logos, or copy will appear anywhere in the website UI, seed/demo data, QR passes, PDF receipts, emails/notifications, API responses, or project documentation (`README.md`, `docs/ARCHITECTURE.md`, `docs/DSA_MAPPING.md`, `PROGRESS.md`).
- **Role of `legacy/`:** Treated strictly as a read-only technical reference for domain workflows (8 operator tabs, priority/FIFO waiting queues, undo stack, BST indexing, graph wayfinding) and pure-Python DSA implementations. All user-facing workflows, copy, and architecture are designed for production commercial use.
- **Core Priorities:** Seamless customer discovery & booking UX, multi-location parking owner operations, strict Super Admin governance & approvals, secure Razorpay payment & refund flows, and scalable PostgreSQL-backed architecture.

### 1. Proposed Folder Structure
```text
d:\Park Here\
├── .env.example | .gitignore | PROGRESS.md | README.md
├── legacy/                     # Untouched original academic project
├── docs/                       # ARCHITECTURE.md, DSA_MAPPING.md
├── postman/                    # park_here.postman_collection.json
├── backend/
│   ├── requirements.txt        # Pinned Django LTS/stable, DRF, simplejwt, spectacular, psycopg, etc.
│   ├── pytest.ini | ruff.toml | manage.py
│   ├── config/                 # Django settings, urls, wsgi/asgi
│   ├── dsa/                    # Pure Python (NO Django imports, NO banned stdlib modules)
│   │   ├── stack.py            # OperationStack (LIFO)
│   │   ├── fifo_queue.py       # VehicleFIFOQueue (linked-node O(1) dequeue; avoids stdlib queue clash)
│   │   ├── priority_queue.py   # PriorityVehicleQueue (manual min-heap / FIFO tie-break)
│   │   ├── linked_list.py      # ActiveParkingLinkedList (tail ptr for O(1) append)
│   │   ├── binary_search_tree.py
│   │   ├── graph.py            # FacilityGraph (BFS via VehicleFIFOQueue, DFS, Dijkstra)
│   │   └── search_sort.py      # Linear Search, Binary Search, Bubble Sort, Insertion Sort
│   ├── apps/
│   │   ├── accounts/           # User (CUSTOMER/OWNER/ADMIN), JWT, Vehicles, Notifications, Reset
│   │   ├── parking/            # Locations, Zones, Slots, Facilities, Graph Nodes/Edges
│   │   ├── bookings/           # Bookings, Sessions, WaitingQueue, OperationAuditLog, Reviews, Complaints, Settings
│   │   ├── payments/           # Razorpay, Refunds, QR Tickets, ReportLab PDF Receipts
│   │   └── analytics/          # Owner/Admin analytics, DSA inspection endpoints, seed_demo_data
│   └── tests/                  # pytest-django unit, integration, concurrency, and DSA cross-check suites
└── frontend/                   # React 19 + strict TS + Vite + Tailwind CSS v4 + React Router + Lucide + Axios + Chart.js + Leaflet + I18nContext (en, gu)
    ├── package.json | vite.config.ts | tsconfig.json | eslint.config.js | .prettierrc | vercel.json
    ├── public/i18n/{en.json,gu.json}
    └── src/{api,components,config,context,hooks,pages}/
```

### 2. PostgreSQL Data Model (`btree_gist` Extension Enabled)
- **Accounts:** `User` (UUID PK, email unique, phone, full_name, role `CUSTOMER | OWNER | ADMIN`, `preferred_language` `en | gu`, Argon2 password), `PasswordResetToken`, `Vehicle` (customer FK, plate, category `TWO_WHEELER | SEDAN | SUV | EV`), `Notification`.
- **Parking:** `ParkingLocation` (owner FK, slug, city, area, address, lat/lng, operating hours, facilities, `approval_status` `PENDING | APPROVED | REJECTED`, `is_published`), `ParkingZone` (location FK, code, name, vehicle_category, `hourly_rate`, EV/priority flags), `ParkingSlot` (zone FK, slot_code, category, `hourly_rate_override`, `is_active`), `FacilityNode`, `FacilityEdge`.
- **Bookings & Operations:**
  - `Booking`: `PENDING_PAYMENT -> CONFIRMED -> CHECKED_IN -> COMPLETED` (side exits: `EXPIRED`, `CANCELLED`, `NO_SHOW`). Protected by PostgreSQL **`ExclusionConstraint`** (`btree_gist`) on `(slot_id, tstzrange(start_time, end_time))` where `status IN ('PENDING_PAYMENT', 'CONFIRMED', 'CHECKED_IN')` inside `transaction.atomic()`.
  - `ParkingSession` (walk-in or booking-linked stays: entry/exit times, duration, billed fee, status `ACTIVE | COMPLETED | UNDONE`).
  - `WaitingQueueEntry` (location FK, vehicle details, `priority_tier` 1/2/3, status `WAITING | ADMITTED | CANCELLED | EXPIRED`, `admitted_slot`).
  - `OperationAuditLog` (LIFO undo stack metadata), `Review`, `Complaint`, `SystemSetting` (hold duration, cancellation refund tiers, no-show grace window).
- **Payments:** `PaymentTransaction` (Razorpay order/payment/signature, amount, currency INR, status `CREATED | PAID | FAILED | REFUNDED | PARTIAL_REFUND`, refund amount).

### 3. API Overview (`/api/v1/`)
- **Auth & Customer:** `/auth/{register,login,refresh,logout,forgot-password,reset-password}/`, `/me/`, `/vehicles/`, `/notifications/`
- **Discovery & Booking:** `/locations/`, `/locations/{slug}/`, `/locations/{slug}/availability/` (ETag + `If-None-Match` 304), `/bookings/` (create/list/detail/cancel), `/bookings/{id}/qr/`, `/bookings/{id}/receipt.pdf`, `/reviews/`, `/complaints/`
- **Payments:** `/payments/razorpay/{order,verify,webhook}/`, `/payments/history/`
- **Owner Portal (scoped to `owner == request.user`):** `/owner/locations/` (CRUD + zones + slots), `/owner/locations/{id}/bookings/`, `/owner/locations/{id}/verify-qr/`, `/owner/locations/{id}/walkin-park/`, `/owner/locations/{id}/sessions/{sid}/checkout/`, `/owner/locations/{id}/undo/`, `/owner/locations/{id}/queue/`, `/owner/locations/{id}/search-sort/`, `/owner/locations/{id}/navigation/`, `/owner/locations/{id}/analytics/`
- **Super Admin (`ADMIN` role):** `/admin/{analytics,users,locations,locations/{id}/approve,locations/{id}/reject,transactions,reviews,complaints,settings}/`
- **Docs:** `/api/schema/`, `/api/docs/`

### 4. Phase Breakdown & Acceptance Checks
| Phase | Scope & Deliverables | Acceptance Checks |
|---|---|---|
| **Phase 1** | Git init & branching, local PostgreSQL 17 (`localhost:5432`, `btree_gist`), Python `3.14.7` `backend/.venv` (Django/DRF/JWT/Argon2/Spectacular/ruff), Node.js `22 LTS` React + TypeScript + Vite + Tailwind CSS + React Router + Lucide + Axios (`ESLint`/`Prettier`/`I18nContext`), auth APIs on port `8000`, frontend on port `4200`, `frontend/vercel.json`, `PROGRESS.md`, `.env.example`, `README.md`. | `pytest` auth & role-permission tests pass; `tsc --noEmit`, `eslint`, `prettier`, `vitest`, and `vite build` pass under Node 22 LTS; `/api/docs/` serves OpenAPI schema. |
| **Phase 2** | PARK HERE commercial design system (Tailwind CSS tokens, transitions, EN/GU `I18nContext`, original PARK HERE branding & assets), Homepage (all required sections), Find Parking search & listing with Leaflet/OSM map, filters, sort, list/map toggle. | Location filter/sort API tests pass; zero non-commercial/academic strings; UI screenshots verified at 360px, 768px, 1280px. |
| **Phase 3** | Parking Details page, zone & slot grid, time-window availability API with ETag polling (15–30s), interactive slot picker & price estimator. | ETag 304 + overlap-blocking API tests pass; responsive UI verified at 3 widths. |
| **Phase 4** | Atomic booking service + DB `ExclusionConstraint`, hold expiry, PARK HERE QR ticket generation, PARK HERE branded ReportLab PDF receipt, Customer Dashboard (bookings, cancel, vehicles, QR, notifications, profile). | Concurrent double-booking test rejects 2nd booking; QR & PDF endpoints verified; UI screenshots verified. |
| **Phase 5** | Owner registration/login + commercial operator portal adapting all 8 legacy operational views (Dashboard, Slots, Walk-in Entry, Exit & Billing, Waiting Queues, Search, Navigation, Reports) + QR verification; unpublished until Admin-approved. | Cross-owner isolation tests return 403/404; UI verified at 360px, 768px, 1280px. |
| **Phase 6** | Super Admin dashboard: platform KPIs, user/owner management, location approve/reject workflow, transactions, reviews, complaints, analytics charts, system settings. | Non-admin requests blocked (403); approval toggles public listing; UI verified at 3 widths. |
| **Phase 7** | Billing, Razorpay Test Mode order + server-side HMAC verification + webhook (credentials in `.env`), cancellation refund policy engine, notifications. | Valid vs tampered Razorpay signature tests, refund tier tests, and notification trigger tests pass. |
| **Phase 8** | Pure Python `backend/dsa/` modules (0 Django imports, 0 banned stdlib modules) wired into owner endpoints & UI: Linked List, BST vs Linear Search, Bubble/Insertion Sort, FIFO & Priority Queues, LIFO Undo, Graph BFS/DFS/Dijkstra. | DSA unit tests + stdlib cross-checks pass; AST/import test enforces zero banned imports; UI verified. |
| **Phase 9** | Full `pytest-django` + React Vitest suite, OpenAPI schema export, Postman collection export, commercial `seed_demo_data` verification (zero academic branding), `docs/ARCHITECTURE.md`, `docs/DSA_MAPPING.md`, linters, optimisation, Vercel Vite readiness. | All backend/frontend tests, `ruff`, `tsc --noEmit`, `eslint`, `prettier`, builds, brand/copy audit, and Postman collection checks pass. |

### 5. Confirmed Environment, Product Decisions & Remaining Prerequisites
1. **Specification Baseline:** Proceed strictly with **Prompt A** as the complete specification, with the approved frontend stack override to **React + TypeScript + Vite + Tailwind CSS + React Router + Lucide React + Axios** (using lightweight `I18nContext` over `public/i18n/{en,gu}.json`). Do not assume `docs/prompts/B..E` exist.
2. **PostgreSQL 17.12 (`localhost:5432`):** Locally installed and verified accepting connections (`psql (PostgreSQL) 17.12`), with `btree_gist 1.7` verified inside `park_here`.
3. **Runtime Versions (Verified):**
   - **Backend:** Use **Python 3.14.7** (`C:\Users\Asus\AppData\Local\Programs\Python\Python314\python.exe`) for `backend/.venv`.
   - **Frontend:** Use **Node.js v22.23.5** + **npm 11.7.0** + **React 19.3.1** + **Vite 8.4.1** + **Tailwind CSS 4.3.5**.
4. **Ports, Vercel & Payments:** Django backend on port `8000` (free), Vite frontend on port `4200` (free), `frontend/vercel.json` configured for Vite SPA routing, and **Razorpay Test Mode only** with credentials stored securely in `.env` (gitignored; `.env.example` committed; deterministic signature verification in `pytest`). **Remaining prerequisite:** Razorpay Test Mode keys in `.env` before Phase 7 testing.
5. **Product & Legacy Governance:** **PARK HERE** is an independent commercial product with consistent **PARK HERE** branding and zero college/university/academic affiliation. `legacy/` remains strictly read-only and untouched as a technical reference.
