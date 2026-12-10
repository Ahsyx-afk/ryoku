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




preference_types = {
    "locations": list,
    "languages": list,
    "experience": str,
    "roles": list
}


def save_users():
    with open("users.json","w") as file:
        js.dump(users,file,indent=4)


def add_users(users_id,preferences):
    if users_id in users:
        return False
    else:
        a = True
        if  not set(preferences.keys())==set(preference_types.keys()):
            print("registration failed")
            return False
            
        for key,value in preferences.items():
            
            
            if not preference_types[key]==type(value):
                a=False
                break
            
                
        if a== True:
            users[users_id]=preferences
            save_users()
            return True
        else:
            return False


def update_preference(user_id,key,value):
    if user_id in users:
        if key in preference_types.keys():
            if preference_types[key]==type(value):
                users[user_id][key]=value
                save_users()
                return True
            else:
                return False
        else:
            return False
    else:
        return False



def get_user_preferences(user_id):
    if user_id in users:
        return users[user_id]
    else:
        return None


def delete_user(user_id):
    if user_id in users:
        users.pop(user_id)
        save_users()
        return True
    else:
        return False 

update_preference("user_201", "experience", "3 years")
update_preference("user_201", "locations", ["Bangalore"])
update_preference("user_201", "languages", ["Python"])
add_users("user_301", {
    "locations": ["Kochi"],
    "languages": ["Python"],
    "experience": "fresher",
    "roles": ["Backend Developer"]
})





print(update_preference("user_999", "experience", "fresher"))
print(update_preference("user_301", "invalid_key", "hello"))
print(update_preference("user_301", "experience", ["Python"]))
print(update_preference("user_301", "experience", "2 years"))


print(add_users("user_500", {
    "locations": ["Kochi"],
    "languages": ["Python"],
    "experience": "fresher",
    "roles": ["Backend Developer"]
}))

print(get_user_preferences("user_500"))

print(update_preference("user_500", "experience", "1 year"))

print(delete_user("user_500"))

print(get_user_preferences("user_500"))