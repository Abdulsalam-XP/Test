import json
import os
from datetime import datetime

users = []           # list of dictionaries, each one is a user
tasks = []           # list of dictionaries, each one is a task
current_user = {}    # the user that is currently logged in
taskIdCounter = 0  # we use this to give every task a unique ID

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")

def loadUserInfo():
    global users, tasks, taskIdCounter
    if not os.path.exists(DATA_FILE):
        return
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    users[:]          = data.get("users", [])
    tasks[:]          = data.get("tasks", [])
    taskIdCounter   = data.get("taskIdCounter", 0)

def saveUserInfo():
    data = {
        "users": users,
        "tasks": tasks,
        "taskIdCounter": taskIdCounter
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

loadUserInfo()

def checkIfUsernameExists(users_list, username, index):
    # check if we've gone through the entire list
    if index >= len(users_list):
        return False
    # check if the current user's username matches the one we're looking for
    if users_list[index]["username"] == username:
        return True
    return checkIfUsernameExists(users_list, username, index + 1)

def registerUser(username, password, confirm_password):
    # check that no field is empty
    if username.strip() == "" or password.strip() == "":
        return False, "All fields are required"

    # make sure both passwords match
    if password != confirm_password:
        return False, "Passwords do not match"

    # password must be at least 6 characters
    if len(password) < 6:
        return False, "Password must be at least 6 characters"

    # check if username is already taken
    if checkIfUsernameExists(users, username, 0):
        return False, "Username is already taken"

    new_user = {
        "username": username.strip(),
        "password": password
    }
    users.append(new_user)
    saveUserInfo()
    return True, "Account created successfully"


def loginUser(username, password):

    # check that no field is empty
    if username.strip() == "" or password.strip() == "":
        return False, "Please enter your username and password"

    # check if the username and password match any user in the users list
    for user in users:
        if user["username"] == username and user["password"] == password:
            return True, user

    return False, "Wrong username or password"

def addTask(title, dueDate, description):
    global taskIdCounter

    # check that the title is not empty
    if title.strip() == "":
        return False, "Task title cannot be empty"

    # check that the due date is not empty
    if dueDate.strip() == "":
        return False, "Due date cannot be empty"

    # check that the description is not empty
    if description.strip() == "":
        return False, "Description cannot be empty"

    taskIdCounter += 1

    # create a new task dictionary and add it to the tasks list
    newTask = {
        "id": taskIdCounter,
        "title": title.strip(),
        "dueDate": dueDate.strip(),
        "description": description.strip(),
        "status": "pending"
    }
    tasks.append(newTask)
    saveUserInfo()
    return True, "Task added"

# delete task by its ID
def deleteTask(taskId):
    for i in range(len(tasks)):
        if tasks[i]["id"] == taskId:
            tasks.pop(i)
            saveUserInfo()
            return True
    return False

# update task by its ID
def updateTask(taskId, updatedTitle, updatedDueDate, updatedDescription):
    if updatedTitle.strip() == "":
        return False, "Task title cannot be empty"
    
    for task in tasks:
        if task["id"] == taskId:
            task["title"] = updatedTitle.strip()
            task["dueDate"] = updatedDueDate.strip()
            task["description"] = updatedDescription.strip()
            saveUserInfo()
            return True, "Task updated successfully"

    return False, "Task not found"

# mark task as done by its ID
def markAsDone(taskId):
    for task in tasks:
        if task["id"] == taskId:
            task["status"] = "done"
            saveUserInfo()
            return True
    return False

# mark task as pending by its ID
def markAsPending(taskId):
    for task in tasks:
        if task["id"] == taskId:
            task["status"] = "pending"
            saveUserInfo()
            return True
    return False

# mark task as late by its ID
def markAsLate(taskId):
    for task in tasks:
        if task["id"] == taskId:
            task["status"] = "late"
            saveUserInfo()
            return True
    return False

# automatically mark tasks as late if their due date has passed
def automaticMarkAsLate():
    now = datetime.now()
    changed = False
    for task in tasks:
        if task["status"] == "pending" and task["dueDate"] != "":
            try:
                due = datetime.strptime(task["dueDate"], "%Y-%m-%d %H:%M")
                if due < now:
                    task["status"] = "late"
                    changed = True
            except:
                pass
    if changed:
        saveUserInfo()

# fetch a task by its ID
def fetchTask(taskId):
    for task in tasks:
        if task["id"] == taskId:
            return task
    return None
