# server/routes/mpesa.py

from flask import Blueprint, request, jsonify
import requests
import base64
from datetime import datetime
import os

mpesa_bp = Blueprint('mpesa', __name__)

# Replace with your credentials
MPESA_CONSUMER_KEY = os.getenv(
    "Hlp0AMIqaS5y7SmjyWnGjPVBoqDAAU3ZikwFuJN6pbIKLrAA")
MPESA_CONSUMER_SECRET = os.getenv(
    "i18UJafxb3ke7V8u6DAGpWNo1aLp6uHK3lvP13L3HAcag65S0zLFY7FzOAA3KLNH")
BUSINESS_SHORTCODE = os.getenv("174379")
PASSKEY = os.getenv(
    "bfb279f9aa9bdbcf15e97dd71a467cd2c2c6a9f7b5190f0f106c7d04fcba4b60")
CALLBACK_URL = "https://yourdomain.com/mpesa/callback"


def get_access_token():
    url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    res = requests.get(url, auth=(MPESA_CONSUMER_KEY, MPESA_CONSUMER_SECRET))
    return res.json().get("access_token")


@mpesa_bp.route('/mpesa/stkpush', methods=['POST'])
def stk_push():
    data = request.get_json()
    phone = data.get("phone")
    amount = data.get("amount")

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    password = base64.b64encode(
        f"{BUSINESS_SHORTCODE}{PASSKEY}{timestamp}".encode()
    ).decode()

    headers = {
        "Authorization": f"Bearer {get_access_token()}",
        "Content-Type": "application/json"
    }

    payload = {
        "BusinessShortCode": BUSINESS_SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": BUSINESS_SHORTCODE,
        "PhoneNumber": phone,
        "CallBackURL": CALLBACK_URL,
        "AccountReference": "ParcelDelivery",
        "TransactionDesc": "Parcel Payment"
    }

    url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    res = requests.post(url, headers=headers, json=payload)
    if res.status_code == 200:
        return jsonify({"message": "STK Push initiated", "response": res.json()})
    else:
        return jsonify({"error": "Failed to initiate STK Push", "details": res.text}), 500
