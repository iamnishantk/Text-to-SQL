from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3

import cohere

co = cohere.Client(api_key=os.getenv("COHERE_API_KEY"))

def get_cohere_response(question, prompt):
    response = co.chat(
        model='command-r-plus',
        message=f"{prompt[0]}\n\nQuestion: {question}",
        max_tokens=300,
        temperature=0.1
    )
    return response.text.strip()

def read_sql_query(sql, db):
    conn=sqlite3.connect(db)
    cursor=conn.cursor()
    cursor.execute(sql)
    rows=cursor.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows

prompt = [
    """
you are an expert in converting natural language to SQL queries.
The SQL database has a table named Employee with the following columns:
Name (VARCHAR(25)), Age (INT), Department (VARCHAR(25)), Role (VARCHAR(25)), Experience (INT).
Given a question, generate the corresponding SQL query.
Only generate the SQL query without any additional text.
Here are some examples:
Question: List all employees in the Engineering department.
Answer: SELECT * FROM Employee WHERE Department = 'Engineering';
Question: How many employees are older than 30?
Answer: SELECT COUNT(*) FROM Employee WHERE Age > 30;
also the sql code should not have ``` in beginning or end and sql word in output
"""
]

st.set_page_config(page_title="Text to SQL using Cohere", page_icon=":guardsman:", layout="wide")
st.header("Text to SQL using Cohere :guardsman:")
question = st.text_area("Enter your question here", key="input")

submit = st.button("Ask the question")


if submit:
    if question:
        with st.spinner("Generating SQL query..."):
            sql_query = get_cohere_response(question, prompt)
            print("Generated SQL Query:", sql_query)
            # st.code(sql_query, language="sql")
            with st.spinner("Executing SQL query..."):
                result = read_sql_query(sql_query, 'employee.db')
                # st.write("Query Result:")
                # st.write(result)
                st.subheader("Query Result:")
                for row in result:
                    st.header(row)
    else:
        st.error("Please enter a question.")