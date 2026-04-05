import ssl
import smtplib
import anyio
from email.message import EmailMessage
from app.core.config import settings


def send_email(subject: str, recipients: list[str], html_body: str):
    if not settings.smtp_host or not settings.mail_from or not recipients:
        return
    message = EmailMessage()
    message['Subject'] = subject
    message['From'] = f"{settings.mail_from_name} <{settings.mail_from}>"
    message['To'] = ', '.join(recipients)
    message.set_content('Please view this email in an HTML-capable client.')
    message.add_alternative(html_body, subtype='html')

    try:
        if settings.smtp_port == 465:
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port, context=context) as server:
                if settings.smtp_user and settings.smtp_password:
                    server.login(settings.smtp_user, settings.smtp_password)
                server.send_message(message)
        else:
            with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10) as server:
                server.starttls(context=ssl.create_default_context())
                if settings.smtp_user and settings.smtp_password:
                    server.login(settings.smtp_user, settings.smtp_password)
                server.send_message(message)
    except Exception:
        pass


async def send_waitlist_notifications(lead):
    html = f"""
    <p>Hi {lead.name},</p>
    <p>Thanks for joining the SaathCare waitlist. We will contact you soon to support your caregiving journey.</p>
    <p>Details:</p>
    <ul>
      <li>Parent city: {lead.parent_city}</li>
      <li>Interest: {lead.interest_type}</li>
    </ul>
    <p>If you have questions, reply to this email.</p>
    """
    await anyio.to_thread.run_sync(send_email, 'Thanks for joining SaathCare', [lead.email], html)

    admin_html = f"""
    <p>New waitlist lead submitted:</p>
    <ul>
      <li>Name: {lead.name}</li>
      <li>Email: {lead.email}</li>
      <li>Phone: {lead.phone}</li>
      <li>City: {lead.user_city}</li>
      <li>Parent city: {lead.parent_city}</li>
      <li>Interest: {lead.interest_type}</li>
    </ul>
    """
    await anyio.to_thread.run_sync(send_email, 'New SaathCare waitlist lead', [settings.admin_email], admin_html)


async def send_consultation_notifications(request_data):
    html = f"""
    <p>Hi {request_data.name},</p>
    <p>Your consultation request has been received. Our team will connect with you shortly.</p>
    """
    await anyio.to_thread.run_sync(send_email, 'Consultation request received', [request_data.email], html)

    admin_html = f"""
    <p>New consultation request:</p>
    <ul>
      <li>Name: {request_data.name}</li>
      <li>Email: {request_data.email}</li>
      <li>Phone: {request_data.phone}</li>
      <li>Preferred time: {request_data.preferred_time}</li>
      <li>Parent city: {request_data.parent_city}</li>
      <li>Note: {request_data.note or 'N/A'}</li>
    </ul>
    """
    await anyio.to_thread.run_sync(send_email, 'New SaathCare consultation request', [settings.admin_email], admin_html)
