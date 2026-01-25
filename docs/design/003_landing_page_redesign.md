# 003. Landing Page Redesign: "Corporate Futurism"

**Date**: 2026-01-23
**Source**: `~/.gemini/antigravity/skills/frontend-design`
**Goal**: Move from "Simplified" to "Production-Grade High-Tech".

## 1. Aesthetic Direction: "Global Financial Hub"
*   **Philosophy**: "Center of the World." Professional, Commanding, Centralized.
*   **Palette**:
    *   **Midnight Blue**: `#0F172A` (Background Depth)
    *   **Platinum**: `#E2E8F0` (Text)
    *   **Gold**: `#FFD700` (Accents)

## 2. Layout Strategy (Revised)
The user requested **Centered Text** to correct visibility issues.

### A. The Hero Section (Centered High-Impact)
*   **Background**: Full-screen "Modern City Hub" cross-section.
*   **Overlay**: Heavy radial gradient (Black -> Transparent) to ensure text legibility in the center.
*   **Content**:
    *   **Centered Headline**: "ILLUMINATE THE DARK DATA."
    *   **Centered Subtext**: "The Autonomous Mining Agent for the Modern Enterprise."
    *   **Centered CTA**: "Initialize Console".
*   **Effect**: Glassmorphism container for the text block to separate it from the busy skyline.

### B. The Feature Ticker
Retain the infinite ticker at the bottom as verified.

## 3. Implementation Details
*   **Tailwind**: Use `backdrop-blur-xl`, `mix-blend-overlay` for rich texture.
*   **Motion**: `framer-motion` for staggering the entry of the "Live Stats" cards.
*   **Fonts**: Load `Rajdhani` and `Sora` via `next/font/google`.

## 4. Why this isn't "Generic"
*   We avoid the standard "SaaS Gradient Blob".
*   We use specific, sharp geometry (Hexagons, Grid Lines).
*   We treat the UI as a HUD (Head-Up Display), not a brochure.
