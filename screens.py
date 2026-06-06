import customtkinter as ctk
import logic
import taskAlerts as taskAlerts


def clearScreen(container):
    for widget in container.winfo_children():
        widget.destroy()

def displayLoginScreen(container, root):
    clearScreen(container)

    title = ctk.CTkLabel(container, text="To-Do List App", font=("Arial", 30, "bold"))
    title.pack(pady=(50, 5))

    secondaryTitle = ctk.CTkLabel(container, text="Sign in to continue", font=("Arial", 14), text_color="gray")
    secondaryTitle.pack(pady=(0, 30))

    form = ctk.CTkFrame(container, corner_radius=10)
    form.pack(padx=100, fill="x")

    usernameFieldText = ctk.CTkLabel(form, text="Username", font=("Arial", 13))
    usernameFieldText.pack(anchor="w", padx=25, pady=(20, 4))

    usernameField = ctk.CTkEntry(form, placeholder_text="Enter your username", width=320, height=36)
    usernameField.pack(padx=25, pady=(0, 12))

    passwordFieldText = ctk.CTkLabel(form, text="Password", font=("Arial", 13))
    passwordFieldText.pack(anchor="w", padx=25, pady=(0, 4))

    passwordField = ctk.CTkEntry(form, placeholder_text="Enter your password", show="*", width=320, height=36)
    passwordField.pack(padx=25, pady=(0, 10))

    errorText = ctk.CTkLabel(form, text="", font=("Arial", 12), text_color="#e74c3c")
    errorText.pack(pady=(0, 5))

    def handleLogin():
        username = usernameField.get()
        password = passwordField.get()

        success, result = logic.loginUser(username, password)

        if success:
            logic.current_user = result
            displayDashboard(container, root)
        else:
            errorText.configure(text=result)

    loginButton = ctk.CTkButton(form, text="Login", command=handleLogin, width=320, height=38)
    loginButton.pack(padx=25, pady=(0, 20))

    registerQuestion = ctk.CTkLabel(container, text="Don't have an account?", font=("Arial", 15, "bold"))
    registerQuestion.pack(pady=(18, 2))

    registerLink = ctk.CTkButton(
        container, text="Create an account",
        fg_color="transparent", hover_color="#2a2a2a",
        font=("Arial", 13, "underline"),
        text_color="#3b82f6",
        command=lambda: displayRegisterScreen(container, root)
    )
    registerLink.pack()

def displayRegisterScreen(container, root):
    clearScreen(container)

    title = ctk.CTkLabel(container, text="Create an Account", font=("Arial", 26, "bold"))
    title.pack(pady=(40, 5))

    secondaryTitle = ctk.CTkLabel(container, text="Fill in the details below", font=("Arial", 13), text_color="gray")
    secondaryTitle.pack(pady=(0, 20))

    form = ctk.CTkFrame(container, corner_radius=10)
    form.pack(padx=100, fill="x")

    usernameFieldText = ctk.CTkLabel(form, text="Username", font=("Arial", 13))
    usernameFieldText.pack(anchor="w", padx=25, pady=(20, 4))

    usernameField = ctk.CTkEntry(form, placeholder_text="Choose a username", width=320, height=36)
    usernameField.pack(padx=25, pady=(0, 10))

    passwordFieldText = ctk.CTkLabel(form, text="Password", font=("Arial", 13))
    passwordFieldText.pack(anchor="w", padx=25, pady=(0, 4))

    passwordField = ctk.CTkEntry(form, placeholder_text="At least 6 characters", show="*", width=320, height=36)
    passwordField.pack(padx=25, pady=(0, 10))

    confirmPasswordFieldText = ctk.CTkLabel(form, text="Confirm Password", font=("Arial", 13))
    confirmPasswordFieldText.pack(anchor="w", padx=25, pady=(0, 4))

    confirmPasswordField = ctk.CTkEntry(form, placeholder_text="Repeat your password", show="*", width=320, height=36)
    confirmPasswordField.pack(padx=25, pady=(0, 10))

    errorText = ctk.CTkLabel(form, text="", font=("Arial", 12), text_color="#e74c3c")
    errorText.pack(pady=(0, 4))

    accountCreatedText = ctk.CTkLabel(form, text="", font=("Arial", 12), text_color="#2ecc71")
    accountCreatedText.pack(pady=(0, 4))

    def registerUser():
        username = usernameField.get()
        password = passwordField.get()
        confirm = confirmPasswordField.get()

        success, message = logic.registerUser(username, password, confirm)

        if success:
            errorText.configure(text="")
            accountCreatedText.configure(text=message + "  —  Taking you to login...")
            container.after(1000, lambda: displayLoginScreen(container, root))
        else:
            accountCreatedText.configure(text="")
            errorText.configure(text=message)

    registerButton = ctk.CTkButton(form, text="Create Account", command=registerUser, width=320, height=38)
    registerButton.pack(padx=25, pady=(0, 20))

    loginQuestion = ctk.CTkLabel(container, text="Already have an account?", font=("Arial", 15, "bold"))
    loginQuestion.pack(pady=(18, 2))

    loginLink = ctk.CTkButton(
        container, text="Login",
        fg_color="transparent", hover_color="#2a2a2a",
        font=("Arial", 13, "underline"),
        text_color="#3b82f6",
        command=lambda: displayLoginScreen(container, root)
    )
    loginLink.pack()

