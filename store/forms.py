from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    """Beginner-friendly registration form backed by Django's User model."""

    email = forms.EmailField(
        required=False,
        help_text='Optional. Used for your account profile and order updates.',
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {
            'username': 'Choose a username (e.g. aarav_k)',
            'email': 'you@example.com (optional)',
            'password1': 'Create a strong password (8+ characters)',
            'password2': 'Re-enter your password to confirm',
        }
        for name, field in self.fields.items():
            field.widget.attrs.setdefault('class', 'form-input')
            if name in placeholders:
                field.widget.attrs.setdefault('placeholder', placeholders[name])


class StyledAuthenticationForm(AuthenticationForm):
    """Login form with consistent input styling and placeholders."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {
            'username': 'Enter your username',
            'password': 'Enter your password',
        }
        for name, field in self.fields.items():
            field.widget.attrs.setdefault('class', 'form-input')
            if name in placeholders:
                field.widget.attrs.setdefault('placeholder', placeholders[name])


class AddToCartForm(forms.Form):
    """Server-side validation for adding a product quantity to the cart."""

    quantity = forms.IntegerField(
        min_value=1,
        max_value=99,
        initial=1,
        widget=forms.NumberInput(
            attrs={'class': 'form-input qty-input', 'min': 1, 'max': 99, 'placeholder': '1'}
        ),
    )


class UpdateCartQuantityForm(forms.Form):
    """Server-side validation for updating cart item quantity (0 removes item)."""

    quantity = forms.IntegerField(
        min_value=0,
        max_value=99,
        widget=forms.NumberInput(
            attrs={'class': 'form-input qty-input', 'min': 0, 'max': 99, 'placeholder': '1'}
        ),
    )


class CheckoutForm(forms.Form):
    """Checkout form with structured address fields, placeholders, and location suggestions."""

    full_name = forms.CharField(
        max_length=120,
        label='Recipient Name',
        widget=forms.TextInput(
            attrs={'class': 'form-input', 'placeholder': 'e.g. Aarav Sharma'}
        ),
    )
    door_address = forms.CharField(
        max_length=120,
        label='Door Address / Flat / House No.',
        widget=forms.TextInput(
            attrs={'class': 'form-input', 'placeholder': 'e.g. Door No. 14-B, Flat 302'}
        ),
    )
    street = forms.CharField(
        max_length=180,
        label='Street / Road / Locality',
        widget=forms.TextInput(
            attrs={'class': 'form-input', 'placeholder': 'e.g. 100 Feet Road, Indiranagar'}
        ),
    )
    state = forms.CharField(
        max_length=100,
        label='State',
        widget=forms.TextInput(
            attrs={
                'class': 'form-input',
                'placeholder': 'Select or type state (e.g. Tamil Nadu, Karnataka)',
                'list': 'state-options',
                'autocomplete': 'off',
            }
        ),
    )
    district = forms.CharField(
        max_length=100,
        label='District',
        widget=forms.TextInput(
            attrs={
                'class': 'form-input',
                'placeholder': 'Select or type district (e.g. Chennai, Pune)',
                'list': 'district-options',
                'autocomplete': 'off',
            }
        ),
    )
    city = forms.CharField(
        max_length=100,
        label='City / Town',
        widget=forms.TextInput(
            attrs={
                'class': 'form-input',
                'placeholder': 'Select or type city (e.g. Bengaluru, Coimbatore)',
                'list': 'city-options',
                'autocomplete': 'off',
            }
        ),
    )
    postal_code = forms.CharField(
        max_length=20,
        label='Postal / PIN Code',
        widget=forms.TextInput(
            attrs={'class': 'form-input', 'placeholder': 'e.g. 560038'}
        ),
    )
    order_note = forms.CharField(
        max_length=255,
        required=False,
        label='Order Note (Optional)',
        widget=forms.TextInput(
            attrs={
                'class': 'form-input',
                'placeholder': 'e.g. Call on arrival or leave at reception',
            }
        ),
    )
