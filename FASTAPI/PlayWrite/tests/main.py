from urllib.parse import parse_qs

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware

app = FastAPI(title="Login Testing Application")

# Used to maintain login sessions with a cookie
app.add_middleware(
    SessionMiddleware,
    secret_key="change-this-secret-key-for-development"
)

# Test credentials
VALID_USERNAME = "Sanika"
VALID_PASSWORD = "Sanika@123"


def login_page(error=""):
    error_html = ""

    if error:
        error_html = f'<p role="alert">{error}</p>'

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Login</title>
    </head>
    <body>
        <h1>Login</h1>

        {error_html}

        <form action="/login" method="post">
            <div>
                <label for="username">Username</label>
                <input
                    id="username"
                    name="username"
                    type="text"
                    required
                >
            </div>

            <div>
                <label for="password">Password</label>
                <input
                    id="password"
                    name="password"
                    type="password"
                    required
                >
            </div>

            <button type="submit">Login</button>
        </form>
    </body>
    </html>
    """


@app.get("/", response_class=HTMLResponse)
def home():
    return RedirectResponse("/login", status_code=303)


@app.get("/login", response_class=HTMLResponse)
def login_get():
    return login_page()


@app.post("/login")
async def login_post(request: Request):
    # Read form values without requiring Form(...)
    body = (await request.body()).decode("utf-8")
    form_data = parse_qs(body)

    username = form_data.get("username", [""])[0]
    password = form_data.get("password", [""])[0]

    if (
        username == VALID_USERNAME
        and password == VALID_PASSWORD
    ):
        request.session["username"] = username

        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )

    return HTMLResponse(
        content=login_page("Invalid credentials"),
        status_code=401
    )


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    username = request.session.get("username")

    # Protect the dashboard
    if not username:
        return RedirectResponse(
            url="/login",
            status_code=303
        )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Dashboard</title>
    </head>
    <body>
        <h1>Dashboard</h1>
        <p>Welcome, {username}!</p>

        <form action="/logout" method="post">
            <button type="submit">Logout</button>
        </form>
    </body>
    </html>
    """


@app.post("/logout")
def logout(request: Request):
    request.session.clear()

    return RedirectResponse(
        url="/login",
        status_code=303
    )