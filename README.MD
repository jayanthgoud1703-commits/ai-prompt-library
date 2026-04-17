# AI Prompt Library

## Overview

This project is a full-stack web application built to manage AI image generation prompts.
Users can view prompts, add new ones, and check how many times a prompt has been viewed.

---

##  Features

* View all prompts
* Add new prompts
* View prompt details
* Live **view counter using Redis**

---

## Tech Stack

* **Frontend:** Angular
* **Backend:** Django
* **Database:** PostgreSQL (SQLite used locally)
* **Cache:** Redis

---

##  How to Run the Project

### 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

### 2. Frontend Setup

```bash
cd frontend/frontend-app
npm install
ng serve
```

---

### 3. Run Redis

```bash
docker run -d -p 6379:6379 redis
```

---

##  API Endpoints

* `GET /prompts/` → Get all prompts
* `POST /prompts/` → Create a new prompt
* `GET /prompts/:id/` → Get prompt details (includes view count)

---

##  Notes

* Redis is used to track how many times a prompt is viewed
* Each time a prompt detail page is opened, the view count increases
* CSRF protection is disabled for simplicity in this demo

---

## Conclusion

This project demonstrates a complete full-stack workflow including API development, frontend integration, and caching using Redis.

---
