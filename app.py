from flask import Flask, render_template, request, redirect
import urllib.parse

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        country_code = request.form.get("country_code", "").strip()
        phone_number = request.form.get("phone_number", "").strip()
        message = request.form.get("message", "").strip()

        if not country_code or not phone_number:
            error = "Country code and phone number are required."
            return render_template("index.html", error=error,
                                   phone_number=phone_number,
                                   message=message)

        # remove + if present
        country_code = country_code.replace("+", "").strip()
        phone_number = phone_number.replace(" ", "").strip()

        full_number = country_code + phone_number

        if message:
            encoded_message = urllib.parse.quote_plus(message)
            wa_url = f"https://wa.me/{full_number}?text={encoded_message}"
        else:
            wa_url = f"https://wa.me/{full_number}"

        return redirect(wa_url)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
