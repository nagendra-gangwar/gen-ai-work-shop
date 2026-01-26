# Gemini API Key Setup Guide

This guide walks you through generating an API key for Google Gemini API.

## Prerequisites

- Google account
- Access to Google AI Studio or Google Cloud Console

## Method 1: Using Google AI Studio (Recommended - Easiest)

### Step 1: Visit Google AI Studio

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account

### Step 2: Create API Key

1. Click on **"Get API Key"** button (usually in the top right corner)
2. If prompted, select or create a Google Cloud project
   - You can use an existing project or create a new one
   - Project name doesn't matter for API key generation
3. Click **"Create API Key"** in new project (or select existing project)
4. Your API key will be displayed

### Step 3: Copy and Save Your API Key

1. **IMPORTANT**: Copy the API key immediately - it won't be shown again
2. Save it securely (password manager, environment variable, etc.)
3. Click **"Done"**

### Step 4: Set Up API Key in Your Environment

**Option A: Environment Variable (Recommended)**

```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Option B: Add to `.env` file**

Create a `.env` file in your project:
```
GEMINI_API_KEY=your-api-key-here
```