def displayDashboard(container, root):
    clearScreen(container)

    taskAlerts.displayAlertPopup(root, logic.tasks)

    topBar = ctk.CTkFrame(container, height=58, corner_radius=0)
    topBar.pack(fill="x", pady=(0, 5))
    topBar.pack_propagate(False)

    welcomeLabel = ctk.CTkLabel(
        topBar,
        text="Welcome back, " + logic.current_user["username"] + "!",
        font=("Arial", 15, "bold")
    )
    welcomeLabel.pack(side="left", padx=18, pady=15)

    actionBar = ctk.CTkFrame(container, fg_color="transparent")
    actionBar.pack(fill="x", padx=12, pady=(0, 6))

    scrollFrame = ctk.CTkScrollableFrame(container, corner_radius=8)
    scrollFrame.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    def checkLateAndRefresh():
        logic.automaticMarkAsLate()
        refreshTaskList()
        container.after(60000, checkLateAndRefresh)

    def refreshTaskList():
        for widget in scrollFrame.winfo_children():
            widget.destroy()

        if len(logic.tasks) == 0:
            emptyLabel = ctk.CTkLabel(
                scrollFrame,
                text="No tasks yet.  Click  '+ Add Task'  to get started.",
                font=("Arial", 14),
                text_color="gray"
            )
            emptyLabel.pack(pady=50)
        else:
            for task in logic.tasks:
                createTaskCard(scrollFrame, task, container, root, refreshTaskList)

    def goToStats():
        taskAlerts.displayStatsScreen(
            container,
            logic.tasks,
            lambda: displayDashboard(container, root)
        )

    def logout():
        logic.current_user = {}
        logic.tasks.clear()
        displayLoginScreen(container, root)

    logoutButton = ctk.CTkButton(topBar, text="Logout", command=logout, width=88,
                                 fg_color="#922b21", hover_color="#7b241c")
    logoutButton.pack(side="right", padx=10, pady=10)

    statsButton = ctk.CTkButton(topBar, text="Statistics", command=goToStats, width=100)
    statsButton.pack(side="right", padx=(0, 6), pady=10)

    tasksTitle = ctk.CTkLabel(actionBar, text="Your Tasks", font=("Arial", 17, "bold"))
    tasksTitle.pack(side="left", pady=6)

    addButton = ctk.CTkButton(
        actionBar, text="+ Add Task",
        command=lambda: show_addTask(container, root),
        width=110
    )
    addButton.pack(side="right", pady=6)

    checkLateAndRefresh()


