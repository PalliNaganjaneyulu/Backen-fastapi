from typing import List
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel

class EmailSchema(BaseModel):
    email: List[EmailStr]


conf = ConnectionConfig(
    MAIL_USERNAME="pallinaganjaneyulu@gmail.com",
    MAIL_PASSWORD = "kcwp hhvc whuk nqjd",
    MAIL_FROM="pallinaganjaneyulu@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME="Your Personal Love Bug 🥰",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

async def send_email(emails: List[str]):
       
    html = """
    <div style="font-family: Arial, sans-serif; padding: 20px; color: #444;">
        <h2 style="color: #e91e63;">Hey My Sweetheart ❤️</h2>

        <p>I know we are already married, but I have one important question...</p>

        <h2 style="color: #e91e63;">
            Will you marry me again? 💍
        </h2>

        <p>
            Every time I see your smile, I feel like I am falling
            in love with you for the first time.
        </p>

        <p>
            You are my favourite notification, my sweetest distraction,
            and the only person who can steal my heart without asking permission. 😘
        </p>

        <p>
            If I had to choose my life partner a thousand times,
            I would still choose YOU.
        </p>

        <h3 style="color: #e91e63;">
            Will you be my girlfriend, crush, best friend
            and wife forever? 🥰
        </h3>

        <p>With unlimited love, hugs and kisses,</p>

        <h2 style="color: #e91e63;">Your Forever Lover ❤️</h2>
    </div>
    """


    message = MessageSchema(
        subject="💌 Breaking News: Your Husband Is Falling in Love With You Again!",
        recipients= emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    # return JSONResponse(status_code=200, content={"message": "email has been sent"})
    print({"message": "email has been sent"})
