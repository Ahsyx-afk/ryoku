import requests as rq


param = {
    "language":"Python",
    "location":"Ernakulam",
    "experience":"fresher"
}

response = rq.get("https://httpbin.org/get",params=param)
data = response.json()
"""print(response.status_code)
print(response.text)
print(type(data))
print(data["method"])
print(data["url"])
print(data["args"])
print(data)"""


jobs = [
    {
        "title": "Python Backend Developer",
        "company": "ABC Technologies",
        "location": "Kochi",
        "language": "Python",
        "experience": "fresher"
    },
    {
        "title": "Java Developer",
        "company": "Tech Solutions",
        "location": "Kochi",
        "language": "Java",
        "experience": "2 years"
    },
    {
        "title": "Python Software Engineer",
        "company": "CloudWorks",
        "location": "Bangalore",
        "language": "Python",
        "experience": "fresher"
    },
    {
        "title": "Python Developer",
        "company": "NextGen Systems",
        "location": "Kochi",
        "language": "Python",
        "experience": "fresher"
    },
    {
        "title": "JavaScript Backend Developer",
        "company": "WebTech",
        "location": "Bangalore",
        "language": "JavaScript",
        "experience": "1 year"
    },
    {
    "title": "Python Backend Developer",
    "company": "NewTech",
    "location": "Kochi",
    "language": "Python"
    }
]

preference = {
    "locations": ["Kochi", "Bangalore"],
    "languages": ["Python", "JavaScript"],
    "experience": "fresher",
    "roles": ["Backend Developer", "Software Engineer"]
}

def filter_job(jobs,preference):
    matching_jobs=[]
    for job in jobs:
        matched_locations=any(job.get("location","").lower()==loc.lower() for loc in preference.get("locations",[]))
        matched_language = any(job.get("language","").lower()==lang.lower() for lang in   preference.get("languages",[]))
        matched_experience=preference.get("experience") is None or job.get("experience","").lower()==preference.get("experience").lower()
        matched_roles = any(role.lower() in job.get("title","").lower()  for role in preference.get("roles",[]))
        if matched_locations and matched_language and matched_experience and matched_roles:
            matching_jobs.append(job)


    return matching_jobs

result = filter_job(jobs, preference)
print(result)