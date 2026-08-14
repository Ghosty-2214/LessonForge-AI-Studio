from unittest import result

import customtkinter as ctk
from gemini_client import (
    generate_lesson,
    generate_video_blueprint,
    generate_ai_video_prompt
) 
import threading
import os
from datetime import datetime 
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet



os.makedirs(
    "outputs",
    exist_ok=True
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("LessonForge AI STUDIO")
app.geometry("1300x850")

title = ctk.CTkLabel(
    app,
    text="🎓 LessonForge AI STUDIO",
    font=("Arial", 32, "bold")
)

title.pack(pady=(10,5))

subtitle = ctk.CTkLabel(
    app,
    text="Generate Educational Lessons, Scripts & AI Video Plans",
    font=("Arial", 14)
)

subtitle.pack(pady=(0,10))



status_label = ctk.CTkLabel(
    app,
    text="🟢 Ready",
    font=("Arial", 14)
)
status_label.pack()

content_frame = ctk.CTkFrame(app)
content_frame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

left_panel = ctk.CTkFrame(
    content_frame,
    width=250
)

left_panel.pack(
    side="left",
    fill="y",
    padx=(0,10)
)

left_panel.pack_propagate(False)

def search_projects(event=None):

    search_text = search_entry.get()

    load_history(
        search_text
    )

def open_project(event=None):

    try:

        # Find the line that was clicked
        index = history_list.index(
            f"@{event.x},{event.y}"
        )

        line_number = index.split(".")[0]

        line_start = f"{line_number}.0"
        line_end = f"{line_number}.end"

        selected = history_list.get(
            line_start,
            line_end
        ).strip()

        # Ignore empty lines
        if not selected:
            return

        # Remove the 📄 icon
        filename = selected.replace(
            "📄 ",
            ""
        ).strip()

        filepath = os.path.join(
            "outputs",
            filename
        )

        print("Opening:", filepath)

        if not os.path.exists(filepath):

            status_label.configure(
                text="⚠ Project not found"
            )

            print(
                "File does not exist:",
                filepath
            )

            return

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as file:

            content = file.read()

        # Unlock output box
        output_box.configure(
            state="normal"
        )

        output_box.delete(
            "1.0",
            "end"
        )

        output_box.insert(
            "end",
            content
        )

        # Lock output box again
        output_box.configure(
            state="disabled"
        )

        # Get topic from filename
        topic = filename

        # Remove .txt
        topic = topic.rsplit(
            ".",
            1
        )[0]

        # Remove timestamp
        parts = topic.split(
            "_",
            3
        )

        if len(parts) == 4:
            topic = parts[3]

        topic = topic.replace(
            "_",
            " "
        )

        # Put topic back into entry
        topic_entry.delete(
            0,
            "end"
        )

        topic_entry.insert(
            0,
            topic
        )

        status_label.configure(
            text="📂 Project Opened"
        )

    except Exception as e:

        status_label.configure(
            text="🔴 Error opening project"
        )

        print(
            "OPEN PROJECT ERROR:",
            e
        )

def delete_project(event=None):

    try:

        index = history_list.index(
            f"@{event.x},{event.y}"
        )

        line_number = index.split(".")[0]

        selected = history_list.get(
            f"{line_number}.0",
            f"{line_number}.end"
        ).strip()

        if not selected:
            return

        filename = selected.replace(
            "📄 ",
            ""
        ).strip()

        filepath = os.path.join(
            "outputs",
            filename
        )

        if not os.path.exists(filepath):

            status_label.configure(
                text="⚠ Project not found"
            )

            return

        # Confirmation popup
        confirm = ctk.CTkToplevel(app)

        confirm.title("Delete Project")
        confirm.geometry("400x200")
        confirm.resizable(False, False)

        message = ctk.CTkLabel(
            confirm,
            text=(
                "⚠️ Delete this project?\n\n"
                f"{filename}\n\n"
                "This action cannot be undone."
            ),
            font=("Arial", 14)
        )

        message.pack(
            pady=20
        )

        button_frame = ctk.CTkFrame(
            confirm
        )

        button_frame.pack(
            pady=10
        )

        def confirm_delete():

            try:

                os.remove(filepath)

                confirm.destroy()

                load_history()

                clear_output()
                clear_topic()

                status_label.configure(
                    text="🗑️ Project Deleted"
                )

            except Exception as e:

                confirm.destroy()

                status_label.configure(
                    text="🔴 Delete Error"
                )

                print(
                    "DELETE ERROR:",
                    e
                )

        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=confirm.destroy
        )

        cancel_btn.pack(
            side="left",
            padx=5
        )

        delete_btn = ctk.CTkButton(
            button_frame,
            text="Delete",
            command=confirm_delete
        )

        delete_btn.pack(
            side="left",
            padx=5
        )

        confirm.transient(app)
        confirm.grab_set()

    except Exception as e:

        status_label.configure(
            text="🔴 Error deleting project"
        )

        print(
            "DELETE PROJECT ERROR:",
            e
        )

history_title = ctk.CTkLabel(
    left_panel,
    text="📂 Recent Projects",
    font=("Arial",18,"bold")
)

