from flask import Flask, render_template, redirect, url_for, flash
from forms import CourseEnrollmentForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_key_here" 

@app.route("/", methods=["GET", "POST"])
def enroll():
    form = CourseEnrollmentForm()
    if form.validate_on_submit():
        flash(f"Hi {form.student_name.data}, you enrolled in {form.course.data}!", "success")
        return redirect(url_for("enroll"))
    return render_template("enroll.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
