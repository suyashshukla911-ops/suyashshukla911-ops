# GitHub Profile Optimization Playbook — `@suyashshukla911-ops`

This guide completes the **profile-level** and **repository-level** optimizations that live outside `README.md` (which recruiters and GitHub search weigh heavily).

---

## 1. GitHub Profile Sidebar Settings (Copy-Paste)

Go to **https://github.com/settings/profile** and update:

- **Profile Picture:** Replace the default identicon with your portrait from `suyash-shukla-portfolio/media/images/profile.webp` (export/crop to square PNG/JPG).
- **Name:** `Suyash Shukla`
- **Bio** *(155 / 160 chars)*:
  ```text
  M.Sc. AI & Cybersecurity @ SJU · Cyber HEX Tech Lead · IEEE RAS · Building autonomous SOC, FinTech AI & embedded systems · Top 40/700 Autonomous Hacks
  ```
- **Location:** `Bengaluru, India`
- **Company:** `Thaejus Aerodyne`
- **Website:** `https://suyashshukla911-ops.github.io/suyash-shukla-portfolio/`
- **Social Accounts:**
  - LinkedIn: `https://www.linkedin.com/in/suyash-shukla-765245333/`
  - Credly: `https://www.credly.com/users/suyash-shukla.bd916d29`
  - Unstop: `https://unstop.com/u/suyasshu6615`
  - Public Email: `suyash.shukla911@gmail.com` *(optional — already linked in README)*
- **Status Message:** 🎯 `Open to Cybersecurity & AI Internships`

---

## 2. Exact 6 Pinned Repositories (Priority Order)

Click **Customize your pins** on your profile page and replace the auto-selected practice repos with these 6 high-signal builds:

1. `rakshak_threat_detection` — Autonomous SOC + MITRE ATT&CK + Validated LLM
2. `grevix_india-candle-ai` — Live Render FinTech AI platform
3. `Autonomous_Hackathon` — Top 40 / 700 Agentic Hackathon solo build
4. `suyash-shukla-portfolio` — Live GitHub Pages portfolio + embedded games/AI
5. `phantom-droid-screen-share` — Live Render cybersecurity paired-device prototype
6. `Vtol_Bserc` — Aerospace Python e-VTOL flight dynamics & control simulator

*(Run `scripts/optimize_repos.ps1` after installing/authenticating `gh` to apply all About descriptions, Topics, and Homepage URLs automatically!)*

---

## 3. Repository Cleanup & Signal-to-Noise Strategy

Your account currently has **42 public repositories**, including several internship task repos with no descriptions, topics, or licenses. Apply this 3-tier cleanup:

### Tier A — Flagship Showcase (Keep Public, Add License + Topics + About + Demo GIF)
| Repository | Action Needed |
|---|---|
| `rakshak_threat_detection` | Add topics, About description, MIT `LICENSE`, screenshots/architecture diagram |
| `grevix_india-candle-ai` | Add live URL (`https://grevix-india-candle-ai.onrender.com/`) to About, topics, MIT `LICENSE` |
| `Autonomous_Hackathon` | Add About description (`Top 40/700`), topics, MIT `LICENSE` |
| `suyash-shukla-portfolio` | Add live URL (`https://suyashshukla911-ops.github.io/suyash-shukla-portfolio/`), write a concise `README.md` with screenshot, add topics |
| `phantom-droid-screen-share` | Add live URL (`https://phantom-droid-screen-share.onrender.com`), topics, About description |
| `Vtol_Bserc` | Add About description, topics, flight plot screenshot, MIT `LICENSE` |
| `Chess_AI` | **Currently has no README/About** — add README linking to live web build + topics |
| `AeroStrike_Pinball_v9` | Add live Pygbag link in About + gameplay GIF in README |

### Tier B — Strong Supporting Projects (Polish Descriptions & Topics)
- `Ola_Predictive_Maintenance`, `smart-photo-frame`, `Radhe-Stock-Market-Predictor`, `Fake-News-Detection-ML`, `Churn_Prediction_System`, `AI-Sales-Forecasting-Dashboard`, `raejus-brutalist`, `Ai_Study_planner`, `college-web-scrapper`.

### Tier C — Practice / Duplicate Cleanup (Reduce Noise)
- Consider consolidating or archiving/setting private on duplicate or single-exercise repos (only keep private what you don't want recruiters scrolling past):
  - `ElevateLabs_Task1_DataPreprocessing`, `ElevateLabs_Task2_EDA`, `Task_3_Linear_Regression`, `ElevateLabs_Task4_LogisticRegression`, `task5_decision_tree_random_forest`, `knn_classification`, `Support-Vector-Machines-SVM-`, `task8_kmeans_clustering` → **Tip:** Move them into a single monorepo `ml-foundations-labs` or archive them with clear descriptions.
  - Check `india-candle-ai-aftercode` vs `grevix_india-candle-ai` and `Stock_Predictor` vs `Radhe-Stock-Market-Predictor` — mark older snapshots as **Archived** so visitors immediately land on the flagship version.
  - Inspect empty/no-language repos (`cyber_labs`, `ISL_Project`, `Messenger_AI`) — either add code/README or set private.

---

## 4. Publishing & Enabling Automated Workflows

1. **Create the special profile repository:** `suyashshukla911-ops/suyashshukla911-ops` (Public, **do not** initialize with a README/license).
2. **Push this directory to `main`:**
   ```powershell
   cd "C:\Users\Suyash Shukla\.gemini\antigravity\scratch\suyashshukla911-ops"
   git init -b main
   git add .
   git commit -m "feat: launch redesigned animated GitHub profile README"
   git remote add origin https://github.com/suyashshukla911-ops/suyashshukla911-ops.git
   git push -u origin main
   ```
3. **Enable GitHub Actions Write Permissions:**
   Go to `https://github.com/suyashshukla911-ops/suyashshukla911-ops/settings/actions` → **Workflow permissions** → select **Read and write permissions** → **Save**.
4. **Trigger all 3 workflows once** from the **Actions** tab (they also run automatically every night):
   - `Update Profile Telemetry Cards` → replaces the seeded SVGs in `assets/generated/` with 100% live GitHub GraphQL stats, byte-weighted languages, and exact 365-day contribution matrix.
   - `Generate Contribution Snake` → creates the `output` branch with custom obsidian-cyan & parchment-teal snake animations.
   - `GitHub Profile 3D Contrib` → generates `profile-3d-contrib/profile-night.svg` and `profile-day.svg`.

---

## 5. Why This Design Avoids Common Broken-Profile Traps

- **Zero public `github-readme-stats.vercel.app` dependency** (no rate-limit 503 cards).
- **Zero `<foreignObject>` or external font hotlinks** (100% Camo-safe pure SVG across Chrome, Safari, Firefox, Mobile).
- **Zero `techstack-generator.vercel.app` or third-party GIF hotlinks** (zero `ERR_BLOCKED_BY_ORB` failures).
- **True `<picture>` Dark + Light Theme Switching** on every single SVG (obsidian cyan/violet in Dark Mode, warm parchment teal/violet in Light Mode — matching your portfolio website).
- **No external personal access tokens required** — all 3 Actions run safely with built-in `GITHUB_TOKEN`.
