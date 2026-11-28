from fastapi import FastAPI
from fastapi import HTTPException
from datetime import date as DateType
from pydantic import BaseModel 


class RunCreate(BaseModel):
    distance_km : float 
    time_sec : int
    date : DateType 

app = FastAPI(
    title="Life API",
    summary="Tracker system.",
    description="tracks down 5 most important aspects of life and turns into insightful data.",
    version="1.0.0",
)
runs = [
        { "id" : 1,
          "distance" : 10.5,
          "time" : 50.0,
          "date" : "2024-06-01"
        },
        { "id" : 2,
          "distance" : 10,
          "time" : 45.0,
          "date" : "2024-05-01"
        }
    ]
@app.get("/")
def pong():
    return {"ping" : "pong!"}

@app.get("/api/v1/runs")
def get_runs(minDistance : float | None , limit :int = 10):
    valid_runs = []
    if minDistance is None :
        minDistance = 0
    for run in reversed(runs):
        if limit <= 0 :
            break
        if run["distance"] >= minDistance:
            valid_runs.append(run)
            limit -= 1
    return {"runs" : valid_runs}
        
    

@app.get("/api/v1/runs/{run_id}")
def get_run_id(run_id:int):
    run = None
    for r in runs:
        if r["id"] == run_id:
            run = r
            break
    if run is None :
        raise HTTPException(status_code=404, detail="Run not found")
    return run

@app.post("/api/v1/runs")
def create_run(run : RunCreate):
    return run


