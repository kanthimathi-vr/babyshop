# myapp/forms.py
from django import forms
from .models import Item, Category

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['title', 'category']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

from django import forms

class CheckoutForm(forms.Form):
    first_name = forms.CharField(label='First Name', max_length=100, required=True)
    company_name = forms.CharField(label='Company Name', max_length=100, required=False)
    street_address = forms.CharField(label='Street Address', max_length=255, required=True)
    apartment = forms.CharField(label='Apartment, Floor, etc (Optional)', max_length=255, required=False)
    city = forms.CharField(label='Tower/City', max_length=100, required=True)
    phone = forms.CharField(label='Phone Number', max_length=20, required=True)
    email = forms.EmailField(label='Email Address', required=True)
    save_info = forms.BooleanField(label='Save this information for faster check-out next time', required=False)
    payment_method = forms.ChoiceField(
        label='Payment Method',
        choices=[
            ('gpay', 'Google Pay'),
            ('applepay', 'Apple Pay'),
            ('amazon', 'Amazon'),
            ('paypal', 'PayPal'),
            ('mastercard', 'Mastercard'),
            ('cod', 'Cash on delivery'),
            # Add more if you want
        ],
        widget=forms.RadioSelect,
        initial='cod'
    )


from django import forms
from .models import Item, Category

SUBJECT_CHOICES = [
    ('general', 'General Inquiry'),
    ('call', 'Call Request'),
    ('complaint', 'Complaint'),
    ('info', 'Information'),
]

class ContactForm(forms.Form):
    first_name = forms.CharField(label='First Name', max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-control border-0 border-bottom border-info rounded-0'
    }))
    last_name = forms.CharField(label='Last Name', max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-control border-0 border-bottom border-info rounded-0'
    }))
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={
        'class': 'form-control border-0 border-bottom border-info rounded-0'
    }))
    phone = forms.CharField(label='Phone Number', max_length=20, widget=forms.TextInput(attrs={
        'class': 'form-control border-0 border-bottom border-info rounded-0'
    }))
    subject = forms.ChoiceField(
        choices=SUBJECT_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'})
    )
    message = forms.CharField(label='Message', widget=forms.Textarea(attrs={
        'class': 'form-control border-0 border-bottom border-info rounded-0',
        'placeholder': 'Write your message..',
        'rows': 3
    }))


class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['title', 'category']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class CheckoutForm(forms.Form):
    first_name = forms.CharField(label='First Name', max_length=100, required=True)
    company_name = forms.CharField(label='Company Name', max_length=100, required=False)
    street_address = forms.CharField(label='Street Address', max_length=255, required=True)
    apartment = forms.CharField(label='Apartment, Floor, etc (Optional)', max_length=255, required=False)
    city = forms.CharField(label='Tower/City', max_length=100, required=True)
    phone = forms.CharField(label='Phone Number', max_length=20, required=True)
    email = forms.EmailField(label='Email Address', required=True)
    save_info = forms.BooleanField(label='Save this information for faster check-out next time', required=False)
    payment_method = forms.ChoiceField(
        label='Payment Method',
        choices=[
            ('gpay', 'Google Pay'),
            ('applepay', 'Apple Pay'),
            ('amazon', 'Amazon'),
            ('paypal', 'PayPal'),
            ('mastercard', 'Mastercard'),
            ('cod', 'Cash on delivery'),
            # Add more if you want
        ],
        widget=forms.RadioSelect,
        initial='cod'
    )