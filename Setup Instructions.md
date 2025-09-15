# Quick Setup Guide

## Step 1: Create Python Virtual Environment

1. **Create Virtual Environment** - In the Terminal, run:
    ```bash
    python -m venv .venv
    ```
2. **Provide Permissions** (Windows) - Run:
    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope Process
    ```
3. **Activate the Environment** - Execute:
    ```bash
    .\.venv\Scripts\activate
    ```
4. **Upgrade pip** - Run:
    ```bash
    python -m pip install --upgrade pip
    ```
5. **Install Requirements** - Install the required modules with:
    ```bash
    pip install -r requirements.txt
    ```

## Step 2: Setup Database

1. **Initialize Database** - Run:
    ```bash
    python sql.py
    ```

## Step 3: Setup Cohere API Key

1. **Create Account** - Go to [Cohere](https://cohere.ai/) and create an account.
2. **Get API Key** - Go to the dashboard and copy the API key.
3. **Create .env File** - Create a new file named `.env` in the project root.
4. **Add API Key** - In the `.env` file add:
    ```env
    COHERE_API_KEY=your_actual_api_key_here
    ```

## Step 4: Run the Application

1. **Start Streamlit** - Run:
    ```bash
    streamlit run app.py
    ```
2. **Open Browser** - Go to `http://localhost:8501`

**For detailed instructions, see README.md**