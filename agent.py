import google.generativeai as genai
import pandas as pd
import json
import os

# -----------------------------
# Configure Gemini
# -----------------------------

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("clean_power_dataset.csv")
# Clean and convert date column
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y %H:%M")

# -----------------------------
# Code Generator
# -----------------------------

def generate_python_code(question):

    prompt = f"""
You are an expert data analyst.

Write pandas code to answer the question.

Dataset columns:
{list(df.columns)}

Rules:
1. Use dataframe name df
2. Only use given columns
3. Store final result in variable result
4. Return JSON only

Format:
{{
"python_code": "valid pandas code"
}}

Question:
{question}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    text = text.replace("```json","").replace("```","")

    try:
        data = json.loads(text)
        return data["python_code"]
    except:
        return ""


# -----------------------------
# Debugger
# -----------------------------

def debug_python_code(question, code, error):

    prompt = f"""
The python code produced an error.

Question:
{question}

Code:
{code}

Error:
{error}

Fix the code.

Return JSON:

{{
"python_code":"corrected code"
}}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()
    text = text.replace("```json","").replace("```","")

    try:
        data = json.loads(text)
        return data["python_code"]
    except:
        return code


# -----------------------------
# Execute Code
# -----------------------------

def execute_python(code, question):

    safe_globals = {"df": df}

    try:

        exec(code, safe_globals)

        result = safe_globals.get("result", "No result returned")

        return result

    except Exception as e:

        fixed_code = debug_python_code(question, code, str(e))

        try:

            exec(fixed_code, safe_globals)

            result = safe_globals.get("result", "No result returned")

            return result

        except Exception as e2:

            return f"Execution Error: {str(e2)}"


# -----------------------------
# Reasoning Generator
# -----------------------------

def generate_reasoning(question, result):

    prompt = f"""
You are a power system data analyst.

Explain the result clearly.

Question:
{question}

Result:
{result}

Dataset Columns:
{list(df.columns)}

Explain using steps:

1. Understanding Question
2. Columns Used
3. Data Processing
4. Calculation
5. Insight about power optimization
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------------
# Agent Pipeline
# -----------------------------

def agent_answer(question):

    python_code = generate_python_code(question)

    result = execute_python(python_code, question)

    reasoning = generate_reasoning(question, result)

    return result, reasoning

if __name__ == "__main__":
    print("Agent module loaded")