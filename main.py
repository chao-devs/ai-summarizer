from fastapi import FastAPI
from pathlib import Path
from datetime import datetime
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os,json

app = FastAPI()

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

class Input(BaseModel):
    text : str

@app.post("/summarize")
def summarize(data:Input):
    messages = [
        {"role":"system","content":"以下の文章を要約してください"},
        {"role":"user","content":data.text}
    ]
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = messages
    )
    summary = response.choices[0].message.content
    
    path = Path("summaries.json")
    if path.exists():
        with open(path,"r",encoding="utf-8") as f:
            summaries = json.load(f)
    else:
        summaries = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_summary = {
        "date":timestamp,
        "text":data.text,
        "summary":summary,
    }
    summaries.append(new_summary)

    with open(path,"w",encoding="utf-8") as f:
        json.dump(summaries,f,ensure_ascii=False,indent=2)
    return {
        "data":{
            "summary":summary
        },
        "meta":{
            "saved":True,
            "file":"summaries.json"
        }
    }