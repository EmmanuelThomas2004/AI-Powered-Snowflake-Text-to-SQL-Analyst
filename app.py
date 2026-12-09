import os
import snowflake.connector
from dotenv import load_dotenv
import requests
import json
import time
import re
import sqlglot
from sqlglot import exp
load_dotenv()
ALLOWED_TABLES = {
    "CUSTOMERS",
    "ORDERS"
}

# 2. Allowed database columns
ALLOWED_COLUMNS = {
    "CUSTOMER_ID",
    "CUSTOMER_NAME",
    "ORDER_ID",
    "ORDER_DATE",
    "STATUS",
    "PAYMENT_METHOD",
    "CITY",
    "STATE",
    "AMOUNT",
    "CREATED_AT"
}

# 3. Allowed SQL functions
ALLOWED_FUNCTIONS = {
    "SUM",
    "COUNT",
    "AVG",
    "MAX",
    "MIN",
    "ROUND",
    "ROW_NUMBER",
    "RANK",
    "DENSE_RANK",
    "PERCENT_RANK",
    "CUME_DIST",
    "NTILE",
    "LAG",
    "LEAD",
    "FIRST_VALUE",
    "LAST_VALUE",
    "NTH_VALUE",
    "MEDIAN",
    "STDDEV",
    "VARIANCE",
    "COUNT_IF",
    "COALESCE",
    "NULLIF",
    "NVL",
    "IFF",
    "ABS",
    "CEIL",
    "FLOOR",
    "LOWER",
    "UPPER",
    "TRIM",
    "DATE_TRUNC",
    "DATEDIFF",
    "DATEADD",
    "TO_DATE",
    "TO_TIMESTAMP",
    "LISTAGG"
}

# 4. Maximum returned rows
MAX_ROWS = 100
def validate_sql(answer):
    if not answer  or not answer.strip():
        raise ValueError("Query is empty")
    sql = answer.replace("```sql","").replace("```","")
    if not sql:
        raise ValueError("Sql is empty")
    try:
        parsed_querys = sqlglot.parse(sql,read= "snowflake")
    except sqlglot.ParseError as e:
        raise ValueError(f"syntax error {e}")
    if len(parsed_querys) != 1:
        raise ValueError("only one statement allowed")
    parsed_query = parsed_querys[0]
    if not isinstance(parsed_query,(exp.Select,exp.Union)):
        raise ValueError("Only select and union statements are allowed")
    cte_names = { cte.alias_or_name.upper()
        for cte in parsed_query.find_all(exp.CTE)}
    tables =  parsed_query.find_all(exp.Table)
    for table in tables:
             table_name = table.name.upper()
             if  table_name in cte_names:
               continue
             if table_name not in ALLOWED_TABLES:
                raise ValueError("Table not found")
    Alias_name = {alias.alias.upper()
        for alias in parsed_query.find_all(exp.Alias)
        if alias.alias}
    for column in parsed_query.find_all(exp.Column):
        column_name = column.name.upper()
        if column_name in Alias_name:
            continue
        if column_name == "*":
            continue
        if  column_name  not in ALLOWED_COLUMNS:
            raise ValueError("Columns are invalid")
    for function in parsed_query.find_all(exp.Func):
        if isinstance(function,exp.Anonymous):
            function_name =function.name.upper()
        else:
            function_name = function.sql_name().upper()
        if function_name not in ALLOWED_FUNCTIONS:
            raise ValueError("Invalid Function")
    limit_clause = parsed_query.args.get("limit")
    if limit_clause is None:
        parsed_query = parsed_query.limit(MAX_ROWS)
    else:
        limit_exp = limit_clause.args.get("expression")
        if not isinstance(limit_exp,exp.Literal):
          raise ValueError("Only digits are allowed")
        limit_range = str(limit_exp.this)
        if not limit_range.isdigit():
            raise ValueError("Only Digits are allowed")
        if int(limit_range) >  MAX_ROWS:
            parsed_query = parsed_query.limit(MAX_ROWS)
    return parsed_query.sql(dialect="snowflake")
conn = snowflake.connector.connect( account="ACXDFWP-ZB63901",
    user="EMMANUELTHOMAS",
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse="COMPUTE_WH",
    role="ACCOUNTADMIN",
    database="AI_DATA_ANALYST_DB",
    schema="SALES")
cursor = conn.cursor()
cursor.execute("""
SELECT column_name,table_name,data_type from AI_DATA_ANALYST_DB.INFORMATION_SCHEMA.COLUMNS
 WHERE TABLE_SCHEMA = 'SALES'  ORDER BY table_name,ORDINAL_POSITION
 """)
query = cursor.fetchall()
api_key  = os.getenv("GEMINI_API_KEY")
if  not api_key:
    raise ValueError("No api key loaded")
else:
    print("API KEY LOADED")
user = input("Enter the question")
url = "https://generativelanguage.googleapis.com/v1beta/interactions"
prompt =  f""" You are a snowflake sqlquery genrator
 schema : {query},usersinput : {user}
 instructions:
 Genrate valid sql
 dont gave explanations
 use only avilable informations
 genrate valid sql query """
headers = {'Content-Type' : "application/json",
'x-goog-api-key' : api_key}
payload = {'model': "gemini-3.5-flash-lite",'input' : prompt}
for attempt in range(4):
    try:
        response = requests.post(url,headers=headers,json=payload,timeout = 17)
        response.raise_for_status()
        print("Connection Sucessfull")
        data = response.json()
        generated_sql = data["steps"][-1]["content"][0]["text"]
        print(generated_sql)
        answer = validate_sql(generated_sql)
        print(answer)
        break
    except requests.exceptions.RequestException as e:
        print(" request failed",e)
        if e.response is not None:
            print("Server information",e.response.text)
        if attempt < 3:
            waittime = 5 * (1+ attempt)
            time.sleep(waittime)
cursor.execute(answer)
result = cursor.fetchall()
for row in result:
    print(row)
if not result:
    print("Query excution failed")
print(result)
cursor.close()
conn.close()



         


            
        


    
