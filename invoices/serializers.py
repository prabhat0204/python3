from marshmallow import Schema, fields, validate, ValidationError
from models import Invoice

class InvoiceSerializer(Schema):
    id = fields.Int(required=True, validate=validate.Range(min=1))
    amount = fields.Float(required=True, validate=validate.Range(min=0))
    description = fields.Str(required=True)

    @staticmethod
    def validate_invoice_id(invoice_id):
        invoice = Invoice.query.get(invoice_id)
        if invoice is None:
            raise ValidationError("Invoice ID does not exist in the database.")
        return invoice_id

    @post_load
    def make_invoice(self, data, **kwargs):
        return Invoice(**data)