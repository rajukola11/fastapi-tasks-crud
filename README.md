FastAPI Tasks CRUD

A minimal Tasks CRUD API built with FastAPI + SQLAlchemy + PostgreSQL.

This project intentionally avoids abstractions to demonstrate core backend ownership:

Clear HTTP semantics
Proper data ownership
Explicit database interactions

🚀 Features

Create a task
Get all tasks
Get task by ID
Update task by ID
Delete task by ID

🧱 Tech Stack

FastAPI
SQLAlchemy (ORM)
PostgreSQL
Pydantic
Uvicorn


🗄️ Database Model

Table: tasks

⚙️ Database Configuration

Edit database.py and set your PostgreSQL connection string:
DATABASE_URL = "postgresql://user:password@host:port/dbname"



📦 Installation
1. Clone the repository
git clone https://github.com/<your-username>/fastapi-tasks-crud.git
cd fastapi-tasks-crud

2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

3. Install dependencies
pip install -r requirements.txt


Make sure the database exists before running the app.

▶️ Run the Application
uvicorn main:app --reload


App will be available at:

http://127.0.0.1:8000


Swagger UI:

http://127.0.0.1:8000/docs