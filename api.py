from fastapi import FastAPI,Query,HTTPException
from pydantic import BaseModel,Field

jobs=[
    {"title": "Python Developer",
     "id":1,
     "location":"kochi",
     "language":"python"
     },
    {"title": "Backend Engineer",
     "id":2,
     "location":"kochi",
     "language":"python"}
]

class JobCreate(BaseModel):
    title:str=Field(min_length=3,max_length=100)
    company:str
    location:str=Field(min_length=2,max_length=50)
    experience:str|None=None


class JobUpdate(BaseModel):
    title:str|None=Field(default=None,min_length=3,max_length=100)
    company:str|None=None
    location:str|None=Field(default=None,min_length=2,max_length=50)
    experience:str|None=None

app = FastAPI() 
@app.get("/")
def home():
    return {"message":"welcome to ryoku"}


@app.get("/jobs")
def get_jobs(location:str=Query("any",min_length=2,max_length=50),language:str=Query("any",min_length=2,max_length=20)):
    matched_jobs=[]
    for job in jobs:
        location_condition= location=="any" or location.strip().lower()==job.get("location","").strip().lower()
        language_condition= language=="any" or language.strip().lower()==job.get("language","").strip().lower()
        if location_condition and language_condition:
            matched_jobs.append(job)



        
    return {"jobs":matched_jobs,
            "total jobs":len(matched_jobs)}


@app.get("/users/{user_id}")
def get_user(user_id:int):
    return {"user id":user_id}


@app.get("/search")
def search_jobs(location:str,language:str="any" ):
    return {"location":location,"language":language}


@app.get("/jobs/{job_id}")
def find_job(job_id:int):
    
    for job in jobs:
        if job_id == job.get("id",0):
            
            return {"job":job,
                    "job_id":job.get("id",0)}

    raise HTTPException(
                    status_code=404,
                    detail="job was not found"
                )


@app.post("/jobs",status_code=201)
def create_job(job:JobCreate):
    job_data = job.model_dump()
    next_id = max(job["id"] for job in jobs)+1
    job_data["id"]=next_id
    jobs.append(job_data)
    return {"message": "Job created successfully","job":job_data}


@app.patch("/jobs/{job_id}")
def update_job(job_id:int,update:JobUpdate):
    for job in jobs:
        if job_id==job.get("id",0):
            update_data = update.model_dump(exclude_unset=True)
            job.update(update_data)
            return {
                "message": "Job updated successfully",
                "job": job
            }
    raise HTTPException(
        status_code=404,
        detail="Job was not found"
        )


@app.delete("/jobs/{job_id}")
def delete_job(job_id:int):
    for job in jobs:
        if job_id==job.get("id",0):
            jobs.remove(job)
            return {
                "message": "Job deleted successfully",
                "job": job
            }

    raise HTTPException(
        status_code=404,
        detail="Job was not found"
    )