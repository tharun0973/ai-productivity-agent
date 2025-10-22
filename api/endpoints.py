from fastapi import FastAPI
from agents.planner import create_planner_agent
from agents.summarizer import create_summarizer_agent
from agents.notetaker import create_notetaker_agent

app = FastAPI()

@app.get("/plan")
def plan_my_day():
    agent = create_planner_agent()
    return {"plan": agent("Plan my day")}

@app.get("/summarize")
def summarize_emails():
    agent = create_summarizer_agent()
    return {"summary": agent("Summarize today's emails")}

@app.get("/note")
def take_notes():
    agent = create_notetaker_agent()
    return {"note": agent("Take notes for today")}
