# Text to SQL Generator with Cohere AI

A Streamlit web application that converts natural language questions into SQL queries using Cohere's AI models and executes them on a sample Employee database.

## Prerequisites

- Python 3.8 or higher
- Git (for cloning the repository)

## Step 1: Clone and Setup Project

1. **Clone the Repository**:
    ```bash
    git clone <your-repo-url>
    cd Text-to-SQL
    ```

2. **Create Python Virtual Environment**:
    ```bash
    python -m venv .venv
    ```

3. **Provide Permissions** (Windows only):
    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope Process
    ```

4. **Activate the Virtual Environment**:
    
    **Windows:**
    ```bash
    .\.venv\Scripts\activate
    ```
    
    **Mac/Linux:**
    ```bash
    source .venv/bin/activate
    ```

5. **Upgrade pip**:
    ```bash
    python -m pip install --upgrade pip
    ```

6. **Install Requirements**:
    ```bash
    pip install -r requirements.txt
    ```

## Step 2: Setup Database

1. **Initialize the Employee Database**:
    ```bash
    python sql.py
    ```
    This will create `employee.db` with sample employee data.

## Step 3: Setup Cohere API Key

1. **Create Account** - Go to [Cohere](https://cohere.ai/) and create a free account.

2. **Get API Key**:
   - Login to your Cohere dashboard
   - Navigate to API Keys section
   - Copy your API key

3. **Create .env File** - Create a new file named `.env` in the project root directory.

4. **Add API Key** - In the `.env` file add:
    ```env
    COHERE_API_KEY=your_actual_api_key_here
    ```
    Replace `your_actual_api_key_here` with your actual Cohere API key.

## Step 4: Run the Application

1. **Start the Streamlit App**:
    ```bash
    streamlit run app.py
    ```

2. **Access the App**:
   - The app will automatically open in your default web browser
   - If not, go to `http://localhost:8501`

## Step 5: Using the Application

1. Enter natural language questions about the employee database
2. Examples:
   - "Show all employees in the Engineering department"
   - "How many employees are older than 30?"
   - "List employees with more than 5 years experience"
   - "What is the average age of employees?"

3. The app will:
   - Convert your question to SQL
   - Execute the query on the database
   - Display the results

## Database Schema

The Employee table contains:
- **Name** (VARCHAR(25)): Employee name
- **Age** (INT): Employee age
- **Department** (VARCHAR(25)): Department name
- **Role** (VARCHAR(25)): Job role
- **Experience** (INT): Years of experience

## Sample Data

The database includes 8 sample employees across different departments:
- Engineering, Marketing, HR, Sales, Design, Management

## Troubleshooting

### Common Issues:

1. **Module not found errors**:
   - Make sure virtual environment is activated
   - Run `pip install -r requirements.txt`

2. **API Key errors**:
   - Verify your `.env` file exists and contains the correct API key
   - Ensure no extra spaces or quotes around the API key

3. **Database errors**:
   - Run `python sql.py` to recreate the database
   - Check that `employee.db` exists in the project directory

4. **Port already in use**:
   - Use a different port: `streamlit run app.py --server.port 8502`

## Project Structure

```
Text-to-SQL/
├── app.py              # Main Streamlit application
├── sql.py              # Database initialization script
├── requirements.txt    # Python dependencies
├── employee.db         # SQLite database (created after running sql.py)
├── .env               # Environment variables (you need to create this)
├── README.md          # This file
└── Setup Instructions.md # Original setup file
```

## Features

- Natural language to SQL conversion
- Real-time query execution
- Interactive web interface
- Sample employee database
- Error handling and user feedback

## Technologies Used

- **Streamlit**: Web framework for the UI
- **Cohere AI**: Natural language processing and text generation
- **SQLite**: Database for storing employee data
- **Python**: Backend programming language

## API Usage

This application uses Cohere's Chat API with the `command-r-plus` model. The free tier provides:
- 1000 API calls per month
- Rate limits apply

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.