from fastapi import APIRouter
from app.tasks.email_tasks import send_email_async

router = APIRouter()

@router.post("/tickets/create")
async def create_ticket():

    # Sample email details
    subject = "🎫 New Ticket Submitted"
    recipients = ["customer@example.com"]  # replace with actual admin/support email
    body = """
    <h3>New Support Ticket</h3>
    <p>A user has submitted a new ticket. Please check the dashboard.</p>
    """

    # Send email in the background
    send_email_async.delay(subject, recipients, body)

    return {"message": "Ticket created and email sent in background."}
@router.post("/tickets/assign")
async def assign_ticket():
    subject = "🧑‍💻 Ticket Assigned to You"
    recipients = ["agent@example.com"]  # Replace with actual agent email
    body = """
    <h3>New Ticket Assignment</h3>
    <p>You have been assigned a new support ticket. Please check your dashboard.</p>
    """
    send_email_async.delay(subject, recipients, body)
    return {"message": "Ticket assigned and agent notified."}


@router.post("/tickets/resolve")
async def resolve_ticket():
    subject = "✅ Your Ticket Has Been Resolved"
    recipients = ["customer@example.com"]  # Replace with customer email
    body = """
    <h3>Ticket Resolved</h3>
    <p>Your support request has been resolved. Thank you for your patience.</p>
    """
    send_email_async.delay(subject, recipients, body)
    return {"message": "Ticket resolved and customer notified."}
