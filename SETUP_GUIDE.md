# 🚀 CI/CD RCA System - Local Testing with FREE Gemini

Complete step-by-step guide to run the system locally using Google Gemini (100% FREE!)

---

## 📋 Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- A GitLab account with a project
- A Google account (for free Gemini API)

---

## 🎯 STEP 1: Get Google Gemini API Key (FREE!)

### 1.1 Visit Google AI Studio
Go to: https://makersuite.google.com/app/apikey

Or: https://aistudio.google.com/app/apikey

### 1.2 Sign in with Google Account

### 1.3 Click "Create API Key"
- Select "Create API key in new project" (or use existing)
- Copy the API key (starts with `AIza...`)

**⚠️ Important**: This is a FREE API key with generous limits:
- 15 requests per minute
- 1500 requests per day
- Perfect for testing and hackathons!

---

## 🔑 STEP 2: Get GitLab Personal Access Token

### 2.1 Log into GitLab
Go to: https://gitlab.com

### 2.2 Create Personal Access Token
1. Click your profile picture (top right)
2. Go to **Settings** → **Access Tokens**
3. Or directly: https://gitlab.com/-/profile/personal_access_tokens

### 2.3 Create Token
- **Name**: `CI-RCA-Testing`
- **Expiration**: 30 days
- **Scopes**: Check `api` (full API access)
- Click **Create personal access token**
- **⚠️ COPY THE TOKEN NOW** (it won't be shown again)

### 2.4 Get Your Project ID
1. Go to your GitLab project
2. Look at the project page (below the project name)
3. You'll see: `Project ID: 12345678`
4. Copy this number

---

## 💻 STEP 3: Setup the Project

### 3.1 Open Terminal/Command Prompt

### 3.2 Navigate to the project folder
```bash
cd ci_rca_gemini
```

### 3.3 Create Python virtual environment
```bash
# On Linux/Mac:
python3 -m venv venv
source venv/bin/activate

# On Windows:
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt now.

### 3.4 Install dependencies
```bash
pip install -r requirements.txt
```

This will take 2-3 minutes. It installs:
- FastAPI (web framework)
- LangChain + LangGraph (AI agents)
- Google Gemini integration
- SQLite database
- Other utilities

**Expected output:**
```
Successfully installed fastapi-0.115.0 langchain-0.3.7 ...
```

---

## ⚙️ STEP 4: Configure Environment

### 4.1 Create .env file
```bash
# On Linux/Mac:
cp .env.example .env

# On Windows:
copy .env.example .env
```

### 4.2 Edit .env file
Open `.env` in any text editor (VS Code, Notepad, nano, vim)

```bash
# Using nano (Linux/Mac):
nano .env

# Using notepad (Windows):
notepad .env

# Using VS Code:
code .env
```

### 4.3 Fill in your credentials

Replace the placeholder values:

```env
# GitLab Configuration
GITLAB_TOKEN=glpat-xxxxxxxxxxxxxxxxxxx  # ← Your GitLab token from Step 2
PROJECT_ID=12345678                      # ← Your GitLab project ID from Step 2
GITLAB_URL=https://gitlab.com

# Google Gemini (FREE)
GOOGLE_API_KEY=AIzaSyxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx  # ← Your Gemini key from Step 1
GEMINI_MODEL=gemini-1.5-flash

# Database
DATABASE_URL=sqlite+aiosqlite:///./ci_rca.db

# App Settings
LOG_LEVEL=INFO
```

**Save and close** the file.

---

## 🚀 STEP 5: Run the Backend

### 5.1 Make sure virtual environment is activated
You should see `(venv)` in your prompt. If not:
```bash
# Linux/Mac:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 5.2 Start the FastAPI server
```bash
uvicorn main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
✅ Database initialized
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

**✅ Success!** Your backend is now running.

### 5.3 Open API Documentation
Open your browser and go to:
```
http://localhost:8000/docs
```

You should see the **FastAPI Swagger UI** with all API endpoints.

---

## 🧪 STEP 6: Test the System

Keep the backend running. Open a **NEW terminal** for testing.

### Test 1: Health Check
```bash
curl http://localhost:8000/health
```

**Expected:**
```json
{"status":"healthy","service":"CI RCA System"}
```

### Test 2: Get Latest Pipeline
```bash
curl http://localhost:8000/api/latest-pipeline
```

**Expected:**
```json
{
  "pipeline_id": "123456",
  "status": "failed",
  "ref": "main",
  "web_url": "https://gitlab.com/..."
}
```

### Test 3: Get Pipeline Logs
```bash
curl http://localhost:8000/api/latest-pipeline-logs
```

**Expected:**
```json
{
  "pipeline_id": "123456",
  "pipeline_status": "failed",
  "jobs": [
    {
      "job_id": 789,
      "job_name": "build",
      "job_status": "failed",
      "logs": "... actual log content ..."
    }
  ]
}
```

### Test 4: Analyze Failed Jobs (THE BIG TEST!)
```bash
curl -X POST http://localhost:8000/api/analyze-latest
```

**What happens:**
1. Backend fetches latest pipeline
2. Finds all failed jobs
3. Queues RCA analysis for each
4. Returns immediately with job IDs

**Expected:**
```json
{
  "pipeline_id": "123456",
  "failures_queued": 2,
  "results": [
    {
      "failure_id": "abc-123-def",
      "job_name": "terraform_validate",
      "status": "processing"
    }
  ]
}
```

**Watch the backend terminal** - you'll see the agents working:
```
============================================================
Starting RCA Analysis Pipeline
============================================================

[Agent 1: Log Parser] Starting...
[Agent 1] Error Type: TerraformFormatError
[Agent 1] Keywords: ['terraform', 'fmt', 'diff']

[Agent 2: Classifier] Starting...
[Agent 2] Category: Misconfiguration (87%)
[Agent 2] Reasoning: Terraform formatting issue

[Agent 3: Fix Suggester] Starting...
[Agent 3] Found 1 similar cases
[Agent 3] Fix confidence: 85%
[Agent 3] Suggested: Run terraform fmt -recursive in project root...

[Agent 4: Similar Finder] Starting...
[Agent 4] Found 1 similar cases
[Agent 4] Total occurrences: 14

============================================================
RCA Complete in 4200ms
============================================================
```

### Test 5: Check Results
Wait 10-15 seconds, then:

```bash
curl http://localhost:8000/api/failures
```

**Expected:**
```json
[
  {
    "id": 1,
    "failure_id": "abc-123-def",
    "job_name": "terraform_validate",
    "error_type": "TerraformFormatError",
    "failure_category": "Misconfiguration",
    "root_cause": "Terraform files contain formatting differences",
    "suggested_fix": "Run terraform fmt -recursive...",
    "confidence": 0.85,
    "similar_cases": ["TerraformFormatError"],
    "seen_count": 14,
    "processing_time_ms": 4200
  }
]
```

### Test 6: Get Specific Failure Detail
```bash
# Replace {failure_id} with actual ID from previous response
curl http://localhost:8000/api/failures/abc-123-def
```

### Test 7: Get Metrics
```bash
curl http://localhost:8000/api/metrics/summary
```

**Expected:**
```json
{
  "total_failures": 2,
  "avg_processing_time_ms": 4500.0,
  "category_breakdown": {
    "Misconfiguration": 1,
    "Test": 1
  }
}
```

---

## 🎨 STEP 7: (Optional) Manual Testing with Custom Log

If you want to test with a specific log:

```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "pipeline_id": "test-123",
    "project_name": "my-project",
    "job_name": "test_job",
    "stage": "test",
    "job_status": "failed",
    "raw_log": "Error: terraform fmt check failed\nFiles not formatted:\n  main.tf\n  variables.tf\nRun terraform fmt to fix"
  }'
