from fastapi import FastAPI,Query

jobs=[
    {"title": "Python Developer",
     "location":"kochi",
     "language":"python"
     },
    {"title": "Backend Engineer",
     "location":"kochi",
     "language":"python"}
]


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