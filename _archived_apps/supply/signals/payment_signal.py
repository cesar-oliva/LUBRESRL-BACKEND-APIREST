# apps/supply/signals/payment_signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from apps.supply.models.payment_model import Payment
from apps.supply.services.withholding_service import create_or_update_payment_withholdings_and_documents

@receiver(post_save, sender=Payment)
def payment_post_save_generate_withholdings(sender, instance: Payment, created, **kwargs):
    if not instance.supplier_id:
        return
    if instance.amount is None and instance.taxable_base is None:
        return
    create_or_update_payment_withholdings_and_documents(instance.id)