```

---

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'langchain'"
**Solution:**
```bash
# Make sure venv is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Error: "Invalid GitLab token"
**Solution:**
1. Check `.env` file has correct `GITLAB_TOKEN`
2. Token should start with `glpat-`
3. Make sure token has `api` scope
4. Test manually:
```bash
curl -H "PRIVATE-TOKEN: your_token" \
  https://gitlab.com/api/v4/projects/your_project_id
```

### Error: "Invalid Google API key"
**Solution:**
1. Check `.env` file has correct `GOOGLE_API_KEY`
2. Key should start with `AIza`
3. Make sure API is enabled at: https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com

### Error: "Rate limit exceeded" from Gemini
**Solution:**
- Free tier: 15 requests/minute
- Wait 1 minute and try again
- Or reduce concurrent analyses

### Backend won't start - "Address already in use"
**Solution:**
```bash
# Kill process on port 8000
# Linux/Mac:
lsof -ti:8000 | xargs kill -9

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Then restart
uvicorn main:app --reload --port 8000
```

### No logs showing in terminal
**Solution:**
```bash
# Run with debug logging
LOG_LEVEL=DEBUG uvicorn main:app --reload --port 8000
```

---

## 📊 Understanding the Output

### Agent Flow:
```
1. Log Parser → Extracts error from logs
2. Classifier → Categories: Infra|Auth|Dependency|Test|Config|Runner
3. Fix Suggester → Uses RAG to find similar fixes
4. Similar Finder → Counts how many times seen before
```

### Confidence Score:
- **0.8-1.0** (80-100%): High confidence - exact match in knowledge base
- **0.6-0.8** (60-80%): Medium - similar pattern found
- **0.3-0.6** (30-60%): Low - generic suggestion

### Processing Time:
- **Target**: <10 seconds per failure
- **Typical**: 4-8 seconds (depends on log size)
- **Gemini Free Tier**: May be slower than Azure OpenAI but still fast enough

---

## 🎯 What's Next?

### Add More Failure Patterns
Edit `rag/knowledge_base.py` and add your patterns:
```python
KNOWLEDGE_BASE.append({
    "error_type": "MyCustomError",
    "category": "Misconfiguration",
    "description": "Description of the error",
    "fix": "How to fix it",
    "commands": ["command 1", "command 2"],
    "seen_count": 0
})
```

### Connect Your Own Project
Update `PROJECT_ID` in `.env` to your GitLab project.

### Demo Ready!
You now have a working CI/CD RCA system running locally with **FREE** Gemini.

---

## 🏆 For TechnoHunt Demo

### Demo Script (5 min):

1. **Show the problem** (1 min)
   - Show raw GitLab logs in browser (800+ lines)
   - "Developers waste 45 minutes per failure"

2. **Run analysis** (1 min)
   ```bash
   curl -X POST http://localhost:8000/api/analyze-latest
   ```
   - Show terminal with agent logs

3. **Show results** (2 min)
   ```bash
   curl http://localhost:8000/api/failures
   ```
   - Point out: category, confidence, fix commands, seen_count

4. **Show metrics** (1 min)
   ```bash
   curl http://localhost:8000/api/metrics/summary
   ```
   - "45 minutes → 6 minutes = 87% time saved"

---

## 📞 Need Help?

Check logs:
```bash
# Backend logs are in terminal
# Add more logging:
LOG_LEVEL=DEBUG uvicorn main:app --reload
```

Verify setup:
```bash
# Python version
python --version  # Should be 3.9+

# Pip packages
pip list | grep langchain

# Environment variables
cat .env
```

---

**You're all set! 🎉**

The system is running locally with FREE Gemini API.
Perfect for testing, development, and hackathon demos!
