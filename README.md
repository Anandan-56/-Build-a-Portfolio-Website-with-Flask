📘 README – Flask Portfolio Website
Developed by: S. Anandan – Python Developer & Cyber Security Enthusiast

🚀 Project Overview
This project is a Portfolio Website built using Flask, created as part of the course assignment.
It includes:


A home page with personal introduction


Skills section


Projects section


Contact form (POST method)


Flask backend with HTML & CSS frontend


Template inheritance (base.html, index.html)


Static styling using CSS


The website is fully responsive and can be run locally on any system with Python installed.

🧠 Technologies Used
ComponentTechnologyBackendFlask (Python)FrontendHTML, CSSTemplatingJinja2 TemplatesRuntimePython 3.x

📂 Project Folder Structure
flask-portfolio/
│ app.py
│ requirements.txt
│ README.md
├── templates/
│   ├── base.html
│   └── index.html
└── static/
    └── style.css


▶️ How to Run the Project
Step 1: Install Dependencies
Open terminal inside the project folder:
pip install -r requirements.txt

If that doesn’t work:
python -m pip install -r requirements.txt


Step 2: Run the Flask App
python app.py

You will see something like:
* Running on http://127.0.0.1:5000/

Open that link in your browser.

📬 Contact Form Working
When the user submits the contact form:


Data is sent using POST


Flask receives it in /contact route


The message is printed in the terminal (no database/email needed)


A success flash message is shown on the website


<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/268fcdc6-f7ac-41fc-ae4b-681c8da86414" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/af697d98-1190-4315-8fa8-4b8661898c09" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/f30f4e40-b07d-442c-bec1-62ac154f1fc8" />





🌟 Features
✔ Clean responsive UI
✔ Reusable base layout using template inheritance
✔ Contact form with POST request
✔ Dark themed styling
✔ Easy deployment
✔ Perfect for beginners learning Flask

