
# 🟢 WhatsApp Direct Message – Without Saving Number

A simple and fast web application built with **Python Flask** that lets users send WhatsApp messages without saving the contact number.

## 📌 Overview

This application allows you to send WhatsApp messages instantly by selecting a country, entering a phone number, and optionally adding a message.
It automatically redirects to WhatsApp Web or the WhatsApp mobile app.

Perfect for:

* Quick one-time messages
* Business communication
* Support teams
* Personal convenience

## 🚀 Features

✔ Send WhatsApp messages **without saving contacts**
✔ Dropdown with **auto-fetched country codes**
✔ Clean & modern **Bootstrap UI**
✔ Optional message box
✔ Redirects directly to WhatsApp chat
✔ No data stored on the server
✔ Simple Flask backend
✔ Works on both mobile & desktop


## 🧩 Tech Stack

* **Backend:** Python (Flask)
* **Frontend:** HTML, CSS, Bootstrap 5
* **API:** REST Countries (for country code list)

## 🏗 How It Works

1. User selects a country (codes loaded dynamically from API)
2. Enters phone number
3. Adds optional message
4. App builds the WhatsApp URL automatically
5. User gets redirected to WhatsApp Web/App

Example URL generated:

```
https://wa.me/<country><number>?text=<encoded_message>
```

## 📦 Installation & Setup

### 1️⃣ Clone this repo

```
git clone https://github.com/Ashwanth0905/Whatsapp-direct-Message-without-saving-number.git
cd Whatsapp-direct-Message-without-saving-number
```

### 2️⃣ Create a virtual environment

```
python -m venv venv
```

### 3️⃣ Activate the environment

**Windows:**

```
venv\Scripts\activate
```

**Mac/Linux:**

```
source venv/bin/activate
```

### 4️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 5️⃣ Run the app

```
python app.py
```

### 6️⃣ Open in browser

Visit:

👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 📸 Screenshot

<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/0715a878-35d6-4df1-b97c-410f007ad7d7" />



---

## 📄 License

This project is open-source and free to use.

---

