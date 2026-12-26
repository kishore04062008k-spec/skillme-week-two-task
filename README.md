# SkillMe Week 2 – Docker Compose & PostgreSQL

A containerized notes web application built for Week 2 of my SkillMe DevOps internship. The project uses Docker Compose to run a Flask application and a PostgreSQL database together. Notes are stored in a named Docker volume so they remain available after the containers are stopped and recreated.

## Tech stack

- Python, Flask and Gunicorn
- PostgreSQL 17
- Docker and Docker Compose
- HTML and CSS

## Features

- Create and view notes in a web interface.
- Store notes in PostgreSQL.
- Start both services with one Docker Compose command.
- Wait for the database health check before starting the application.
- Persist database data using a named volume.
- Configure database credentials through environment variables.

## Project structure

```text
skillme-week-two-task/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── .dockerignore
├── README.md
├── templates/
│   └── index.html
└── static/
    └── css/
        └── style.css
```

## Run locally

Install Git and Docker Desktop with Docker Compose, then start Docker Desktop.

### 1. Clone the repository

```powershell
git clone https://github.com/kishore04062008k-spec/skillme-week-two-task.git
cd skillme-week-two-task
```

### 2. Configure the environment

```powershell
Copy-Item .env.example .env
notepad .env
```

Set a local database password in `.env`. Keep the real `.env` file out of Git and the Docker build context.

### 3. Build and start the services

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Open [http://localhost:8000](http://localhost:8000) to create and view notes.

## API endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Open the notes interface |
| GET | `/notes` | Retrieve notes |
| POST | `/notes` | Create a note |
| GET | `/health` | Check application health |

## Verify data persistence

Create a note in the browser, then recreate the containers:

```powershell
docker compose down
docker compose up -d
```

Refresh the page and confirm that the note is still there. The named volume survives `docker compose down`.

## View logs

```powershell
docker compose logs -f
```

## Stop the application

```powershell
docker compose down
```

To delete the database volume and all stored notes, run `docker compose down -v`. Only use this command if you intend to remove the data.

## What I learned

- Building application images with Dockerfiles
- Running multiple services with Docker Compose
- Using health checks and service dependencies
- Keeping credentials out of source control
- Persisting PostgreSQL data across container restarts
