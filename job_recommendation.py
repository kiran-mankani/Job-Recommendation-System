import tkinter as tk
from tkinter import messagebox
from sklearn.neighbors import KNeighborsClassifier
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

# Dataset
all_skills = [
    "Python", "Machine Learning", "Pandas",
    "HTML", "CSS", "JavaScript",
    "Java", "Android", "Firebase",
    "C++", "OOP", "DSA",
    "SQL", "Excel", "Business Analysis",
    "NLP", "Chatbots"
]

X = [
    [1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1]
]

y = [
    "Data Scientist",
    "Web Developer",
    "Android Developer",
    "Software Engineer",
    "Data Analyst",
    "AI Engineer"
]

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

# GUI
window = tk.Tk()
window.title("Job Recommendation System")
window.geometry("500x600")

# --- Frame 1: Form ---
frame_form = tk.Frame(window)
frame_form.pack(fill="both", expand=True)

tk.Label(frame_form, text="Enter Your Details", font=("Arial", 14)).pack(pady=10)

name_row_frame = tk.Frame(frame_form) # New frame for Name label and entry
name_row_frame.pack(fill="none", pady=5) # Pack this row frame, fill horizontally

tk.Label(name_row_frame, text="Name:").pack(side=tk.LEFT, padx=(0, 55)) # Pack Label to the left, add padx for spacing
entry_name = tk.Entry(name_row_frame, width=40)
entry_name.pack(side=tk.LEFT, expand=True,  fill="none") # Pack Entry to the left, expand and fill remaining space

email_row_frame = tk.Frame(frame_form) # New frame for Name label and entry
email_row_frame.pack(fill="none", pady=5) # Pack this row frame, fill horizontally

tk.Label(email_row_frame, text="Email:").pack(side=tk.LEFT, padx=(0, 58)) # Pack Label to the left, add padx for spacing
entry_email = tk.Entry(email_row_frame, width=40)
entry_email.pack(side=tk.LEFT, expand=True,  fill="none") # Pack Entry to the left, expand and fill remaining space

qualif_row_frame = tk.Frame(frame_form) # New frame for Name label and entry
qualif_row_frame.pack(fill="none", pady=5) # Pack this row frame, fill horizontally

tk.Label(qualif_row_frame, text="Qualification:").pack(side=tk.LEFT, padx=(0, 20)) # Pack Label to the left, add padx for spacing
entry_qualif = tk.Entry(qualif_row_frame, width=40)
entry_qualif.pack(side=tk.LEFT, expand=True,  fill="none") # Pack Entry to the left, expand and fill remaining space

phoneno_row_frame = tk.Frame(frame_form) # New frame for Name label and entry
phoneno_row_frame.pack(fill="none", pady=5) # Pack this row frame, fill horizontally

tk.Label(phoneno_row_frame, text="Phone no:").pack(side=tk.LEFT, padx=(0, 35)) # Pack Label to the left, add padx for spacing
entry_phoneno = tk.Entry(phoneno_row_frame, width=40)
entry_phoneno.pack(side=tk.LEFT, expand=True,  fill="none") # Pack Entry to the left, expand and fill remaining space

linkedin_row_frame = tk.Frame(frame_form) # New frame for Name label and entry
linkedin_row_frame.pack(fill="none", pady=5) # Pack this row frame, fill horizontally

tk.Label(linkedin_row_frame, text="Linkedin id:").pack(side=tk.LEFT, padx=(0, 27)) # Pack Label to the left, add padx for spacing
entry_linkedin = tk.Entry(linkedin_row_frame, width=40)
entry_linkedin.pack(side=tk.LEFT, expand=True,  fill="none")

def show_skills():
    if not entry_name.get() or not entry_email.get() or not entry_qualif.get():
        messagebox.showerror("Error", "Please fill all fields.")
        return
    frame_form.pack_forget()
    frame_skills.pack(fill="both", expand=True)

btn_next = tk.Button(frame_form, text="Next", command=show_skills, bg="lightblue", font=("Arial", 12))
btn_next.pack(pady=20)

# --- Frame 2: Skills ---
frame_skills = tk.Frame(window)

label_skills = tk.Label(frame_skills, text="Select Your Skills", font=("Arial", 14))
label_skills.pack(pady=10)

skill_vars = []
for skill in all_skills:
    var = tk.IntVar()
    chk = tk.Checkbutton(frame_skills, text=skill, variable=var)
    chk.pack(anchor='w')
    skill_vars.append(var)

def recommend_job():
    user_vector = [var.get() for var in skill_vars]
    if sum(user_vector) == 0:
        messagebox.showerror("Error", "Please select at least one skill.")
        return

    prediction = model.predict([user_vector])[0]
    name = entry_name.get()
    email = entry_email.get()
    qualif = entry_qualif.get()
    phoneno = entry_phoneno.get()
    linkedin = entry_linkedin.get()

    selected_skills = [skill for i, skill in enumerate(all_skills) if user_vector[i] == 1]

    generate_pdf(name, email, qualif, phoneno, linkedin, selected_skills, prediction)

    messagebox.showinfo("Job Recommendation", f"Hello {name},\nRecommended Job: {prediction}")


def generate_pdf(name, email, qualif, phoneno, linkedin, skills, job):
    filename = f"{name.replace(' ', '_')}_Job_Recommendation.pdf"
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Job Recommendation Report")

    c.setFont("Helvetica", 12)
    y = height - 100
    c.drawString(50, y, f"Name: {name}")
    c.drawString(50, y - 20, f"Email: {email}")
    c.drawString(50, y - 40, f"Qualification: {qualif}")
    c.drawString(50, y - 60, f"Phone No: {phoneno}")
    c.drawString(50, y - 80, f"LinkedIn: {linkedin}")

    c.drawString(50, y - 110, "Selected Skills:")
    for i, skill in enumerate(skills):
        c.drawString(70, y - 130 - i*20, f"- {skill}")

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y - 160 - len(skills)*20, f"Recommended Job: {job}")

    c.save()

    # ✅ Show message and open PDF
    messagebox.showinfo("PDF Generated", f"PDF saved as: {filename}")
    os.startfile(filename)  # This will open the PDF automatically on Windows



def clear_skills():
    for var in skill_vars:
        var.set(0)    

btn_recommend = tk.Button(frame_skills, text="Recommend Job", command=recommend_job, bg="lightgreen", font=("Arial", 12))
btn_recommend.pack(pady=20)

btn_clear = tk.Button(frame_skills, text="Clear Selection", command=clear_skills, bg="orange", font=("Arial", 12))
btn_clear.pack(pady=10)

window.mainloop()
