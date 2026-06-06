import customtkinter as ctk
from datetime import datetime, timedelta
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.ticker
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def formatDisplayDate(dueDateString):
    try:
        dt = datetime.strptime(dueDateString, "%Y-%m-%d %H:%M")
        hour = dt.hour
        minute = dt.strftime("%M")
        period = "AM" if hour < 12 else "PM"
        hourIn12Format = hour % 12
        if hourIn12Format == 0:
            hourIn12Format = 12
        return dt.strftime("%d-%m-%Y") + " " + str(hourIn12Format) + ":" + minute + " " + period
    except:
        return dueDateString


def tasksColor(task):
    if task["status"] == "done":
        return "#2ecc71"

    if task["dueDate"] == "":
        if task["status"] == "late":
            return "#e74c3c"
        return "#ffffff"

    now = datetime.now()

    try:
        due = datetime.strptime(task["dueDate"], "%Y-%m-%d %H:%M")
    except:
        return "#ffffff"

    if due < now:
        return "#e74c3c"

    soon = now + timedelta(hours=24)
    if due <= soon:
        return "#f39c12"

    if task["status"] == "late":
        return "#e74c3c"

    return "#ffffff"


def fetchSoonExpiredTasks(tasksList):
    upcomingTasks = []
    now = datetime.now()
    soon = now + timedelta(hours=24)

    for task in tasksList:
        if task["status"] == "done" or task["dueDate"] == "":
            continue
        try:
            due = datetime.strptime(task["dueDate"], "%Y-%m-%d %H:%M")
            if now <= due <= soon:
                upcomingTasks.append(task)
        except:
            pass

    return upcomingTasks


def displayAlertPopup(root, tasksList):
    upcomingTasks = fetchSoonExpiredTasks(tasksList)

    if len(upcomingTasks) == 0:
        return

    popup = ctk.CTkToplevel(root)
    popup.title("Upcoming Task Reminder")
    popup.geometry("440x320")
    popup.resizable(False, False)
    popup.grab_set()

    alertTitle = ctk.CTkLabel(
        popup,
        text="Tasks Due in the Next 24 Hours",
        font=("Arial", 16, "bold"),
        text_color="#f39c12"
    )
    alertTitle.pack(pady=(20, 10))

    for task in upcomingTasks:
        taskText = "  •  " + task["title"] + "   (Due: " + formatDisplayDate(task["dueDate"]) + ")"
        taskLabel = ctk.CTkLabel(popup, text=taskText, font=("Arial", 13))
        taskLabel.pack(anchor="w", padx=30, pady=3)

    closeButton = ctk.CTkButton(popup, text="OK, got it", command=popup.destroy, width=120)
    closeButton.pack(pady=25)


def displayCharts(chartContainer, doneCount, pendingCount, lateCount):
    backgroundColor = "#1e1e1e"
    textColor = "#ffffff"
    colors = ["#2ecc71", "#f39c12", "#e74c3c"]

    fig = Figure(figsize=(7.5, 3.2), facecolor=backgroundColor)

    ax1 = fig.add_subplot(1, 2, 1)
    ax1.set_facecolor(backgroundColor)

    labels = []
    sizes = []
    pieColors = []

    if doneCount > 0:
        labels.append("Done")
        sizes.append(doneCount)
        pieColors.append(colors[0])

    if pendingCount > 0:
        labels.append("Pending")
        sizes.append(pendingCount)
        pieColors.append(colors[1])

    if lateCount > 0:
        labels.append("Late")
        sizes.append(lateCount)
        pieColors.append(colors[2])

    if len(sizes) == 0:
        ax1.text(0.5, 0.5, "No tasks", ha="center", va="center",
                 color=textColor, fontsize=13, transform=ax1.transAxes)
        ax1.axis("off")
    else:
        wedges, texts, autotexts = ax1.pie(  # type: ignore
            sizes,
            labels=labels,
            colors=pieColors,
            autopct="%1.0f%%",
            startangle=90,
            wedgeprops={"width": 0.55, "edgecolor": backgroundColor, "linewidth": 2}
        )
        for t in texts:
            t.set_color(textColor)
            t.set_fontsize(11)
        for at in autotexts:
            at.set_color(textColor)
            at.set_fontsize(10)
            at.set_fontweight("bold")

    ax1.set_title("Task Breakdown", color=textColor, fontsize=12, pad=10)

    ax2 = fig.add_subplot(1, 2, 2)
    ax2.set_facecolor(backgroundColor)

    categories = ["Done", "Pending", "Late"]
    counts = [doneCount, pendingCount, lateCount]

    bars = ax2.bar(categories, counts, color=colors, width=0.45, edgecolor=backgroundColor)

    for bar, count in zip(bars, counts):
        if count > 0:
            ax2.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.05,
                str(count),
                ha="center", va="bottom",
                color=textColor, fontsize=12, fontweight="bold"
            )

    ax2.set_title("Task Counts", color=textColor, fontsize=12, pad=10)
    ax2.set_facecolor(backgroundColor)
    ax2.tick_params(colors=textColor)
    ax2.spines["bottom"].set_color("#444444")
    ax2.spines["left"].set_color("#444444")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_ylim(0, max(counts) + 1 if max(counts) > 0 else 2)
    ax2.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))

    fig.tight_layout(pad=2.0)

    canvas = FigureCanvasTkAgg(fig, master=chartContainer)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)


