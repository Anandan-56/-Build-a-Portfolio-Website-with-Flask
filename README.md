📘 **README – Flask Portfolio Website**

### **Developed by: S. Anandan – Python Developer & Cyber Security Enthusiast**

---

## 🚀 **Project Overview**

This project is a **Portfolio Website built using Flask**, created as part of the course assignment.
It includes:

* A home page with personal introduction
* Skills section
* Projects section
* Contact form (POST method)
* Flask backend with HTML & CSS frontend
* Template inheritance (`base.html`, `index.html`)
* Static styling using CSS

The website is fully responsive and can be run locally on any system with Python installed.

---

## 🧠 **Technologies Used**

| Component  | Technology       |
| ---------- | ---------------- |
| Backend    | Flask (Python)   |
| Frontend   | HTML, CSS        |
| Templating | Jinja2 Templates |
| Runtime    | Python 3.x       |

---

## 📂 **Project Folder Structure**

```
flask-portfolio/
│ app.py
│ requirements.txt
│ README.md
├── templates/
│   ├── base.html
│   └── index.html
└── static/
    └── style.css
```

---

## ▶️ **How to Run the Project**

### **Step 1: Install Dependencies**

Open terminal inside the project folder:

```bash
pip install -r requirements.txt
```

If that doesn’t work:

```bash
python -m pip install -r requirements.txt
```

---

### **Step 2: Run the Flask App**

```bash
python app.py
```

You will see something like:

```
* Running on http://127.0.0.1:5000/
```

Open that link in your browser.

---

## 📬 **Contact Form Working**

When the user submits the contact form:

* Data is sent using **POST**
* Flask receives it in `/contact` route
* The message is printed in the terminal (no database/email needed)
* A success flash message is shown on the website

---
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/9c342cd8-ccdb-48ce-9634-0266286d21b1" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/a9aa0d60-cee8-4a31-9f1f-003e6bc8355c" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/172392aa-abec-4ed2-9666-8310bbc7c2f5" />

----

## 🌟 **Features**

✔ Clean responsive UI
✔ Reusable base layout using template inheritance
✔ Contact form with POST request
✔ Dark themed styling
✔ Easy deployment
✔ Perfect for beginners learning Flask

---



