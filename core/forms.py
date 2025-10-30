from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit


SUBJECT_CHOICES = [
    ('', 'Selecciona un asunto'),
    ('membership', 'Membresías'),
    ('classes', 'Clases'),
    ('schedule', 'Horarios'),
    ('general', 'Información General'),
    ('other', 'Otro'),
]

CONTACT_CHOICES = [
    ('email', 'Email'),
    ('phone', 'Teléfono'),
    ('whatsapp', 'WhatsApp'),
]


class ContactForm(forms.Form):
    """Formulario de contacto usando crispy-forms"""
    name = forms.CharField(
        max_length=100,
        label='Nombre Completo',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    
    phone = forms.CharField(
        max_length=20,
        label='Teléfono',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    subject = forms.ChoiceField(
        choices=SUBJECT_CHOICES,
        label='Asunto',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    message = forms.CharField(
        label='Mensaje',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    
    preferred_contact = forms.ChoiceField(
        choices=CONTACT_CHOICES,
        label='Forma de Contacto Preferida',
        widget=forms.RadioSelect(),
        initial='email'
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            'name',
            'email',
            'phone',
            'subject',
            'message',
            'preferred_contact',
            Submit('submit', 'Enviar Mensaje', css_class='btn btn-primary')
        )

