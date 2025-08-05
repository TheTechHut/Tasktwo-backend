# FastAPI Ticketing Service

A simple ticketing system built with FastAPI, Celery, and FastAPI-Mail. This service allows you to create, assign, and resolve support tickets, with email notifications sent asynchronously in the background.

---

## Features
- **Create Support Tickets:** Users can submit new support tickets.
- **Assign Tickets:** Admins/agents can assign tickets to support staff.
- **Resolve Tickets:** Mark tickets as resolved and notify the customer.
- **Asynchronous Email Notifications:** All ticket actions trigger background email notifications using Celery and Redis.

---

## Tech Stack
- [FastAPI](https://fastapi.tiangolo.com/)
- [Celery](https://docs.celeryq.dev/en/stable/) (with Redis broker)
- [FastAPI-Mail](https://sabuhish.github.io/fastapi-mail/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [Redis](https://redis.io/)

---

## API Endpoints

### 1. Create Ticket
- **POST** `/tickets/create`
- **Description:** Create a new support ticket and notify support/admin via email.
- **Response:** `{ "message": "Ticket created and email sent in background." }`

### 2. Assign Ticket
- **POST** `/tickets/assign`
- **Description:** Assign a ticket to an agent and notify them via email.
- **Response:** `{ "message": "Ticket assigned and agent notified." }`

### 3. Resolve Ticket
- **POST** `/tickets/resolve`
- **Description:** Mark a ticket as resolved and notify the customer via email.
- **Response:** `{ "message": "Ticket resolved and customer notified." }`

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/fastapi-ticketing-service.git
cd fastapi-ticketing-service
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Unix/Mac:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn celery redis fastapi-mail python-dotenv
```

### 4. Set Up Environment Variables
Create a `.env` file in the root directory with the following content:

```env
MAIL_USERNAME=your_email@example.com
MAIL_PASSWORD=your_email_password
MAIL_FROM=your_email@example.com
MAIL_PORT=587
MAIL_SERVER=smtp.example.com
MAIL_STARTTLS=True
MAIL_SSL_TLS=False
SUPPRESS_SEND=False
```

### 5. Start Redis Server
Make sure you have Redis installed and running:
```bash
# On most systems:
redis-server
```

### 6. Run the FastAPI Application
```bash
uvicorn app.main:app --reload
```

### 7. Start the Celery Worker
```bash
celery -A app.celery_worker.celery worker --loglevel=info
```

---

## Example Requests

### Create Ticket
```bash
curl -X POST http://localhost:8000/tickets/create
```

### Assign Ticket
```bash
curl -X POST http://localhost:8000/tickets/assign
```

### Resolve Ticket
```bash
curl -X POST http://localhost:8000/tickets/resolve
```

---

## Project Structure
```
app/
  main.py           # FastAPI app entrypoint
  routes/
    tickets.py      # Ticket-related API endpoints
  tasks/
    email_tasks.py  # Celery background email tasks
  email_utils.py    # Email configuration
  celery_worker.py  # Celery worker setup
  schemas.py        # (empty, for future use)
  models.py         # (empty, for future use)
tests/              # Pytest-based tests
```

---

## Notes
- Update the email addresses in `app/routes/tickets.py` to use real recipients.
- The `models.py` and `schemas.py` files are placeholders for future database and schema extensions.
- This project is for demonstration and can be extended with authentication, database integration, and a frontend.

---

## License
MIT
