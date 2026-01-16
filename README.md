
## 📄 README.md

```markdown
# Clinic Queue Demo

A simple clinic queue management system built with:

- **FastAPI** backend (Python + SQLite)
- **Vanilla HTML/CSS/JS** frontend
- **Real-time updates** using Server-Sent Events (SSE)

This lets you:
- Add doctors (Admin)
- Take patient tokens (Patient)
- Serve patients by doctor (Doctor)
- See real-time queue updates

---

## 📁 Repository Structure

```

clinic-queue-demo/
├── backend/                       # FastAPI backend
│   ├── **init**.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── events.py
├── frontend/                     # Frontend UI files
│   ├── admin.html
│   ├── doctor.html
│   ├── patient.html
│   ├── tv.html
│   └── style.css
├── .gitignore
└── README.md

```

---

## 📌 What Works Today

### 👩‍⚕️ Admin Panel  
Open `frontend/admin.html` to:

- Log in as Admin  
```

username: admin
password: admin123

```
- Add and remove doctors
- View doctor list

### 👨‍⚕️ Doctor Panel  
Open `frontend/doctor.html` to:

- Log in as Doctor  
```

username: doctor
password: doctor123

````
- Select a doctor
- Serve next patient
- View **now serving** and **next queue** live

### 🧑‍💻 Patient Panel  
Open `frontend/patient.html` to:

- See list of doctors
- Click to get a token
- Patient sees an alert with token number

### 🖥 TV Mode  
Open `frontend/tv.html` to view a big screen showing current serving and next tokens for all doctors in real time.

---

## 💻 How to Run Backend

### 📌 Step 1 — Go to backend folder

```sh
cd clinic-queue-demo/backend
````

### 📌 Step 2 — Create and activate virtual environment

Windows PowerShell:

```sh
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```sh
python3 -m venv venv
source venv/bin/activate
```

### 📌 Step 3 — Install dependencies

```sh
pip install fastapi uvicorn sqlalchemy pydantic
```

### 📌 Step 4 — Start the server

```sh
uvicorn backend.main:app --reload --port 8000
```

Your backend will run here:

```
http://127.0.0.1:8000
```

You can also view API docs:

```
http://127.0.0.1:8000/docs
```

---

## 🌐 How Frontend Works

The frontend files are **static HTML/JS/CSS** and do not need a server.

Just open them in your browser:

* `frontend/admin.html`
* `frontend/doctor.html`
* `frontend/patient.html`
* `frontend/tv.html`

They talk to your backend at `http://127.0.0.1:8000`.

---

## 📡 Real-Time Updates

The system uses **Server-Sent Events (SSE)** for live queue updates.

Frontend listens to:

```
GET http://127.0.0.1:8000/events
```

This pushes queue status to doctor and TV screens in real time.

---

## ⚠️ Notes

* Login on admin/doctor pages is currently **hardcoded** for demo purposes. No user management yet.
* Token persistence and other advanced features (pharmacy queue, roles, cloud deployment) are not yet implemented.
* Database is SQLite stored locally.

---

## 🚀 Next Steps (Optional)

This project can be extended with:

* Real authentication (JWT)
* Pharmacy queue
* Persistent login
* Deployment (Render, Vercel, Railway)
* UI polish


