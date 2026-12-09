import json as js


try:
    with open("users.json","r") as file:
        users=js.load(file)
        print(users)
except FileNotFoundError:
    users={}    
    





user_preferences={
    "Locations":["Ernakulam","Bangalore"],
    "Languages":["Python","JavaScript"],
    "Experience":"fresher",
    "Roles":["Backend Developer","Software Engineer"]

}




def update_experience(user_id,new_experience):
    if user_id in users:
        users[user_id]["experience"]=new_experience
    else:
        print("user not found")

update_experience("user_201", "2 years")


with open("users.json","w") as file:
    js.dump(users,file,indent=4)
 



