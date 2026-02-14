from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sumbit", methods=["POST"])  # ← исправлено: ["POST"]
def sumbit():
    user_message = request.form.get("message", "")
    if not user_message.strip():
        reply = "ты ничего не ввел — напиши что-нибудь!"
    else:
        reply = f'я получил твой текст: "{user_message}". Отлично, скоро добавим ИИ!'
    return render_template("result.html", user_message=user_message, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)