history_title.pack(pady=10)

history_list = ctk.CTkTextbox(
    left_panel,
    width=220,
    height=450
)

search_entry = ctk.CTkEntry(
    left_panel,
    width=220,
    placeholder_text="🔍 Search projects..."
)

search_entry.bind(
    "<KeyRelease>",
    search_projects
)



search_entry.pack(
    padx=10,
    pady=(10, 5)
)

history_list.pack(
    padx=10,
    pady=10,
    fill="both",
    expand=True
)

history_list.bind(
    "<Double-Button-1>",
    open_project
)

history_list.bind(
    "<Button-3>",
    delete_project
)

right_panel = ctk.CTkFrame(content_frame)

right_panel.pack(
    side="left",
    fill="both",
    expand=True
)

input_frame = ctk.CTkFrame(right_panel)

input_frame.pack(
    pady=10,
    padx=20,
    fill="x"
)


topic_entry = ctk.CTkEntry(
    input_frame,
    width=500,
    placeholder_text="Enter Topic"
)

topic_entry.pack(pady=10)

subject_menu = ctk.CTkOptionMenu(
    input_frame,
    values=[
        "Physics",
        "Chemistry",
        "Mathematics",
        "Biology",
        "Computer Science",
        "English"
    ]
)

subject_menu.pack(pady=5)

subject_menu.set("Physics")

grade_menu = ctk.CTkOptionMenu(
    input_frame,
    values=[
        "Class 6",
        "Class 7",
        "Class 8",
        "Class 9",
        "Class 10",
        "Class 11",
        "Class 12"
    ]
)

grade_menu.pack(pady=5)

grade_menu.set("Class 12")

duration_menu = ctk.CTkOptionMenu(
    input_frame,
    values=[
        "30 Seconds",
        "60 Seconds",
        "90 Seconds",
        "120 Seconds"
    ]
)

mode_var = ctk.StringVar(
    value="AI video Prompt"
)

mode_toggle = ctk.CTkSegmentedButton(
    app,
    values=[
        "Scene blueprint",
        "AI video Prompt"
    ],
    variable=mode_var
)

mode_toggle.pack(
    pady=10
)

duration_menu.pack(pady=5)

duration_menu.set("60 Seconds")


output_box = ctk.CTkTextbox(
    right_panel,
    width=900,
    height=350,
    state="disabled"
)

output_box.pack(
    pady=10,
    padx=20,
    fill="both",
    expand=True
)

button_frame = ctk.CTkFrame(app)
button_frame.pack(pady=10)

def generate():
    output_box.configure(state="normal")

    topic = topic_entry.get()
    subject = subject_menu.get()
    grade = grade_menu.get()
    duration = duration_menu.get()

    if not topic.strip():

        output_box.configure(
            state="disabled"
        )

        status_label.configure(
            text="⚠ Enter a topic"
        )

        return

    status_label.configure(text="⚡ Generating...")
    output_box.configure(state="normal")

    output_box.delete("1.0", "end")
    output_box.insert("end", "Generating lesson...\n\n")

    output_box.configure(state="disabled")
 
    try:

        result = generate_lesson(
             topic,
             subject,
             grade,
            duration
        )

        output_box.configure(
        state="normal"
        )

        output_box.delete(
        "1.0",
        "end"
        )

        output_box.insert(
        "end",
        result
        )

        output_box.configure(
        state="disabled"
        )

        status_label.configure(
        text="✅ Completed"
        )

        topic_entry.focus()

        os.makedirs("outputs", exist_ok=True)

        timestamp = datetime.now().strftime(
            "%Y-%m-%d_%H-%M"
        )

        filename = (
            f"outputs/{timestamp}_{topic.replace(' ','_')}.txt"
        )

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(result)
            load_history()

    except Exception as e:

        output_box.delete("1.0", "end")
        output_box.insert("end", str(e))

        status_label.configure(
            text="🔴 Error"
        )
output_box.configure(state="disabled")

def generate_video():

    topic = topic_entry.get()
    subject = subject_menu.get()
    grade = grade_menu.get()
    duration = duration_menu.get()

    if not topic.strip():

        status_label.configure(
            text="⚠ Enter a topic"
        )

        return

    status_label.configure(
        text="🎬 Creating Video Blueprint..."
    )

    output_box.configure(state="normal")

    output_box.delete(
        "1.0",
        "end"
    )

    output_box.insert(
        "end",
        "Creating video blueprint...\n\n"
    )

    output_box.configure(state="disabled")

    try:

        result = generate_video_blueprint(
            topic,
            subject,
            grade,
            duration
        )

        output_box.configure(state="normal")

        output_box.delete("1.0", "end")
        output_box.insert("end", result)

        output_box.configure(state="disabled")

        status_label.configure(
        text="✅ Video Blueprint Ready"
        )

    except Exception as e:

        output_box.configure(state="normal")

        output_box.delete(
            "1.0",
            "end"
        )

        output_box.insert(
            "end",
            f"[ERROR]\n{str(e)}"
        )

        output_box.configure(state="disabled")

        status_label.configure(
            text="🔴 Error"
        )