def createTaskCard(scrollFrame, task, container, root, refreshFunc):
    color = taskAlerts.tasksColor(task)

    card = ctk.CTkFrame(scrollFrame, corner_radius=8, border_width=2, border_color=color, fg_color="#1e1e1e")
    card.pack(fill="x", padx=6, pady=5)

    infoFrame = ctk.CTkFrame(card, fg_color="transparent")
    infoFrame.pack(side="left", fill="both", expand=True, padx=14, pady=10)

    topRow = ctk.CTkFrame(infoFrame, fg_color="transparent")
    topRow.pack(fill="x")

    titleLabel = ctk.CTkLabel(topRow, text=task["title"], font=("Arial", 14, "bold"))
    titleLabel.pack(side="left")

    statusColors = {
        "done":    "#2ecc71",
        "pending": "#d35400",
        "late":    "#c0392b"
    }
    badgeColor = statusColors.get(task["status"], "#d35400")

    statusBadge = ctk.CTkLabel(
        topRow,
        text="  " + task["status"].upper() + "  ",
        font=("Arial", 10, "bold"),
        fg_color=badgeColor,
        corner_radius=5,
        text_color="white"
    )
    statusBadge.pack(side="left", padx=10)

    if task["dueDate"] != "":
        dateLabel = ctk.CTkLabel(infoFrame, text="Due: " + taskAlerts.formatDisplayDate(task["dueDate"]),
                                 font=("Arial", 12), text_color="#888888")
        dateLabel.pack(anchor="w")

    if task["description"] != "":
        desc = task["description"]
        if len(desc) > 65:
            desc = desc[:65] + "..."
        descLabel = ctk.CTkLabel(infoFrame, text=desc, font=("Arial", 12), text_color="#aaaaaa")
        descLabel.pack(anchor="w")

    buttonFrame = ctk.CTkFrame(card, fg_color="transparent")
    buttonFrame.pack(side="right", padx=10, pady=10)

    taskId = task["id"]

    def clickEdit():
        displayEditTask(container, root, taskId)

    def clickDone():
        logic.markAsDone(taskId)
        refreshFunc()

    def clickPending():
        logic.markAsPending(taskId)
        refreshFunc()

    def clickLate():
        logic.markAsLate(taskId)
        refreshFunc()

    def clickDelete():
        logic.deleteTask(taskId)
        refreshFunc()

    editButton = ctk.CTkButton(buttonFrame, text="Edit", command=clickEdit, width=62)
    editButton.pack(side="left", padx=3)

    doneButton = ctk.CTkButton(buttonFrame, text="Done", command=clickDone, width=62,
                               fg_color="#27ae60", hover_color="#1e8449")
    doneButton.pack(side="left", padx=3)

    pendingButton = ctk.CTkButton(buttonFrame, text="Pending", command=clickPending, width=72,
                                  fg_color="#d35400", hover_color="#a04000")
    pendingButton.pack(side="left", padx=3)

    lateButton = ctk.CTkButton(buttonFrame, text="Late", command=clickLate, width=62,
                               fg_color="#c0392b", hover_color="#922b21")
    lateButton.pack(side="left", padx=3)

    deleteButton = ctk.CTkButton(buttonFrame, text="Delete", command=clickDelete, width=68,
                                 fg_color="#555555", hover_color="#3d3d3d")
    deleteButton.pack(side="left", padx=3)


