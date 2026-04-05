from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, StreamingResponse
from sqlmodel import Session, select
from io import StringIO
import csv
from app.database.session import engine
from app.models.models import Lead, Consultation, LeadNote
from app.schemas.schemas import LoginForm, LeadStatusUpdate
from app.services.auth import authenticate_admin
from app.core.config import settings
from config.site import BRAND

router = APIRouter(prefix='/admin')


def require_admin(request: Request):
    if request.session.get('admin_user') != settings.admin_username:
        return False
    return True


@router.get('/login')
async def login_page(request: Request):
    return request.app.state.templates.TemplateResponse(
        'admin/login.html', {'request': request, 'brand': BRAND}
    )


@router.post('/login')
async def login(request: Request):
    form = await request.form()
    login_data = LoginForm(username=form.get('username'), password=form.get('password'))
    if authenticate_admin(login_data.username, login_data.password):
        request.session['admin_user'] = login_data.username
        return RedirectResponse(url='/admin', status_code=303)
    return request.app.state.templates.TemplateResponse(
        'admin/login.html', {'request': request, 'error': 'Invalid credentials'}, status_code=401,
    )


@router.get('/logout')
async def logout(request: Request):
    request.session.pop('admin_user', None)
    return RedirectResponse(url='/admin/login', status_code=303)


@router.get('/')
async def dashboard(request: Request):
    if not require_admin(request):
        return RedirectResponse(url='/admin/login', status_code=303)

    city = request.query_params.get('city')
    concern = request.query_params.get('concern')
    interest_type = request.query_params.get('interest_type')

    with Session(engine) as session:
        statement = select(Lead)
        if city:
            statement = statement.where(Lead.user_city == city)
        if concern:
            statement = statement.where(Lead.concern.contains(concern))
        if interest_type:
            statement = statement.where(Lead.interest_type == interest_type)
        leads = session.exec(statement.order_by(Lead.created_at.desc())).all()
        total_leads = session.exec(select(Lead)).count()
        qualified = session.exec(select(Lead).where(Lead.status == 'qualified')).count()
        pilot_ready = session.exec(select(Lead).where(Lead.status == 'pilot-ready')).count()
        consultations = session.exec(select(Consultation)).count()

    conversion_rate = f"{(qualified / total_leads * 100):.0f}%" if total_leads else '0%'

    return request.app.state.templates.TemplateResponse(
        'admin/dashboard.html',
        {
            'request': request,
            'brand': BRAND,
            'leads': leads,
            'total_leads': total_leads,
            'qualified': qualified,
            'pilot_ready': pilot_ready,
            'consultations': consultations,
            'conversion_rate': conversion_rate,
            'filters': {'city': city, 'concern': concern, 'interest_type': interest_type},
        },
    )


@router.get('/lead/{lead_id}')
async def lead_detail(request: Request, lead_id: int):
    if not require_admin(request):
        return RedirectResponse(url='/admin/login', status_code=303)
    with Session(engine) as session:
        lead = session.get(Lead, lead_id)
        notes = session.exec(select(LeadNote).where(LeadNote.lead_id == lead_id).order_by(LeadNote.created_at.desc())).all()
    if not lead:
        return RedirectResponse(url='/admin', status_code=303)
    return request.app.state.templates.TemplateResponse(
        'admin/lead_detail.html',
        {'request': request, 'brand': BRAND, 'lead': lead, 'notes': notes},
    )


@router.post('/lead/{lead_id}/update')
async def update_lead(request: Request, lead_id: int):
    if not require_admin(request):
        return RedirectResponse(url='/admin/login', status_code=303)
    form = await request.form()
    data = {'status': form.get('status'), 'note': form.get('note')}
    update_data = LeadStatusUpdate(**data)
    with Session(engine) as session:
        lead = session.get(Lead, lead_id)
        if lead:
            lead.status = update_data.status
            session.add(lead)
            if update_data.note:
                note = LeadNote(lead_id=lead_id, note=update_data.note)
                session.add(note)
            session.commit()
    return RedirectResponse(url=f'/admin/lead/{lead_id}', status_code=303)


@router.get('/export')
async def export_leads(request: Request):
    if not require_admin(request):
        return RedirectResponse(url='/admin/login', status_code=303)
    with Session(engine) as session:
        leads = session.exec(select(Lead).order_by(Lead.created_at.desc())).all()
    buffer = StringIO()
    writer = csv.writer(buffer)
    writer.writerow(['ID', 'Name', 'Email', 'Phone', 'User City', 'Parent City', 'Age Range', 'Concern', 'Interest', 'Willing to Pay', 'Status', 'UTM Source', 'Created At'])
    for lead in leads:
        writer.writerow([
            lead.id,
            lead.name,
            lead.email,
            lead.phone,
            lead.user_city,
            lead.parent_city,
            lead.parent_age_range,
            lead.concern,
            lead.interest_type,
            'Yes' if lead.willing_to_pay else 'No',
            lead.status,
            lead.utm_source or '',
            lead.created_at.isoformat(),
        ])
    buffer.seek(0)
    return StreamingResponse(buffer, media_type='text/csv', headers={'Content-Disposition': 'attachment; filename=saathcare_leads.csv'})
