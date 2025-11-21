from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-secret-key"  # required for flash messages


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    # For now, just log the message in the terminal
    print("----- New Contact Message -----")
    print(f"Name   : {name}")
    print(f"Email  : {email}")
    print(f"Message: {message}")
    print("-------------------------------")

    flash("Thank you! Your message has been sent.")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
