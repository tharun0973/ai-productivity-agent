from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from agents.planner import create_planner_agent
from agents.summarizer import create_summarizer_agent
from agents.notetaker import create_notetaker_agent
import traceback

app = FastAPI()

planner_agent = create_planner_agent()
summarizer_agent = create_summarizer_agent()
notetaker_agent = create_notetaker_agent()

@app.post("/plan")
async def plan_my_day(request: Request):
    try:
        data = await request.json()
        prompt = data.get("prompt", "Plan my day")
        result = planner_agent(prompt)
        return JSONResponse(content={"output": result})
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@app.post("/summarize")
async def summarize_emails(request: Request):
    try:
        data = await request.json()
        prompt = data.get("prompt", "Summarize today's emails")
        result = summarizer_agent(prompt)
        return JSONResponse(content={"output": result})
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@app.post("/note")
async def take_notes(request: Request):
    try:
        data = await request.json()
        prompt = data.get("prompt", "Take notes on today's meeting")
        result = notetaker_agent(prompt)
        return JSONResponse(content={"output": result})
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
