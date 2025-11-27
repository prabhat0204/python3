from django.http import JsonResponse
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .models import Invoice
import logging

logger = logging.getLogger(__name__)

@method_decorator(login_required, name='dispatch')
class XeroView(View):
    def post(self, request):
        invoice_id = request.POST.get('invoice_id')
        if not invoice_id:
            return JsonResponse({'error': 'invoice_id is required'}, status=400)

        try:
            invoice = Invoice.objects.get(id=invoice_id)
            if not invoice.is_finalized:
                return JsonResponse({'error': 'Invoice is not finalized'}, status=404)

            self.build_invoice_for_xero(invoice)
            return JsonResponse({'message': 'Invoice processed successfully'}, status=200)

        except Invoice.DoesNotExist:
            return JsonResponse({'error': 'Invoice not found'}, status=404)
        except Exception as e:
            logger.error(f"Error processing invoice: {e}")
            return JsonResponse({'error': 'Internal Server Error'}, status=500)

    def build_invoice_for_xero(self, invoice):
        # Logic to build the invoice for Xero integration
        pass