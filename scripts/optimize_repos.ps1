<#
.SYNOPSIS
  Batch-updates repository About descriptions, live homepage URLs, and GitHub Topics
  for suyashshukla911-ops using the official GitHub CLI (`gh`).

.EXAMPLE
  .\scripts\optimize_repos.ps1 -DryRun
  .\scripts\optimize_repos.ps1
#>
param(
  [switch]$DryRun
)

$Owner = "suyashshukla911-ops"

$Repos = @(
  @{
    Name = "rakshak_threat_detection"
    Desc = "SentinelAI (Rakshak Core) — Autonomous SOC monitoring, 5-stage attack chain correlation, MITRE ATT&CK mapping, AbuseIPDB enrichment & validated LLM incident reconstruction."
    Homepage = ""
    Topics = @("cybersecurity", "soc", "siem", "mitre-attack", "llm", "fastapi", "react", "typescript", "python", "threat-detection")
  },
  @{
    Name = "grevix_india-candle-ai"
    Desc = "India Candle AI (TrustGraph) — AI-assisted market-intelligence platform for Indian equities with time-series ML, chronological validation, backtesting & trust-aware signals."
    Homepage = "https://grevix-india-candle-ai.onrender.com/"
    Topics = @("fintech", "stock-market", "machine-learning", "time-series", "backtesting", "india", "python", "quantitative-finance")
  },
  @{
    Name = "Autonomous_Hackathon"
    Desc = "Top 40 / 700 solo build (Autonomous Hacks Online Agentic Hackathon) — Multi-agent OCR Document Classifier & Discrepancy Detector with alignment explanations."
    Homepage = ""
    Topics = @("agentic-ai", "ocr", "tesseract", "pdfplumber", "nlp", "hackathon", "python", "multi-agent")
  },
  @{
    Name = "suyash-shukla-portfolio"
    Desc = "Personal Cybersecurity, AI & Embedded Engineering portfolio featuring constellation UI, live web demos (AeroStrike Pinball, ChessMind AI) & case studies."
    Homepage = "https://suyashshukla911-ops.github.io/suyash-shukla-portfolio/"
    Topics = @("portfolio", "github-pages", "cybersecurity", "artificial-intelligence", "javascript", "html-css")
  },
  @{
    Name = "phantom-droid-screen-share"
    Desc = "Real-time paired-device screen-sharing cybersecurity prototype deployed for live interactive demonstrations."
    Homepage = "https://phantom-droid-screen-share.onrender.com"
    Topics = @("cybersecurity", "screen-sharing", "networking", "python", "render")
  },
  @{
    Name = "Vtol_Bserc"
    Desc = "Tail-Sitting e-VTOL UAV Simulation — Python flight dynamics, closed-loop controller, FSM mission manager, wind disturbance modeling & CSV/XFL logging (BSERC internship)."
    Homepage = ""
    Topics = @("aerospace", "evtol", "uav", "simulation", "control-systems", "python", "physics")
  },
  @{
    Name = "AeroStrike_Pinball_v9"
    Desc = "Arcade pinball engine built in Python with Pygbag WebAssembly browser deployment."
    Homepage = "https://suyashshukla911-ops.github.io/suyash-shukla-portfolio/games/aerostrike/build/web/index.html"
    Topics = @("python", "pygame", "pygbag", "webassembly", "game-dev", "pinball")
  },
  @{
    Name = "Chess_AI"
    Desc = "ChessMind AI engine with playable browser build hosted inside my portfolio."
    Homepage = "https://suyashshukla911-ops.github.io/suyash-shukla-portfolio/AI/chessmind/web/index.html"
    Topics = @("chess", "game-ai", "artificial-intelligence", "python")
  },
  @{
    Name = "Ola_Predictive_Maintenance"
    Desc = "Fleet predictive maintenance dashboard connecting vehicle telemetry to ML risk scores, FastAPI backend, SQLite & AI assistant."
    Homepage = ""
    Topics = @("predictive-maintenance", "fastapi", "sqlite", "machine-learning", "python", "iot")
  },
  @{
    Name = "smart-photo-frame"
    Desc = "ESP32 smart digital photo frame with TFT display, SD card, PIR motion sensor, MAX98357A I2S audio & remote web dashboard."
    Homepage = ""
    Topics = @("esp32", "iot", "embedded-systems", "cpp", "arduino", "i2s-audio")
  },
  @{
    Name = "Radhe-Stock-Market-Predictor"
    Desc = "Stock market prediction pipeline with Render deployment blueprint."
    Homepage = ""
    Topics = @("fintech", "stock-prediction", "machine-learning", "python")
  },
  @{
    Name = "Fake-News-Detection-ML"
    Desc = "Fake news NLP classifier using TF-IDF vectorization and Logistic Regression (Elevate Labs internship)."
    Homepage = ""
    Topics = @("nlp", "fake-news-detection", "tfidf", "scikit-learn", "machine-learning", "python")
  },
  @{
    Name = "Churn_Prediction_System"
    Desc = "Customer churn prediction system using XGBoost/SMOTE imbalance handling, Python & Power BI."
    Homepage = ""
    Topics = @("churn-prediction", "xgboost", "smote", "power-bi", "machine-learning", "python")
  },
  @{
    Name = "AI-Sales-Forecasting-Dashboard"
    Desc = "AI-powered time-series sales forecasting dashboard using Python, Prophet & Power BI."
    Homepage = ""
    Topics = @("sales-forecasting", "time-series", "power-bi", "machine-learning", "python")
  },
  @{
    Name = "raejus-brutalist"
    Desc = "Brutalist editorial web interface experiment built with Svelte."
    Homepage = ""
    Topics = @("svelte", "web-design", "brutalism", "frontend")
  },
  @{
    Name = "Ai_Study_planner"
    Desc = "Rule-based and heuristic AI study scheduling web application."
    Homepage = ""
    Topics = @("study-planner", "ai", "javascript", "productivity")
  }
)

if (-not $DryRun -and -not (Get-Command gh -ErrorAction SilentlyContinue)) {
  Write-Error "GitHub CLI (gh) is not installed. Enable the GitHub plugin or run 'winget install GitHub.cli', then run 'gh auth login'."
  exit 1
}

foreach ($repo in $Repos) {
  $full = "$Owner/$($repo.Name)"
  $argsList = @("repo", "edit", $full, "--description", $repo.Desc)
  if ($repo.Homepage -ne "") {
    $argsList += @("--homepage", $repo.Homepage)
  }
  foreach ($topic in $repo.Topics) {
    $argsList += @("--add-topic", $topic)
  }

  if ($DryRun) {
    Write-Host "[DRY-RUN] gh $($argsList -join ' ')" -ForegroundColor Cyan
  } else {
    Write-Host "Updating $full ..." -ForegroundColor Green
    & gh @argsList
    if ($LASTEXITCODE -ne 0) {
      Write-Warning "Failed to update $full (exit $LASTEXITCODE)"
    }
  }
}

Write-Host "`nDone! Remember to manually pin your top 6 repos on https://github.com/$Owner" -ForegroundColor Yellow
