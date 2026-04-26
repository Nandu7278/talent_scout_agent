import pandas as pd
import random

names = [
    "Ravi","Anjali","Kiran","Sneha","Arjun","Priya","Rahul","Meena",
    "Vikram","Divya","Suresh","Pooja","Naveen","Kavya","Ajay","Neha",
    "Ramesh","Swathi","Tarun","Deepika","Manoj","Anusha","Varun","Keerthi",
    "Harish","Bhavana","Sandeep","Lavanya","Gopal","Nisha","Praveen","Shilpa",
    "Lokesh","Tejaswini","Mahesh","Aishwarya","Karthik","Reshma","Dinesh","Ritika",
    "Sathish","Anupama","Krishna","Jyothi","Chandra","Madhavi","Surya","Bindu",
    "Venu","Padma","Rohit","Sravani","Sai","Lakshmi","Ashok","Siri"
]

# 🔥 ROLE-BASED SKILLS (IMPORTANT)
roles = {
    "Python Developer": ["Python","Django","API","SQL"],
    "Java Developer": ["Java","Spring","Hibernate","SQL"],
    "Frontend Developer": ["React","JavaScript","HTML","CSS"],
    "Backend Developer": ["Node.js","Express","MongoDB","API"],
    "Data Scientist": ["Python","Machine Learning","Pandas","NumPy"],
    "AI Engineer": ["Python","Deep Learning","TensorFlow","PyTorch"],
    "Full Stack Developer": ["React","Node.js","Python","SQL"]
}

locations = ["Hyderabad","Bangalore","Chennai","Pune","Delhi"]
projects = [
    "E-commerce Platform","Chatbot System","Fraud Detection",
    "Portfolio Website","Stock Prediction","AI Assistant"
]

data = []

for i in range(60):

    role = random.choice(list(roles.keys()))
    skills = roles[role]

    name = random.choice(names) + str(i)
    experience = random.randint(1,5)
    location = random.choice(locations)
    salary = f"{random.randint(4,12)} LPA"
    availability = random.choice(["yes","no"])
    project = random.choice(projects)

    data.append([
        name,
        ",".join(skills),
        experience,
        location,
        salary,
        availability,
        role,
        project
    ])

df = pd.DataFrame(data, columns=[
    "name","skills","experience","location",
    "expected_salary","availability","domain","projects"
])

df.to_csv("candidates.csv", index=False)

print("✅ 60 diverse IT candidates generated!")