# BookStack — E-Library Management System

A full-stack library management web app with role-based login for Admins and Students.

## Features
- Admin & Student login (Flask sessions)
- Add, edit, delete, and search books
- Borrow and return books
- Star-rated book reviews
- Live admin dashboard (total books, students, borrowed/available)
- Daily Quote of the Day posted by admin

## Tech Stack
- **Backend:** Python (Flask), PyMySQL
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript (vanilla)

## How to Run
1. Clone the repo
2. Set up MySQL database using the schema in `/database`
3. Run `pip install flask pymysql`
4. Run `python app.py`
5. Open `127.0.0.1:5000` in your browser
