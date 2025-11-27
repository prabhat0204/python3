from flask import Blueprint, request, jsonify
from typing import Dict, Any
import requests
from pydantic import BaseModel, ValidationError
from sqlalchemy import Column, String, Float, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

invoice_service = Blueprint('invoice_service', __name__)
Base = declarative_base()

class InvoiceData(BaseModel):
    invoice_id: str
    amount: float
    customer_id: str
    due_date: str
    description: str

class Invoice(Base):
    __tablename__ = 'invoices'
    
    invoice_id = Column(String, primary_key=True)
    amount = Column(Float, nullable=False)
    customer_id = Column(String, nullable=False)
    due_date = Column(Date, nullable=False)
    description = Column(String, nullable=True)

DATABASE_URL = "sqlite:///invoices.db"
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def validate_invoice_data(data: Dict[str, Any]) -> InvoiceData:
    try:
        return InvoiceData(**data)
    except ValidationError as e:
        raise ValueError(f"Validation error: {e.errors()}")

def create_or_update_invoice(invoice_data: InvoiceData) -> Dict[str, Any]:
    xero_api_url = "https://api.xero.com/api.xro/2.0/Invoices"
    headers = {
        "Authorization": "Bearer YOUR_ACCESS_TOKEN",
        "Content-Type": "application/json"
    }
    
    response = requests.post(xero_api_url, json=invoice_data.dict(), headers=headers)
    
    if response.status_code in [200, 201]:
        save_invoice_to_db(invoice_data)
        return {"status": "success", "data": response.json()}
    else:
        error_message = response.json().get('message', 'Unknown error')
        return {"status": "failure", "error": error_message}

def save_invoice_to_db(invoice_data: InvoiceData):
    session = Session()
    invoice = Invoice(
        invoice_id=invoice_data.invoice_id,
        amount=invoice_data.amount,
        customer_id=invoice_data.customer_id,
        due_date=invoice_data.due_date,
        description=invoice_data.description
    )
    session.add(invoice)
    session.commit()
    session.close()

@invoice_service.route('/invoices', methods=['POST'])
def handle_invoice():
    try:
        invoice_data = validate_invoice_data(request.json)
        result = create_or_update_invoice(invoice_data)
        return jsonify(result), 200 if result['status'] == 'success' else 400
    except ValueError as e:
        return jsonify({"status": "failure", "error": str(e)}), 400
    except Exception as e:
        return jsonify({"status": "failure", "error": "An unexpected error occurred."}), 500