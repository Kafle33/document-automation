from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from weasyprint import HTML
from datetime import datetime
import io

app = FastAPI(title="Sifaris Patra Document Automation")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup Jinja2 templates
templates = Jinja2Templates(directory="templates")


class SifarisData(BaseModel):
    """Data model for Sifaris Patra form"""
    date: str
    chalani_no: str
    recipient_office: str
    recipient_address: str
    woda_no: str
    address: str
    applicant_name: str
    sabik_address: str
    kitta_no: str
    area: str
    land_category: str
    officer_name: str
    designation: str
    palika_name: str


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Display the input form"""
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/preview", response_class=HTMLResponse)
async def preview(
    request: Request,
    date: str = Form(...),
    chalani_no: str = Form(...),
    recipient_office: str = Form(...),
    recipient_address: str = Form(...),
    woda_no: str = Form(...),
    address: str = Form(...),
    applicant_name: str = Form(...),
    sabik_address: str = Form(...),
    kitta_no: str = Form(...),
    area: str = Form(...),
    land_category: str = Form(...),
    officer_name: str = Form(...),
    designation: str = Form(...),
    palika_name: str = Form(...)
):
    """Render the Sifaris template with form data for preview"""
    form_data = {
        "date": date,
        "chalani_no": chalani_no,
        "recipient_office": recipient_office,
        "recipient_address": recipient_address,
        "woda_no": woda_no,
        "address": address,
        "applicant_name": applicant_name,
        "sabik_address": sabik_address,
        "kitta_no": kitta_no,
        "area": area,
        "land_category": land_category,
        "officer_name": officer_name,
        "designation": designation,
        "palika_name": palika_name
    }
    
    return templates.TemplateResponse(
        "preview.html",
        {"request": request, "data": form_data}
    )


@app.post("/download")
async def download_pdf(
    date: str = Form(...),
    chalani_no: str = Form(...),
    recipient_office: str = Form(...),
    recipient_address: str = Form(...),
    woda_no: str = Form(...),
    address: str = Form(...),
    applicant_name: str = Form(...),
    sabik_address: str = Form(...),
    kitta_no: str = Form(...),
    area: str = Form(...),
    land_category: str = Form(...),
    officer_name: str = Form(...),
    designation: str = Form(...),
    palika_name: str = Form(...)
):
    """Generate and download PDF from the Sifaris template"""
    form_data = {
        "date": date,
        "chalani_no": chalani_no,
        "recipient_office": recipient_office,
        "recipient_address": recipient_address,
        "woda_no": woda_no,
        "address": address,
        "applicant_name": applicant_name,
        "sabik_address": sabik_address,
        "kitta_no": kitta_no,
        "area": area,
        "land_category": land_category,
        "officer_name": officer_name,
        "designation": designation,
        "palika_name": palika_name
    }
    
    # Render the template
    template = templates.get_template("sifaris_1.html")
    html_content = template.render(**form_data)
    
    # Generate PDF using WeasyPrint
    pdf_buffer = io.BytesIO()
    HTML(string=html_content).write_pdf(pdf_buffer)
    pdf_buffer.seek(0)
    
    # Generate filename with date and chalani number
    filename = f"sifaris_{chalani_no}_{date.replace('/', '-')}.pdf"
    from urllib.parse import quote
    encoded_filename = quote(filename)
    
    return Response(
        content=pdf_buffer.getvalue(),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename*=UTF-8''{encoded_filename}"
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
