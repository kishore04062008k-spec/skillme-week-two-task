# \# SkillMe Week 2 – Docker Compose \& PostgreSQL

# 

# A containerized notes web application built with Flask and PostgreSQL for my SkillMe DevOps internship. Docker Compose runs the application and database together, with a named volume to keep notes after containers are removed or restarted.

# 

# \## Tech stack

# 

# \- Python, Flask and Gunicorn

# \- PostgreSQL 17

# \- Docker and Docker Compose

# \- HTML and CSS

# 

# \## Project structure

# 

# ```text

# skillme-week-two-task/

# ├── app.py

# ├── Dockerfile

# ├── docker-compose.yml

# ├── requirements.txt

# ├── .env.example

# ├── .gitignore

# ├── .dockerignore

# ├── templates/

# │   └── index.html

# └── static/

# &#x20;   └── css/

# &#x20;       └── style.css

# ```

# 

# \## Features

# 

# \- View and create notes through a web interface.

# \- Store notes in PostgreSQL.

# \- Run both services with a single Docker Compose command.

# \- Persist database data using a named volume.

# \- Check database health before starting the application.

# \- Configure database credentials through environment variables.

# 

# \## Getting started

# 

# \### Prerequisites

# 

# \- Docker Desktop with Docker Compose

# \- Git

# 

# \### 1. Clone the repository

# 

# ```powershell

# git clone https://github.com/kishore04062008k-spec/skillme-week-two-task.git

# cd skillme-week-two-task

# ```

# 

# \### 2. Configure environment variables

# 

# ```powershell

# Copy-Item .env.example .env

# notepad .env

# ```

# 

# Set a local database password in `.env`. This file is ignored by Git and excluded from the Docker build context. Do not commit real credentials.

# 

# \### 3. Build and start the services

# 

# ```powershell

# docker compose config --quiet

# docker compose up --build -d

# docker compose ps

# ```

# 

# Open \[http://localhost:8000](http://localhost:8000) to use the application.

# 

# \## Application endpoints

# 

# | Method | Endpoint | Purpose |

# |---|---|---|

# | GET | `/` | Open the notes interface |

# | GET | `/notes` | Retrieve notes |

# | POST | `/notes` | Create a note |

# | GET | `/health` | Check application health |

# 

# \## Verify data persistence

# 

# Create a note in the browser, then run:

# 

# ```powershell

# docker compose down

# docker compose up -d

# ```

# 

# Refresh the page and confirm the note is still present. The named PostgreSQL volume survives `docker compose down`.

# 

# \## View logs

# 

# ```powershell

# docker compose logs -f

# ```

# 

# \## Stop the application

# 

# ```powershell

# docker compose down

# ```

# 

# To intentionally delete the database volume and all stored notes, use `docker compose down -v`. This permanently removes the local database data.

# 

# \## What I learned

# 

# \- Building application images with Dockerfiles

# \- Orchestrating multiple services with Docker Compose

# \- Configuring service dependencies and health checks

# \- Managing environment variables and persistent volumes

# \- Testing containerized applications and publishing code with Git

