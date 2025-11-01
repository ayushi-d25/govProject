
# from fastapi import FastAPI, Request, Form
# from fastapi.responses import HTMLResponse, RedirectResponse
# from fastapi.templating import Jinja2Templates
# import google.generativeai as genai
# import pandas as pd
# from io import StringIO
# import json
# import os
# from typing import Dict, List

# app = FastAPI(title="Irrigation Data Chatbot - Powered by Google Gemini")
# templates = Jinja2Templates(directory="templates")

# # Configure Gemini (set GEMINI_API_KEY env var)
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# if GEMINI_API_KEY:
#     genai.configure(api_key=GEMINI_API_KEY)
#     model = genai.GenerativeModel('gemini-1.5-flash')
# else:
#     model = None  # Fallback message in UI

# # Parse XLS content into DFs (self-contained)
# doc_content = """[Paste the full <DOCUMENT> content here as raw string - the tab-separated text from the XLS]"""  # Replace with actual content

# # Statewise DF
# statewise_content = doc_content.split('Gross Area Irrigation All India')[0]
# df_state = pd.read_csv(StringIO(statewise_content), sep='\t', skiprows=2, na_values='NA')
# df_state.columns = df_state.columns.str.strip()
# df_state = df_state.apply(lambda x: pd.to_numeric(x, errors='coerce') if x.name != df_state.columns[1] else x)  # Skip first col if unnamed
# df_state.set_index(df_state.columns[1], inplace=True)  # Set state as index

# # All India DF
# all_india_content = doc_content.split('Gross Area Irrigation All India')[1] if len(doc_content.split('Gross Area Irrigation All India')) > 1 else ""
# if all_india_content:
#     df_all = pd.read_csv(StringIO(all_india_content), sep='\t', skiprows=2, na_values='NA')
#     df_all.columns = df_all.columns.str.strip()
#     df_all = df_all.apply(lambda x: pd.to_numeric(x, errors='coerce') if x.name != df_all.columns[1] else x)
#     df_all.set_index(df_all.columns[1], inplace=True)

# dataset_prompt = f"""Statewise Data (Irrigated Area in '000 ha, 2008-09 & 2009-10):\n{df_state.to_string()}\n\nAll India Data:\n{df_all.to_string() if 'df_all' in locals() else 'N/A'}"""

# def query_gemini(question: str) -> Dict:
#     """Query Gemini for answer."""
#     if not model:
#         return {"answer": "Gemini API key not set. Check env var.", "confidence": 0.0, "source": None}
    
#     full_prompt = f"""You are a helpful chatbot for Indian agriculture irrigation data (gross area under crops, in '000 hectares). Note: This is irrigated area, not production volume.

# Dataset:
# {dataset_prompt}

# User Question: {question}

# Respond ONLY in valid JSON format:
# {{
#   "answer": "Concise natural language answer with key values. If no exact match, suggest closest or say unavailable.",
#   "confidence": 0.8,  // Number 0-1 based on match quality
#   "source": "Irrigation XLS Dataset (2008-10)"
# }}

# If question is about production, note it's area data instead."""
    
#     response = model.generate_content(full_prompt)
#     try:
#         # Extract JSON from response (Gemini may add text, so parse)
#         resp_text = response.text.strip()
#         if resp_text.startswith('```json'):
#             resp_text = resp_text[7:-3].strip()  # Remove markdown
#         parsed = json.loads(resp_text)
#         return parsed
#     except json.JSONDecodeError:
#         return {"answer": response.text, "confidence": 0.5, "source": "Gemini Response"}

# # Simple in-memory chat history (per session; use DB for prod)
# chat_history: List[Dict] = []

# @app.get("/", response_class=HTMLResponse)
# async def home(request: Request):
#     return templates.TemplateResponse("index.html", {"request": request, "history": chat_history})

# @app.post("/ask")
# async def ask_question(question: str = Form(...)):
#     global chat_history
#     result = query_gemini(question)
#     chat_history.append({"question": question, "answer": result["answer"], "confidence": result["confidence"], "source": result["source"]})
#     # Redirect to results (chat view)
#     params = {"history": json.dumps(chat_history)}
#     return RedirectResponse(url=f"/results?{params}", status_code=303)

