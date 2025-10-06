from fastapi import APIRouter, Depends, HTTPException, Request, Body, Header, BackgroundTasks
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserOut
from app.crud.user import create_user, get_user_by_email
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from fastapi import status
from app.auth.auth import verify_password, create_access_token, create_refresh_token
from app.utils.security import parse_device_from_user_agent, verify_recaptcha, create_email_token, verify_email_token
from fastapi.responses import JSONResponse
from app.models.token import RefreshToken
from datetime import datetime, timedelta
from user_agents import parse
from fastapi import Cookie
from app.auth.auth import get_current_user
#from app.utils.mailer import send_confirmation_email
from app.auth.firebase_verify import verify_firebase_token
from app.models.user import User
from app.firebase_admin import auth


router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/login")

#old register, using local
# @router.post("/register", response_model=UserOut)
# async def register_user(user: UserCreate, db: Session = Depends(get_db), captcha_token: str = Body(..., embed = True), background_tasks: BackgroundTasks = Depends()) :
#     if not verify_recaptcha(captcha_token):
#         raise HTTPException(status_code=400, detail="Captcha verification failed")
#     #check user exists    
#     db_user = get_user_by_email(db, user.email)
#     if db_user:
#         raise HTTPException(status_code=400, detail="Email already registered")
#     #create inactive user
#     new_user = create_user(db, user, is_active=False)
#     token = create_email_token(db, user)
#     background_tasks.add_task(send_confirmation_email, new_user.email, token)
#     return new_user

@router.post("/register/firebase")
async def register_firebase_user(request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    id_token = data.get("token")

    # verify token with Firebase Admin SDK
    decoded = auth.verify_id_token(id_token)
    email = decoded["email"]

    # check if exists locally, else create
    user = db.query(User).filter_by(email=email).first()
    if not user:
        user = User(
            email=email,
            username=data.get("username"),
            first_name=data.get("first_name"),
            last_name=data.get("last_name"),
        )
        db.add(user)
        db.commit()
    return {"message": "User synced successfully"}


#old login, using local jwt
# @router.post("/login")
# async def login_user(request: Request, form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db), x_captcha_token: str = Header(None)):
    
#     if not x_captcha_token or not await verify_recaptcha(x_captcha_token):
#         raise HTTPException(status_code=400, detail="Captcha verification failed")

    
#     user = get_user_by_email(db, form_data.username)
#     if not user or not verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

#     access_token = create_access_token({"sub": user.email})
#     refresh_token = create_refresh_token({"sub": user.email})

#     response = JSONResponse(content={
#         "access_token": access_token,
#         "token_type": "bearer"
#     })

#     response.set_cookie(
#         key="refresh_token",
#         value=refresh_token,
#         httponly=True,
#         secure=False,
#         samesite="lax",      #"none" if frontend and backend on different domains
#         max_age= 60*60*24*7, #in seconds
#         path="/"
#     )

#     ip = request.client.host
#     user_agent = request.headers.get("user-agent")
#     device_name = parse_device_from_user_agent(user_agent)
#     db_token = RefreshToken(
#             user_id=user.user_id,
#             token=refresh_token,
#             ip_address=ip,
#             user_agent=user_agent,
#             device_name=device_name,
#             expires_at=datetime.utcnow() + timedelta(days=7)
#         )
    

#     db.add(db_token)
#     db.commit()
#     return response


# @router.post("/refresh")
# def refresh_token(
#     request: Request,
#     db: Session = Depends(get_db),
#     refresh_token: str = Cookie(None),
# ):
#     if not refresh_token:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Missing refresh token",
#         )

#     db_token = db.query(RefreshToken).filter_by(token=refresh_token).first()
#     if not db_token:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid refresh token",
#         )

#     if db_token.expires_at < datetime.utcnow():
#         db.delete(db_token)
#         db.commit()
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Refresh token expired",
#         )

#     # rotate tokens
#     user = db_token.user
#     access_token = create_access_token({"sub": user.email})
#     new_refresh_token = create_refresh_token({"sub": user.email})

#     db.delete(db_token)
#     db.commit()   # ✅ actually commit here

#     new_db_token = RefreshToken(
#         user_id=user.user_id,
#         token=new_refresh_token,
#         ip_address=db_token.ip_address,
#         user_agent=db_token.user_agent,
#         device_name=db_token.device_name,
#         expires_at=datetime.utcnow() + timedelta(days=7),
#     )
#     db.add(new_db_token)
#     db.commit()

#     # send cookie + response
#     response = JSONResponse(
#         content={
#             "access_token": access_token,
#             "token_type": "bearer",
#         }
#     )
#     response.set_cookie(
#         key="refresh_token",
#         value=new_refresh_token,
#         httponly=True,
#         secure=False,   # ⚠️ set True in prod (HTTPS)
#         samesite="lax",
#         max_age=60 * 60 * 24 * 7,
#         path="/",       # ✅ cookie works site-wide
#     )

#     return response


@router.post("/login/firebase")
async def firebase_login(request: Request, db: Session = Depends(get_db)):
    """Verify Firebase token and register user if not exists locally."""
    body = await request.json()
    id_token = body.get("idToken")

    if not id_token:
        raise HTTPException(status_code=400, detail="Missing ID token")

    user_info = await verify_firebase_token(id_token)
    if not user_info:
        raise HTTPException(status_code=401, detail="Invalid token")

    email = user_info.get("email")
    firebase_uid = user_info.get("uid")

    # optional: sync user with your local DB
    db_user = db.query(User).filter(User.email == email).first()
    if not db_user:
        db_user = User(email=email, firebase_uid=firebase_uid)
        db.add(db_user)
        db.commit()

    return {"message": "User verified", "email": email, "uid": firebase_uid}

@router.get("/profile")
async def get_profile(user_data: dict = Depends(verify_firebase_token)):
    return {
        "uid": user_data["uid"],
        "email": user_data.get("email"),
        "message": "Firebase-authenticated access successful ✅"
    }