from django import forms

from .models import MONTH_CHOICES, Enquiry


class EnquiryForm(forms.ModelForm):
    travel_month = forms.ChoiceField(
        choices=[("", "Preferred month (optional)")] + MONTH_CHOICES,
        required=False,
    )

    class Meta:
        model = Enquiry
        fields = ["name", "email", "phone", "travel_month", "guests", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "+1 555 234 5678 (optional)"}),
            "guests": forms.NumberInput(attrs={"min": 1, "max": 20}),
            "message": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Tell us your preferred dates, group size, or questions...",
                }
            ),
        }

    def clean_guests(self):
        guests = self.cleaned_data.get("guests")
        if guests is None or guests < 1 or guests > 30:
            raise forms.ValidationError("Please enter between 1 and 30 guests.")
        return guests
