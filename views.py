from main import app
from flask import render_template

@app.route("/")
def mp3_converter():
    return render_template("mp3_page.html")

@app.route("/pdf")
def pdf_converter():
    return "Pdf converter"