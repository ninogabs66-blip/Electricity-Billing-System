from django import forms

from .models import Customer, MeterReading, Bill, Payment


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "account_number",
            "full_name",
            "address",
            "contact_number",
            "email",
            "is_active",
        ]
        labels = {
            "is_active": "Is active",
        }
        widgets = {
            "account_number": forms.TextInput(
                attrs={"placeholder": "e.g. ACC-001"}
            ),
            "full_name": forms.TextInput(
                attrs={"placeholder": "e.g. Juan D. Cruz"}
            ),
            "address": forms.Textarea(
                attrs={
                    "placeholder": "House no., street, barangay, city",
                    "rows": 5,
                }
            ),
            "contact_number": forms.TextInput(
                attrs={"placeholder": "e.g. 09171234567"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "Optional"}
            ),
            "is_active": forms.CheckboxInput(),
        }


class MeterReadingForm(forms.ModelForm):
    class Meta:
        model = MeterReading
        fields = [
            "customer",
            "previous_reading",
            "present_reading",
            "reading_date",
            "period",
        ]


class BillForm(forms.ModelForm):
    class Meta:
        model = Bill
        fields = ["reading", "rate_per_kwh", "due_date"]


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            "bill",
            "amount",
            "reference_number",
            "payment_date",
            "notes",
        ]
