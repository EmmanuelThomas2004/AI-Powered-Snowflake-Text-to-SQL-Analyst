# AI-Powered Snowflake Text-to-SQL Analyst

An AI-powered Text-to-SQL application that converts natural language questions into Snowflake SQL queries using the Google Gemini API. It validates AI-generated SQL using SQLGlot before executing queries against a Snowflake database.

## Overview

This project simplifies database analysis by allowing users to ask questions in plain English instead of writing SQL manually. The application retrieves database schema information, generates SQL queries using Google Gemini, validates the generated queries, and executes them in Snowflake.

## Key Features

- **Natural Language to SQL:** Converts user questions into Snowflake SQL queries.
- **AI-Powered SQL Generation:** Uses the Google Gemini API to generate queries.
- **SQL Validation:** Uses SQLGlot to parse and validate generated SQL.
- **Schema Awareness:** Retrieves table and column information from Snowflake.
- **Query Execution:** Executes validated SQL queries against Snowflake.
- **Result Display:** Displays query results directly in the terminal.
- **Query Limiting:** Applies a maximum result limit of 100 rows.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini API | Natural language to SQL generation |
| Snowflake | Cloud data warehouse |
| SQLGlot | SQL parsing and validation |
| Snowflake Connector | Database connectivity |
| Requests | Gemini API communication |
| Python Dotenv | Environment variable management |

## Project Workflow

1. User enters a question in natural language.
2. Application retrieves the database schema from Snowflake.
3. Schema information and the question are sent to Google Gemini.
4. Gemini generates a Snowflake SQL query.
5. SQLGlot parses and validates the generated query.
6. Validated SQL is executed in Snowflake.
7. Query results are displayed in the terminal.

## Project Structure

```text
AI-Powered-Snowflake-Text-to-SQL-Analyst/
│
├── app.py
├── README.md
└── demo.png
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/EmmanuelThomas2004/AI-Powered-Snowflake-Text-to-SQL-Analyst.git
cd AI-Powered-Snowflake-Text-to-SQL-Analyst
```

### 2. Install dependencies

```bash
python -m pip install snowflake-connector-python python-dotenv requests sqlglot
```

### 3. Configure environment variables

Create a `.env` file in the project directory:

```env
SNOWFLAKE_PASSWORD=your_snowflake_password
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your credentials.

### 4. Run the application

```bash
python app.py
```

Enter a natural language question when prompted.

## Demo

![AI-Powered Snowflake Text-to-SQL Analyst Demo](demo.png)

## Security Considerations

- API credentials are loaded through environment variables.
- Generated SQL is parsed and validated before execution.
- Query results are limited to a maximum of 100 rows.
- Database permissions should be restricted to approved read-only access. Avoid using administrative roles for AI-generated queries.

## Author

**Emmanuel Thomas**

- GitHub: [EmmanuelThomas2004](https://github.com/EmmanuelThomas2004)
- LinkedIn: [emmanuel-thomas27](https://linkedin.com/in/emmanuel-thomas27)

---

*AI-powered analytics through natural language and Snowflake SQL.*
