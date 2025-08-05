from app.email_utils import fast_mail
from fastapi_mail import MessageSchema
from app.celery_worker import celery

@celery.task
def send_email_async(subject: str, recipients: list, body: str):
    """
    Background task to send email via FastAPI-Mail
    """
    message = MessageSchema(
        subject=subject,
        recipients=recipients,  # List of emails
        body=body,
        subtype="html"
    )

    fast_mail.send_message(message)