# @app.get("/results", response_class=HTMLResponse)
# async def results(request: Request, history: str):
#     global chat_history
#     try:
#         hist = json.loads(history)
#     except:
#         hist = chat_history
#     return templates.TemplateResponse("results.html", {"request": request, "history": hist})

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)


# # --------------------------------------------------------------
# #  main.py
# # --------------------------------------------------------------
# import os
# import json
# import pandas as pd
# from io import StringIO
# from typing import List, Dict
# from fastapi import FastAPI, Request, Form, HTTPException
# from fastapi.responses import HTMLResponse, RedirectResponse
# from fastapi.templating import Jinja2Templates
# import google.generativeai as genai
# from dotenv import load_dotenv

# # Load environment from .env if present
# load_dotenv()

# app = FastAPI(title="Irrigation Chatbot – Gemini")
# templates = Jinja2Templates(directory="template")

# # ---------- 1. Gemini setup ----------
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# if not GEMINI_API_KEY:
#     raise RuntimeError("Set GEMINI_API_KEY environment variable")
# genai.configure(api_key=GEMINI_API_KEY)
# model = genai.GenerativeModel("gemini-1.5-flash")

# # ---------- 2. Dataset (load from local CSV) ----------
# # Fallback: use the horticulture CSV available in the project. Adjust parsing as needed.
# CSV_PATH = os.path.join(os.path.dirname(__file__), "Table_9.4-Horticulture.csv")
# if not os.path.exists(CSV_PATH):
#     raise RuntimeError(f"Dataset file not found: {CSV_PATH}")

# df = pd.read_csv(CSV_PATH)
# # Clean up columns if needed; keep as-is for now
# df = df.apply(pd.to_numeric, errors="ignore")
# DATASET_STR = df.to_string(index=False)

# # ---------- 3. In-memory chat (replace with Redis/DB in prod) ----------
# chat_history: List[Dict] = []


# # ---------- 4. Gemini query ----------
# def ask_gemini(question: str) -> Dict:
#     prompt = f"""You are a friendly agriculture chatbot. 
# The data set contains **irrigated area** (in '000 hectares) for various crops, 2008-09 and 2009-10.
# If the user asks for *production* explain that we only have *area*.

# Dataset (tab-separated):
# {DATASET_STR}

# User: {question}

# Return **only** valid JSON:
# {{
#   "answer": "<natural language answer, include numbers>",
#   "confidence": 0.xx,
#   "source": "Irrigation XLS 2008-10"
# }}
# """
#     resp = model.generate_content(prompt)
#     txt = resp.text.strip()
#     # Gemini sometimes wraps in ```json … ```
#     if txt.startswith("```json"):
#         txt = txt[7:-3].strip()
#     try:
#         return json.loads(txt)
#     except json.JSONDecodeError:
#         return {"answer": txt, "confidence": 0.5, "source": "Gemini raw"}


# # ---------- 5. Routes ----------
# @app.get("/", response_class=HTMLResponse)
# async def root(request: Request, history: str = None):
#     """Home + chat view."""
#     hist = json.loads(history) if history else chat_history
#     return templates.TemplateResponse(
#         "index.html", {"request": request, "history": hist}
#     )


# @app.post("/ask")
# async def ask(question: str = Form(...)):
#     """Receive question → Gemini → append to history → redirect."""
#     result = ask_gemini(question)
#     chat_history.append(
#         {
#             "question": question,
#             "answer": result["answer"],
#             "confidence": result["confidence"],
#             "source": result["source"],
#         }
#     )
#     # Encode whole history for the redirect
#     return RedirectResponse(
#         url=f"/?history={json.dumps(chat_history)}", status_code=303
#     )


# # Safety net – if someone opens /ask directly
# @app.get("/ask")
# async def ask_get():
#     raise HTTPException(
#         status_code=400,
#         detail="Use the form on the home page to ask a question.",
#     )



# --------------------------------------------------------------
#  main.py  –  robust, no-crash version
# --------------------------------------------------------------
import os
import json
import pandas as pd
from io import StringIO
from typing import List, Dict, Optional

from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env if present
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)

app = FastAPI(title="Irrigation Chatbot – Gemini")
templates = Jinja2Templates(directory="templates")