def buildDatePicker(parent, existingDate):
    monthNames = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    monthNameToNum = {
        "January": "01", "February": "02", "March": "03",
        "April": "04", "May": "05", "June": "06",
        "July": "07", "August": "08", "September": "09",
        "October": "10", "November": "11", "December": "12"
    }

    years   = ["2025", "2026", "2027", "2028", "2029", "2030"]
    periods = ["AM", "PM"]

    hours12 = []
    for i in range(1, 13):
        hours12.append(str(i))

    days = []
    for i in range(1, 32):
        days.append(str(i))

    defaultYear   = "2026"
    defaultMonth  = "June"
    defaultDay    = "1"
    defaultHour   = "12"
    defaultMinute = "00"
    defaultPeriod = "PM"
    hasDateDefault = False

    if existingDate != "":
        hasDateDefault = True
        try:
            parts    = existingDate.split(" ")
            datePart = parts[0].split("-")
            timePart = parts[1].split(":")

            defaultYear  = datePart[0]
            defaultMonth = monthNames[int(datePart[1]) - 1]
            defaultDay   = str(int(datePart[2]))

            hour24 = int(timePart[0])
            defaultMinute = timePart[1]

            if hour24 == 0:
                defaultHour   = "12"
                defaultPeriod = "AM"
            elif hour24 < 12:
                defaultHour   = str(hour24)
                defaultPeriod = "AM"
            elif hour24 == 12:
                defaultHour   = "12"
                defaultPeriod = "PM"
            else:
                defaultHour   = str(hour24 - 12)
                defaultPeriod = "PM"
        except:
            hasDateDefault = False

    dueDateLabel = ctk.CTkLabel(parent, text="Due Date  (optional)", font=("Arial", 13))
    dueDateLabel.pack(anchor="w", padx=25, pady=(0, 6))

    hasDateVariable = ctk.BooleanVar(value=hasDateDefault)

    wrapper = ctk.CTkFrame(parent, fg_color="transparent")
    wrapper.pack(anchor="w", padx=25, pady=(0, 10), fill="x")

    dateCheckbox = ctk.CTkCheckBox(
        wrapper, text="Set a due date",
        variable=hasDateVariable,
        command=lambda: toggleDropdowns()
    )
    dateCheckbox.pack(anchor="w", pady=(0, 4))

    dropdownsFrame = ctk.CTkFrame(wrapper, fg_color="transparent")

    dayVariable    = ctk.StringVar(value=defaultDay)
    monthVariable  = ctk.StringVar(value=defaultMonth)
    yearVariable   = ctk.StringVar(value=defaultYear)
    hourVariable   = ctk.StringVar(value=defaultHour)
    periodVariable = ctk.StringVar(value=defaultPeriod)

    def makeDropdownCol(parentRow, labelText, values, variable, width):
        col = ctk.CTkFrame(parentRow, fg_color="transparent")
        col.pack(side="left", padx=(0, 5))
        ctk.CTkLabel(col, text=labelText, font=("Arial", 11), text_color="#888888").pack()
        ctk.CTkOptionMenu(col, values=values, variable=variable, width=width, height=32).pack()

    dateRow = ctk.CTkFrame(dropdownsFrame, fg_color="transparent")
    dateRow.pack(anchor="w", pady=(0, 6))

    makeDropdownCol(dateRow, "Day",   days,       dayVariable,   60)
    makeDropdownCol(dateRow, "Month", monthNames, monthVariable, 130)
    makeDropdownCol(dateRow, "Year",  years,      yearVariable,  90)

    ctk.CTkLabel(dateRow, text="  at", font=("Arial", 12), text_color="#888888").pack(
        side="left", padx=(6, 4), pady=(16, 0)
    )

    makeDropdownCol(dateRow, "Hour", hours12, hourVariable, 65)
    ctk.CTkLabel(dateRow, text=":", font=("Arial", 15, "bold")).pack(
        side="left", padx=(0, 4), pady=(16, 0)
    )

    minuteColumn = ctk.CTkFrame(dateRow, fg_color="transparent")
    minuteColumn.pack(side="left", padx=(0, 5))
    ctk.CTkLabel(minuteColumn, text="Minute", font=("Arial", 11), text_color="#888888").pack()
    minuteEntry = ctk.CTkEntry(minuteColumn, width=52, height=32, justify="center",
                               placeholder_text="00")
    minuteEntry.insert(0, defaultMinute)
    minuteEntry.pack()

    makeDropdownCol(dateRow, "", periods, periodVariable, 68)

    def toggleDropdowns():
        if hasDateVariable.get():
            dropdownsFrame.pack(anchor="w", pady=(4, 0))
        else:
            dropdownsFrame.pack_forget()

    if hasDateDefault:
        dropdownsFrame.pack(anchor="w", pady=(4, 0))

    def getDate():
        if not hasDateVariable.get():
            return ""

        h = int(hourVariable.get())
        p = periodVariable.get()

        if p == "AM" and h == 12:
            hour24 = 0
        elif p == "AM":
            hour24 = h
        elif p == "PM" and h == 12:
            hour24 = 12
        else:
            hour24 = h + 12

        hourForStorage = ("0" + str(hour24)) if hour24 < 10 else str(hour24)
        monthNumber = monthNameToNum[monthVariable.get()]

        dayNumber = dayVariable.get()
        if int(dayNumber) < 10:
            dayNumber = "0" + dayNumber

        try:
            minuteTyped = int(minuteEntry.get())
        except:
            minuteTyped = 0
        if minuteTyped < 0:
            minuteTyped = 0
        if minuteTyped > 59:
            minuteTyped = 59
        minuteForStorage = str(minuteTyped) if minuteTyped >= 10 else "0" + str(minuteTyped)

        return (yearVariable.get() + "-" + monthNumber + "-" + dayNumber
                + " " + hourForStorage + ":" + minuteForStorage)

    return getDate