def generate_ai_prompt():

    topic = topic_entry.get()
    subject = subject_menu.get()
    grade = grade_menu.get()
    duration = duration_menu.get()

    if not topic.strip():

        status_label.configure(
            text="⚠ Enter a topic"
        )

        return

    status_label.configure(
        text="🤖 Creating AI Video Prompt..."
    )

    output_box.configure(state="normal")

    output_box.delete(
        "1.0",
        "end"
    )

    output_box.insert(
        "end",
        "Creating AI video prompt...\n\n"
    )

    output_box.configure(state="disabled")

    try:

        result = generate_ai_video_prompt(
            topic,
            subject,
            grade,
            duration
        )

        output_box.configure(state="normal")

        output_box.delete("1.0", "end")
        output_box.insert("end", result)

        output_box.configure(state="disabled")

        status_label.configure(
        text="✅ Ai Video Prompt Ready"
        )

    except Exception as e:

        output_box.configure(state="normal")

        output_box.delete(
            "1.0",
            "end"
        )

        output_box.insert(
            "end",
            f"[ERROR]\n{str(e)}"
        )

        output_box.configure(state="disabled")

        status_label.configure(
            text="🔴 Error"
        )

def threaded_generate_ai_prompt():

    threading.Thread(
        target=generate_ai_prompt,
        daemon=True
    ).start()

def threaded_generate_video():

    threading.Thread(
        target=generate_video,
        daemon=True
    ).start()


def threaded_generate():

    threading.Thread(
        target=generate,
        daemon=True
    ).start()


def clear_output():

    output_box.configure(state="normal")

    output_box.delete(
        "1.0",
        "end"
    )
    output_box.configure(state="disabled")

def clear_topic():

    topic_entry.delete(
        0,
        "end"
    )

    topic_entry.focus()


def reset_all():
    output_box.configure(state="normal")

    clear_output()
    clear_topic()

    subject_menu.set("Physics")
    grade_menu.set("Class 12")
    duration_menu.set("60 Seconds")

    status_label.configure(
        text="✨ Ready"
    )
    output_box.configure(state="disabled")


def copy_output():

    text = output_box.get(
        "1.0",
        "end"
    )

    app.clipboard_clear()
    app.clipboard_append(text)

    status_label.configure(
        text="📋 Copied to Clipboard"
    )


def export_pdf():

    text = output_box.get(
        "1.0",
        "end"
    )

    if not text.strip():

        status_label.configure(
        text="⚠ Nothing to export"
        )

        return
    
    topic = topic_entry.get().strip()

    if not topic:
        topic = "Lesson"

    filename = (
        f"outputs/{topic.replace(' ','_')}.pdf"
    )

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    for line in text.split("\n"):

        if line.strip():

            content.append(
                Paragraph(line, styles["BodyText"])
            )

            content.append(
                Spacer(1, 4)
            )

    doc.build(content)

    status_label.configure(
        text=f"📄 PDF Exported"
    )

print("Export PDF clicked")

def load_history(search_text=""):

    history_list.configure(
        state="normal"
    )

    history_list.delete(
        "1.0",
        "end"
    )

    if not os.path.exists("outputs"):

        history_list.configure(
            state="disabled"
        )

        return

    files = sorted(
        os.listdir("outputs"),
        reverse=True
    )

    search_text = search_text.lower().strip()

    for file in files:

        if not file.endswith(".txt"):
            continue

        if search_text and search_text not in file.lower():
            continue

        history_list.insert(
            "end",
            f"📄 {file}\n"
        )

    history_list.configure(
        state="disabled"
    )

copy_btn = ctk.CTkButton(
    button_frame,
    text="Copy",
    command=copy_output
)
copy_btn.pack(
    side="left",
    padx=5
)

def generate_selected_mode():

    if mode_var.get() == "AI video Prompt":
        threaded_generate_ai_prompt()

    else:
        threaded_generate_video()

generate_btn = ctk.CTkButton(
    button_frame,
    text="Generate",
    command=threaded_generate
)

generate_btn.pack(
    side="left",
    padx=5
)

video_btn = ctk.CTkButton(
    button_frame,
    text="🎬 Video Blueprint",
    command=generate_selected_mode
)

video_btn.pack(
    side="left",
    padx=5
)


clear_btn = ctk.CTkButton(
    button_frame,
    text="Clear Output",
    command=clear_output
)
clear_btn.pack(
    side="left",
    padx=5
)


reset_btn = ctk.CTkButton(
    button_frame,
    text="Reset",
    command=reset_all
)
reset_btn.pack(
    side="left",
    padx=5
)

pdf_btn = ctk.CTkButton(
    button_frame,
    text="Export PDF",
    command=export_pdf
)

pdf_btn.pack(
    side="left",
    padx=5
)

footer = ctk.CTkLabel(
    app,
    text="LessonForge AI STUDIO v1.0",
    font=("Arial", 12)
)

footer.pack(
    pady=5
)

load_history() 

app.mainloop()