# ------------------------------------------------------------------
# 1. CONFIG
# ------------------------------------------------------------------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
print(f"DEBUG: API Key loaded: {'Yes' if GEMINI_API_KEY else 'No'}")
print(f"DEBUG: API Key value: {GEMINI_API_KEY[:10]}..." if GEMINI_API_KEY else "DEBUG: No API key")
if not GEMINI_API_KEY:
    # Do NOT crash on import – we will show a nice message later
    MODEL = None
    print("DEBUG: MODEL is None")
else:
    genai.configure(api_key=GEMINI_API_KEY)
    MODEL = genai.GenerativeModel("gemini-2.0-flash-exp")
    print("DEBUG: MODEL configured successfully")

# ------------------------------------------------------------------
# 2. DATASET - Load from CSV file
# ------------------------------------------------------------------
CSV_PATH = os.path.join(os.path.dirname(__file__), "RAW_XLS_TEXT.xls")

# Will be filled on first request
DATASET_DF: Optional[pd.DataFrame] = None

def load_dataset() -> pd.DataFrame:
    """Load Excel file once and cache it."""
    global DATASET_DF
    if DATASET_DF is not None:
        return DATASET_DF

    try:
        if not os.path.exists(CSV_PATH):
            raise RuntimeError(f"Dataset not found: {CSV_PATH}")
        # Read Excel file
        df = pd.read_excel(CSV_PATH, engine='xlrd')
        for col in df.columns[1:]:
            df[col] = pd.to_numeric(df[col], errors="coerce")
        DATASET_DF = df
        return df
    except Exception as e:
        raise RuntimeError(f"Failed to load dataset: {e}")

# ------------------------------------------------------------------
# 3. IN-MEMORY CHAT (max 10 entries to keep URL short)
# ------------------------------------------------------------------
MAX_HISTORY = 10
chat_history: List[Dict] = []


# ------------------------------------------------------------------
# 4. GEMINI CALL (robust)
# ------------------------------------------------------------------
def ask_gemini(question: str) -> Dict:
    if MODEL is None:
        return {
            "answer": "Gemini API key is not configured. Set <code>GEMINI_API_KEY</code> env var.",
            "confidence": 0.0,
            "source": "Config error"
        }

    df = load_dataset()
    prompt = f"""You are a friendly agriculture chatbot.
The dataset contains spices production data (Area in '000 hectares, Production in '000 tonnes, Productivity) for years 2008-09 to 2014-15.

Dataset:
{df.to_string(index=False)}

User question: {question}

Return **only** valid JSON:
{{
  "answer": "<natural language answer, include numbers>",
  "confidence": 0.xx,
  "source": "Irrigation XLS 2008-10"
}}
"""
    try:
        resp = MODEL.generate_content(prompt)
        txt = resp.text.strip()
        if txt.startswith("```json"):
            txt = txt[7:-3].strip()
        return json.loads(txt)
    except Exception as e:
        # Fallback – never let the server crash
        return {
            "answer": f"Gemini error: {e}",
            "confidence": 0.0,
            "source": "Gemini"
        }


# ------------------------------------------------------------------
# 5. ROUTES
# ------------------------------------------------------------------
@app.get("/__debug")
async def __debug():
    try:
        searchpath = getattr(templates, "env").loader.searchpath
    except Exception:
        searchpath = "(unknown)"
    return {"cwd": os.getcwd(), "template_searchpath": searchpath}


@app.get("/", response_class=HTMLResponse)
async def root(request: Request, history: str = None):
    """Home + chat view."""
    try:
        hist = json.loads(history) if history else chat_history
    except Exception:
        hist = chat_history
    try:
        return templates.TemplateResponse(
            "index.html", {"request": request, "history": hist}
        )
    except Exception as e:
        return HTMLResponse(content=f"Template error: {e}", status_code=500)


@app.post("/ask")
async def ask(question: str = Form(...)):
    """Receive question → Gemini → append → redirect."""
    result = ask_gemini(question)

    chat_history.append(
        {
            "question": question,
            "answer": result["answer"],
            "confidence": result.get("confidence", 0.5),
            "source": result.get("source", "unknown")
        }
    )
    # Keep only last N messages
    if len(chat_history) > MAX_HISTORY:
        chat_history[:] = chat_history[-MAX_HISTORY:]

    # Encode *only* the list (URL-safe)
    return RedirectResponse(
        url=f"/?history={json.dumps(chat_history)}",
        status_code=303,
    )


@app.get("/ask")
async def ask_get():
    raise HTTPException(
        status_code=400,
        detail="Use the form on the home page."
    )