# Frontend Implementation Context

This document outlines the architectural decisions, structural setup, and components implemented during the frontend redesign session for CricVision.

## Architecture Overview

The frontend is built as a **Single Page Application (SPA)** using:
- **React 19**
- **Vite** as the build tool and development server
- **Vanilla CSS** with a custom design system (avoiding TailwindCSS to ensure a fully bespoke, premium aesthetic)
- **Recharts** for data visualization
- **Lucide React** for iconography

## Directory Structure & New Files

The following structure was implemented in the `react-app` directory:

```text
frontend/react-app/
├── index.html                   # Main HTML entry point
├── vite.config.js               # Vite bundler configuration
├── package.json                 # Dependencies and npm scripts
└── src/
    ├── main.jsx                 # React root mounting point
    ├── index.css                # Global design system (variables, glassmorphism, animations)
    ├── App.jsx                  # Main orchestrator component (toggles Upload vs Dashboard)
    ├── api.js                   # Axios service for connecting to the backend
    └── components/              # New UI Components
        ├── UploadScreen.jsx     # Drag-and-drop video/image upload UI
        ├── Dashboard.jsx        # Tabbed container for analytical views
        ├── AnalysisResults.jsx  # Per-delivery feed with outcome badges
        ├── StatsDashboard.jsx   # Key metrics grid and AI Match Report
        ├── WagonWheel.jsx       # Recharts Radar chart for scoring zones
        └── PitchMap.jsx         # Recharts Bar charts for delivery length and line
```

## Styling Approach (Vanilla CSS)

Instead of relying on utility classes, the app uses a centralized design system defined in `src/index.css`.
Key features include:
1.  **CSS Variables**: Used for consistent colors, spacing, and transition timings across components.
2.  **Premium Dark Mode**: A radial gradient background (`--bg-dark` to `#1e293b`) for depth.
3.  **Glassmorphism**: The `.glass-panel` utility class provides translucent cards with backdrop blurs and subtle borders.
4.  **Micro-animations**: Included `@keyframes` for smooth fade-ins and interactive hover states on buttons.

## Data Flow

1.  **Upload**: User uploads a file via `UploadScreen.jsx`.
2.  **API Call**: `App.jsx` intercepts the file and calls `analyzeVideo()` or `getDemoData()` from `api.js`.
3.  **State Update**: The returned JSON object (containing `deliveries`, `stats`, and `report`) is saved in the `results` state.
4.  **Rendering**: `App.jsx` conditionally renders the `Dashboard.jsx`, passing the `results` down as props to the 4 sub-views (Stats, Deliveries, Wagon Wheel, Pitch Map).

## Scripts

To run the project locally, run these commands inside `frontend/react-app`:
-   **Install Dependencies**: `npm install`
-   **Run Development Server**: `npm run dev`
-   **Build for Production**: `npm run build`
