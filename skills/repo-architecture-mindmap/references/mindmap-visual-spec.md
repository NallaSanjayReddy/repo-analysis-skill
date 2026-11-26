# Mind Map Visual & Animation Specification (`.png`, `.gif`, `.mp4`)

## 1. Layout & Visual Grammar
- **Canvas:** `1920 × 1080` (16:9 Full HD for MP4/PNG) and `1280 × 720` (for fast-loading looping GIF).
- **Signal-Paper Background:** Warm engineering paper (`#F6F3EC`) with a 24px technical grid (`#E9E5DC`).
- **Central Core Node:** Positioned at the center `(W/2, H/2)` displaying the repository name, total files, total LOC, and primary language stack with a bold Neo-Brutalist drop shadow.
- **Subsystem Branches (Left & Right Hemispheres):** Up to 6 primary subsystem branches arranged radially on the left and right hemispheres, connected to the center hub via smooth **cubic Bézier curves**.
- **Leaf Component Pills:** Each subsystem branch expands into its top child modules/classes with LOC badges and file counts.

## 2. Animation State Machine (`.gif` & `.mp4`)
- **Phase 0 (Core Lock):** Central repository node appears and pulses in hot-orange (`#EA580C`).
- **Phases 1..N (Branch Expansion & Signal Pulse):** Each subsystem branch grows outward along its cubic Bézier curve (`t = 0.0 → 1.0`), a glowing orange signal dot travels from the center hub to the branch card, and the branch card + leaf module pills snap into focus.
- **Final Phase (Full Architecture Hold):** All branches, leaf modules, and telemetry counters remain lit for 2 seconds so viewers can inspect the complete architecture before looping.