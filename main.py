from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.responses import StreamingResponse
from app.agents.research_agent import ResearchAgent


app = FastAPI()
agent = ResearchAgent()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def frontend():
    return FileResponse("static/stream.html")

@app.get("/research-stream")
def research_stream(topic: str):
    def event_generator():
        for token in agent.run_stream(topic):
            yield token.encode("utf-8")

    headers = {"Cache-Control": "no-cache", "X-Accel-Buffering": "no", "Content-Type": "text/plain", "charset": "utf-8"}
    return StreamingResponse(event_generator(), media_type="text/plain", headers=headers)


   

