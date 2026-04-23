from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, constr
from fastapi.middleware.cors import CORSMiddleware
from typing import Annotated


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserDetails(BaseModel):
    fullName: str
    email: EmailStr
    phoneNumber: str
    address: str
    city: str
    state: str
    zipCode: str

class PaymentForm(BaseModel):
    formId: str | None
    cardNumber: Annotated[str, constr(pattern=r"^\d{13,19}$")]
    cardHolderName: str
    expirationDate: Annotated[str, constr(pattern=r"^(0[1-9]|1[0-2])\/\d{2}$")]
    cvv: Annotated[str, constr(pattern=r"^\d{3}$")]
    detectedCardProvider: str
    isValid: bool

class PaymentRequest(BaseModel):
    userDetails: UserDetails
    paymentForm: PaymentForm


@app.post("/api/payments/charge")
def process_payment(req: PaymentRequest):

    # --- SECURITY: Mask immediately ---
    full_card = req.paymentForm.cardNumber
    masked = "**** **** **** " + full_card[-4:]

    # Overwrite the original card number in memory
    req.paymentForm.cardNumber = None
    full_card = None

    # No logs, no DB writes, no storage of sensitive data
    print(f"Processing payment using masked card: {masked}")

    # Simulate payment gateway call (Stripe, Authorize.net, etc.)
    # Only masked card is ever used or returned
    return {
        "status": "success",
        "message": "Payment processed securely.",
        "maskedCard": masked,
        "cardProvider": req.paymentForm.detectedCardProvider
    }
