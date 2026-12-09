user_preferences={
    "Locations":["Ernakulam","Bangalore"],
    "Languages":["Python","JavaScript"],
    "Experience":"fresher",
    "Roles":["Backend Developer","Software Engineer"]

}

print(user_preferences["Locations"])
print(user_preferences["Languages"])
print(user_preferences["Experience"])


users={
    "user_101": {
        "locations": ["Ernakulam"],
        "experience": "fresher"
    }
}

users["user_201"]={
    "locations": ["kochi","Banglore"],
    "languages":["Java"],
    "experience": "fresher",
    "roles":["Java Developer"]
}

print(users["user_201"]["locations"])

users["user_201"]["experience"]="1 year"
users["user_201"]["locations"].append("Kochi")
print(f"{users['user_201']['locations']}\n{users['user_201']['experience']}")


def update_experience(user_id,new_experience):
    if user_id in users:
        users[user_id]["experience"]=new_experience
    else:
        print("user not found")

update_experience("user_201","2 years")
print(users["user_201"]["experience"])
update_experience("user_999", "2 years")