def displayStatsScreen(container, tasksList, goBackFunc):
    for widget in container.winfo_children():
        widget.destroy()

    total = len(tasksList)
    doneCount = 0
    pendingCount = 0
    lateCount = 0
    overdueCount = 0

    now = datetime.now()

    for task in tasksList:
        if task["status"] == "done":
            doneCount += 1
        elif task["status"] == "late":
            lateCount += 1
        else:
            pendingCount += 1

        if task["status"] != "done" and task["dueDate"] != "":
            try:
                due = datetime.strptime(task["dueDate"], "%Y-%m-%d %H:%M")
                if due < now:
                    overdueCount += 1
            except:
                pass

    title = ctk.CTkLabel(container, text="Task Statistics", font=("Arial", 22, "bold"))
    title.pack(pady=(25, 4))

    statsRow = ctk.CTkFrame(container, fg_color="transparent")
    statsRow.pack(pady=(8, 4), padx=40, fill="x")

    def makeStatBox(parent, value, label, color):
        box = ctk.CTkFrame(parent, corner_radius=8, fg_color="#2b2b2b")
        box.pack(side="left", expand=True, fill="both", padx=6)
        valLabel = ctk.CTkLabel(box, text=str(value), font=("Arial", 26, "bold"), text_color=color)
        valLabel.pack(pady=(12, 2))
        lbl = ctk.CTkLabel(box, text=label, font=("Arial", 11), text_color="#888888")
        lbl.pack(pady=(0, 12))

    makeStatBox(statsRow, total,        "Total",   "#ffffff")
    makeStatBox(statsRow, doneCount,    "Done",    "#2ecc71")
    makeStatBox(statsRow, pendingCount, "Pending", "#f39c12")
    makeStatBox(statsRow, lateCount,    "Late",    "#e74c3c")
    makeStatBox(statsRow, overdueCount, "Overdue", "#e74c3c")

    if total > 0:
        completionRate = str(round((doneCount / total) * 100, 1)) + "%"
    else:
        completionRate = "N/A"

    rateLabel = ctk.CTkLabel(container, text="Completion Rate:  " + completionRate,
                              font=("Arial", 15, "bold"))
    rateLabel.pack(pady=(14, 4))

    if total > 0:
        progressBar = ctk.CTkProgressBar(container, width=340, height=14)
        progressBar.pack(pady=(0, 10))
        progressBar.set(doneCount / total)

    chartFrame = ctk.CTkFrame(container, fg_color="#1e1e1e", corner_radius=8)
    chartFrame.pack(pady=(6, 8), padx=30, fill="x")

    displayCharts(chartFrame, doneCount, pendingCount, lateCount)

    backButton = ctk.CTkButton(container, text="Back to Dashboard", command=goBackFunc, width=180)
    backButton.pack(pady=(6, 20))
