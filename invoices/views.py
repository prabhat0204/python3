from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound, ValidationError
from .models import Invoice
from .serializers import InvoiceSerializer
from .utils import generate_invoice_pdf
from .tasks import notify_invoice_status_update
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

class InvoiceViewSet(viewsets.ViewSet):
    def retrieve(self, request, invoice_id=None):
        if invoice_id is None:
            raise NotFound("Invoice ID not provided.")

        try:
            invoice = Invoice.objects.get(id=invoice_id)
        except Invoice.DoesNotExist:
            raise NotFound("Invoice not found.")

        if not invoice.is_finalized:
            return Response({"result_flag": False}, status=status.HTTP_400_BAD_REQUEST)

        try:
            pdf = generate_invoice_pdf(invoice)
        except Exception as e:
            logger.error(f"Error generating PDF for invoice {invoice_id}: {e}")
            return Response({"detail": "Error generating PDF."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        notify_invoice_status_update.delay(invoice_id)

        return Response(pdf, content_type='application/pdf', status=status.HTTP_200_OK)