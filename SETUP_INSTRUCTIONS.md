# Phase 0: Environment Setup - Status & Next Steps

## ✅ Completed

1. **Virtual Environment** — `venv/` created and activated
2. **Dependencies Installed** — All packages from `requirements.txt`:
   - PyTorch 2.10.0
   - Transformers 5.2.0
   - FastAPI + Uvicorn
   - Streamlit
   - Pandas, NumPy, Scikit-learn
   - Earth Engine API, Rasterio, GeoPandas, Folium
   - Prophet (time series forecasting)
   - Jupyter, pytest, black, flake8
3. **Directory Structure** — All required folders created:
   ```
   data/
     ├── raw/          # NASA FIRMS downloaded data
     ├── processed/    # Cleaned and feature-engineered data
     └── outputs/      # Model outputs and predictions
   models/             # Trained model artifacts
   visualizations/     # Charts and plots
   api/logs/           # API logs
   notebooks/          # Jupyter notebooks
   scripts/            # Automation scripts
   ```
4. **Environment Files** — `.env` and `.env.example` created
5. **Setup Scripts**:
   - `scripts/setup_environment.py` — Environment validation
   - `scripts/download_firms_data.py` — NASA FIRMS data downloader

---

## ⚠️ Pending Actions (REQUIRED before Phase 1)

### 1. Register for NASA FIRMS API Key

**Why**: Download 10 years of fire detection data for Guatemala (2014-2024)

**Steps**:
1. Go to: https://firms.modaps.eosdis.nasa.gov/api/map_key/
2. Fill out the registration form (name, email, use case)
3. Check your email for the API key (arrives within minutes)
4. Copy the key

**Expected format**: `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`

---

### 2. Get Hugging Face Token (Optional for MVP)

**Why**: Download pre-trained models from Hugging Face Hub (needed for LLM fine-tuning, not MVP)

**Steps**:
1. Go to: https://huggingface.co/settings/tokens
2. Create account if needed (free)
3. Click "New token"
4. Choose "Read" access
5. Copy the token

**Expected format**: `hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

---

### 3. Update `.env` File

Edit the `.env` file in project root:

```bash
# Open .env in your editor
nano .env
# OR
vim .env
# OR
code .env  # VSCode
```

Replace placeholders:

```bash
MAP_KEY=your_actual_nasa_firms_key_here
HF_TOKEN=your_actual_huggingface_token_here  # Optional for MVP
```

**⚠️ Important**: DO NOT commit `.env` to git (already in `.gitignore`)

---

## 🚀 How to Continue

### Step 1: Verify Setup

```bash
# Activate virtual environment
source venv/bin/activate

# Run setup validation
python scripts/setup_environment.py
```

**Expected output**:
```
✓ Python Version: PASSED
✓ Dependencies: PASSED
✓ Environment File: PASSED
✓ Directory Structure: PASSED
✓ NASA FIRMS API: PASSED

🎉 Environment setup complete!
```

---

### Step 2: Download NASA FIRMS Data

```bash
# Still in activated venv
python scripts/download_firms_data.py
```

**What this does**:
- Downloads VIIRS_SNPP fire detections for Guatemala (2014-2024)
- Covers Guatemala bounding box: 13.74°N to 17.82°N, -92.23°W to -88.23°W
- Downloads in 10-day chunks (FIRMS API limit)
- Saves to `data/raw/firms_VIIRS_SNPP_NRT_guatemala_2014_2024.csv`
- **Expected size**: ~300,000 fire detections (~50-80 MB CSV)
- **Duration**: ~10-15 minutes (depends on network + FIRMS server)

---

### Step 3: Begin Phase 1 — Data Processing

Once data is downloaded:

```bash
# Next scripts will be created in Phase 1
python scripts/process_data.py      # Clean + feature engineering
python scripts/eda_analysis.py      # Exploratory data analysis
python scripts/train_model.py       # Random Forest training
```

---

## 📊 Current Project Status

| Phase | Status | Completion |
|-------|--------|------------|
| **Phase 0: Environment Setup** | ✅ Complete | 100% (pending API keys) |
| **Phase 1: Data Acquisition** | ⏸️ Blocked | 0% (waiting for NASA key) |
| **Phase 2: Data Processing** | 🔜 Not Started | 0% |
| **Phase 3: Model Training** | 🔜 Not Started | 0% |
| **Phase 4: API Development** | 🔜 Not Started | 0% |
| **Phase 5: Dashboard** | 🔜 Not Started | 0% |
| **Phase 6: Testing** | 🔜 Not Started | 0% |
| **Phase 7: Documentation** | 🔜 Not Started | 0% |

---

## 🆘 Troubleshooting

### "ModuleNotFoundError" when running scripts

**Solution**:
```bash
# Make sure venv is activated (you should see (venv) in prompt)
source venv/bin/activate

# If still failing, reinstall dependencies
pip install -r requirements.txt
```

---

### "NASA FIRMS API error: HTTP 401"

**Solution**: Your MAP_KEY is invalid or not configured
1. Check `.env` file has correct key (no spaces, no quotes)
2. Try the key in browser: `https://firms.modaps.eosdis.nasa.gov/api/area/csv/YOUR_KEY_HERE/VIIRS_SNPP_NRT/world/1/-92,-90,13,15`
3. If still failing, request a new key

---

### Download script times out or fails

**Solution**:
1. Check internet connection
2. FIRMS servers might be overloaded — try again later
3. Reduce date range in `download_firms_data.py` (edit `start_date` / `end_date`)

---

## 📞 Need Help?

- NASA FIRMS Support: https://firms.modaps.eosdis.nasa.gov/faq/
- Hugging Face Docs: https://huggingface.co/docs
- Project README: `README.md`

---

## 🎯 Quick Start (After Keys Configured)

```bash
# One-liner to verify + download
source venv/bin/activate && \
python scripts/setup_environment.py && \
python scripts/download_firms_data.py
```

✅ **You're ready for Phase 1 once this completes successfully!**
