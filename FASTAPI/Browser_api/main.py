
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# Demo credentials for testing only
USERNAME = "student101"
PASSWORD = "test-password"


# Redirect home page to login
@app.get("/")
def home():
    return RedirectResponse(url="/login", status_code=303 )


# Display login page
@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse( request=request,name="login.html", context={"error": None})


# Validate login credentials
@app.post("/login")
def login(username: str = Form(...),password: str = Form(...)):
    if username == USERNAME and password == PASSWORD:
        return RedirectResponse(url="/dashboard", status_code=303)

    return RedirectResponse( url="/login?error=1", status_code=303)


# Display student dashboard
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    return templates.TemplateResponse( request=request, name="dashboard.html",context={})
