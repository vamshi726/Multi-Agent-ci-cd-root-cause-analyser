# CI/CD Test Failure RCA System - FREE Gemini Version

**AI-Powered CI/CD failure analyzer using Google Gemini (100% FREE!)**

## 🎉 What's Different?

This version uses **Google Gemini 1.5 Flash** instead of Azure OpenAI:
- ✅ **100% FREE** - No credit card needed
- ✅ **15 requests/minute** - Perfect for testing
- ✅ **1500 requests/day** - More than enough for hackathons
- ✅ **Same quality** - Gemini 1.5 Flash is excellent for this task

## 🚀 Quick Start

### 1. Get FREE Gemini API Key
Visit: https://makersuite.google.com/app/apikey
- Sign in with Google
- Click "Create API Key"
- Copy the key (starts with `AIza...`)

### 2. Get GitLab Token
https://gitlab.com/-/profile/personal_access_tokens
- Create token with `api` scope
- Get your PROJECT_ID from your GitLab project page

### 3. Setup & Run
```bash
# Install dependencies
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure
cp .env.example .env
nano .env  # Add your GOOGLE_API_KEY, GITLAB_TOKEN, PROJECT_ID

# Run
uvicorn main:app --reload --port 8000
```

### 4. Test
```bash
# Analyze latest failed pipeline
curl -X POST http://localhost:8000/api/analyze-latest

# Check results
curl http://localhost:8000/api/failures
```

## 📖 Full Documentation

See **SETUP_GUIDE.md** for complete step-by-step instructions with screenshots and troubleshooting.

## 🏗️ Architecture

Same as Azure version, but with Gemini:
```
GitLab Logs → FastAPI → LangGraph Agents → Gemini 1.5 Flash → RAG → Results
```

**4 Agents:**
1. Log Parser - Extracts errors
2. Classifier - Categories failures
3. Fix Suggester - RAG-powered fixes
4. Similar Finder - Past occurrences

## 📊 What You Get

- **Category**: Infra | Auth | Dependency | Test | Config | Runner
- **Root Cause**: Clear explanation
- **Suggested Fix**: Specific commands to run
- **Confidence**: 0.0 - 1.0 score
- **Similar Cases**: How many times seen before

## 🎯 Perfect For

- ✅ Local testing
- ✅ Hackathon demos
- ✅ Development
- ✅ Learning LangGraph + LangChain
- ✅ Proof of concept

## 🔄 Switch to Azure Later

Just change 3 agent files to use AzureChatOpenAI instead of ChatGoogleGenerativeAI.
All other code stays the same!

## 📞 Support

- Check **SETUP_GUIDE.md** for troubleshooting
- Run with debug: `LOG_LEVEL=DEBUG uvicorn main:app --reload`
- Test health: `curl http://localhost:8000/health`

---

Built for TechnoHunt 2025 🏆 | FREE Gemini Edition
