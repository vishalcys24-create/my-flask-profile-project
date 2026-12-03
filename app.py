from flask import Flask, render_template

app = Flask(__name__)

# Your details - change these to your own (fictional is fine)
PROFILE = {
    "name": "Priya Raman",
    "role": "Python Flask Intern",
    "email": "priya.raman@example.com",
    "phone": "+91 90000 00000",
    "city": "Chennai, India",
}


def get_initials(name):
    """Return initials from a name, e.g. 'Priya Raman' -> 'PR'."""
    parts = name.split()
    return "".join(p[0] for p in parts[:2]).upper()


@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=PROFILE,
        initials=get_initials(PROFILE["name"]),
    )


if __name__ == "__main__":
    app.run(debug=True)
