from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session
from app.database.session import engine
from app.models.models import Lead, Consultation, ContactMessage
from app.schemas.schemas import WaitlistSubmission, ConsultationSubmission, ContactForm
from app.services.email_service import send_waitlist_notifications, send_consultation_notifications
from config.site import BRAND, HEADS, FEATURES, PRICING_PLANS, FAQS, TESTIMONIALS, CITIES, CONTACT

router = APIRouter()


def normalize_boolean(value: str | None) -> bool:
    if value is None:
        return False
    return value.lower() in {'yes', 'true', '1', 'on'}


def form_values(form):
    return {k: form.get(k) for k in form.keys()}


@router.get('/')
async def home(request: Request):
    return request.app.state.templates.TemplateResponse(
        'home.html',
        {
            'request': request,
            'brand': BRAND,
            'heads': HEADS,
            'features': FEATURES,
            'pricing': PRICING_PLANS,
            'faqs': FAQS,
            'testimonials': TESTIMONIALS,
            'contact': CONTACT,
        },
    )


@router.get('/how-it-works')
async def how_it_works(request: Request):
    steps = [
        {'title': 'Sign up', 'body': 'Share your family details and care priorities.'},
        {'title': 'Assessment', 'body': 'We map needs, local services and safe support.'},
        {'title': 'Coordination', 'body': 'A care manager helps manage appointments, medicine and emergencies.'},
    ]
    return request.app.state.templates.TemplateResponse('how.html', {'request': request, 'brand': BRAND, 'steps': steps, 'contact': CONTACT})


@router.get('/pricing')
async def pricing(request: Request):
    return request.app.state.templates.TemplateResponse(
        'pricing.html', {'request': request, 'brand': BRAND, 'pricing': PRICING_PLANS, 'contact': CONTACT},
    )


@router.get('/about')
async def about(request: Request):
    return request.app.state.templates.TemplateResponse('about.html', {'request': request, 'brand': BRAND, 'contact': CONTACT})


@router.get('/contact')
async def contact(request: Request):
    return request.app.state.templates.TemplateResponse('contact.html', {'request': request, 'brand': BRAND, 'contact': CONTACT})


@router.post('/contact')
async def submit_contact(request: Request):
    form = await request.form()
    data = {**form_values(form)}
    data['honeypot'] = form.get('honeypot')
    contact_item = ContactForm(**data)
    try:
        with Session(engine) as session:
            message = ContactMessage(name=contact_item.name, email=contact_item.email, message=contact_item.message)
            session.add(message)
            session.commit()
    except SQLAlchemyError:
        pass
    return RedirectResponse(url='/thank-you?type=contact', status_code=303)


@router.get('/waitlist')
async def waitlist(request: Request):
    utm_source = request.query_params.get('utm_source') or ''
    return request.app.state.templates.TemplateResponse(
        'waitlist.html',
        {'request': request, 'brand': BRAND, 'cities': CITIES, 'utm_source': utm_source, 'contact': CONTACT},
    )


@router.post('/waitlist')
async def submit_waitlist(request: Request):
    form = await request.form()
    data = {
        'name': form.get('name'),
        'email': form.get('email'),
        'phone': form.get('phone'),
        'user_city': form.get('user_city'),
        'parent_city': form.get('parent_city'),
        'parent_age_range': form.get('parent_age_range'),
        'concern': form.get('concern'),
        'interest_type': form.get('interest_type'),
        'willing_to_pay': normalize_boolean(form.get('willing_to_pay')),
        'utm_source': form.get('utm_source'),
        'honeypot': form.get('honeypot'),
    }
    lead = WaitlistSubmission(**data)
    record = Lead(
        name=lead.name,
        email=lead.email,
        phone=lead.phone,
        user_city=lead.user_city,
        parent_city=lead.parent_city,
        parent_age_range=lead.parent_age_range,
        concern=lead.concern,
        interest_type=lead.interest_type,
        willing_to_pay=lead.willing_to_pay,
        utm_source=lead.utm_source,
    )
    try:
        with Session(engine) as session:
            session.add(record)
            session.commit()
            session.refresh(record)
    except SQLAlchemyError:
        return RedirectResponse(url='/waitlist?error=true', status_code=303)
    await send_waitlist_notifications(record)
    return RedirectResponse(url='/thank-you?type=waitlist', status_code=303)


@router.get('/book-consultation')
async def book_consultation(request: Request):
    utm_source = request.query_params.get('utm_source') or ''
    return request.app.state.templates.TemplateResponse(
        'consultation.html',
        {'request': request, 'brand': BRAND, 'cities': CITIES, 'utm_source': utm_source, 'contact': CONTACT},
    )


@router.post('/book-consultation')
async def submit_consultation(request: Request):
    form = await request.form()
    data = {
        'name': form.get('name'),
        'email': form.get('email'),
        'phone': form.get('phone'),
        'preferred_time': form.get('preferred_time'),
        'parent_city': form.get('parent_city'),
        'note': form.get('note'),
        'utm_source': form.get('utm_source'),
        'honeypot': form.get('honeypot'),
    }
    consultation_item = ConsultationSubmission(**data)
    record = Consultation(
        name=consultation_item.name,
        email=consultation_item.email,
        phone=consultation_item.phone,
        preferred_time=consultation_item.preferred_time,
        parent_city=consultation_item.parent_city,
        note=consultation_item.note,
    )
    try:
        with Session(engine) as session:
            session.add(record)
            session.commit()
            session.refresh(record)
    except SQLAlchemyError:
        return RedirectResponse(url='/book-consultation?error=true', status_code=303)
    await send_consultation_notifications(consultation_item)
    return RedirectResponse(url='/thank-you?type=consultation', status_code=303)


@router.get('/thank-you')
async def thank_you(request: Request):
    event_type = request.query_params.get('type', 'general')
    return request.app.state.templates.TemplateResponse(
        'thankyou.html', {'request': request, 'brand': BRAND, 'event_type': event_type, 'contact': CONTACT},
    )