def show_addTask(container, root):
    clearScreen(container)

    title = ctk.CTkLabel(container, text="Add New Task", font=("Arial", 24, "bold"))
    title.pack(pady=(35, 5))

    secondaryTitle = ctk.CTkLabel(container, text="Only the task title is required", font=("Arial", 13), text_color="gray")
    secondaryTitle.pack(pady=(0, 20))

    form = ctk.CTkFrame(container, corner_radius=10)
    form.pack(padx=80, fill="x")

    taskTitleLabel = ctk.CTkLabel(form, text="Task Title  *", font=("Arial", 13))
    taskTitleLabel.pack(anchor="w", padx=25, pady=(20, 4))

    taskTitleEntry = ctk.CTkEntry(form, placeholder_text="What do you need to do?", width=380, height=36)
    taskTitleEntry.pack(padx=25, pady=(0, 14))

    getDate = buildDatePicker(form, "")

    descLabel = ctk.CTkLabel(form, text="Description  (optional)", font=("Arial", 13))
    descLabel.pack(anchor="w", padx=25, pady=(4, 4))

    descBox = ctk.CTkTextbox(form, height=85, width=380)
    descBox.pack(padx=25, pady=(0, 10))

    errorText = ctk.CTkLabel(form, text="", font=("Arial", 12), text_color="#e74c3c")
    errorText.pack(pady=(0, 5))

    def submitTask():
        titleText = taskTitleEntry.get()
        dateText  = getDate()
        descText  = descBox.get("1.0", "end").strip()

        success, message = logic.addTask(titleText, dateText, descText)

        if success:
            displayDashboard(container, root)
        else:
            errorText.configure(text=message)

    btnRow = ctk.CTkFrame(form, fg_color="transparent")
    btnRow.pack(pady=(0, 20))

    addButton = ctk.CTkButton(btnRow, text="Add Task", command=submitTask, width=150, height=36)
    addButton.pack(side="left", padx=8)

    cancelButton = ctk.CTkButton(
        btnRow, text="Cancel",
        command=lambda: displayDashboard(container, root),
        width=100, height=36,
        fg_color="#555555", hover_color="#3d3d3d"
    )
    cancelButton.pack(side="left", padx=8)


def displayEditTask(container, root, taskId):
    task = logic.fetchTask(taskId)

    if task is None:
        displayDashboard(container, root)
        return

    clearScreen(container)

    title = ctk.CTkLabel(container, text="Edit Task", font=("Arial", 24, "bold"))
    title.pack(pady=(35, 5))

    secondaryTitle = ctk.CTkLabel(container, text="Update the fields below and save", font=("Arial", 13), text_color="gray")
    secondaryTitle.pack(pady=(0, 20))

    form = ctk.CTkFrame(container, corner_radius=10)
    form.pack(padx=80, fill="x")

    taskTitleLabel = ctk.CTkLabel(form, text="Task Title  *", font=("Arial", 13))
    taskTitleLabel.pack(anchor="w", padx=25, pady=(20, 4))

    taskTitleEntry = ctk.CTkEntry(form, width=380, height=36)
    taskTitleEntry.insert(0, task["title"])
    taskTitleEntry.pack(padx=25, pady=(0, 14))

    getDate = buildDatePicker(form, task["dueDate"])

    descLabel = ctk.CTkLabel(form, text="Description  (optional)", font=("Arial", 13))
    descLabel.pack(anchor="w", padx=25, pady=(4, 4))

    descBox = ctk.CTkTextbox(form, height=85, width=380)
    descBox.insert("1.0", task["description"])
    descBox.pack(padx=25, pady=(0, 10))

    errorText = ctk.CTkLabel(form, text="", font=("Arial", 12), text_color="#e74c3c")
    errorText.pack(pady=(0, 5))

    def submitUpdate():
        titleText = taskTitleEntry.get()
        newDate   = getDate()
        newDesc   = descBox.get("1.0", "end").strip()

        success, message = logic.updateTask(taskId, titleText, newDate, newDesc)

        if success:
            displayDashboard(container, root)
        else:
            errorText.configure(text=message)

    btnRow = ctk.CTkFrame(form, fg_color="transparent")
    btnRow.pack(pady=(0, 20))

    saveButton = ctk.CTkButton(btnRow, text="Save Changes", command=submitUpdate, width=150, height=36)
    saveButton.pack(side="left", padx=8)

    cancelButton = ctk.CTkButton(
        btnRow, text="Cancel",
        command=lambda: displayDashboard(container, root),
        width=100, height=36,
        fg_color="#555555", hover_color="#3d3d3d"
    )
    cancelButton.pack(side="left", padx=8)
