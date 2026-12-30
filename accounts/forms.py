from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm

User = get_user_model()


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Username yoki email', widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'username'}))
    password = forms.CharField(label='Parol', widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Parol'}))


class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(label='Parol', widget=forms.PasswordInput(attrs={'class': 'form-input'}))
    password2 = forms.CharField(label='Parolni tasdiqlash', widget=forms.PasswordInput(attrs={'class': 'form-input'}))

    class Meta:
        model = User
        fields = ['full_name', 'username', 'email', 'phone']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ism familiya'}),
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'username'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+998...'}),
        }

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password1')
        p2 = cleaned.get('password2')
        if p1 and p2 and p1 != p2:
            self.add_error('password2', 'Parollar mos kelmadi.')
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['full_name', 'handle', 'email']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'handle': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '@ism_familiya'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'email@example.com'}),
        }

    def clean_full_name(self):
        full_name = (self.cleaned_data.get('full_name') or '').strip()
        if not full_name:
            raise forms.ValidationError("To'liq ism-familiya kiritilishi shart.")
        return full_name

    def clean_handle(self):
        handle = (self.cleaned_data.get('handle') or '').strip()
        if not handle:
            return self.instance.handle
        qs = User.objects.filter(handle__iexact=handle).exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('Bu foydalanuvchi nomi (handle) allaqachon band.')
        return handle

    def clean_email(self):
        email = (self.cleaned_data.get('email') or '').strip()
        if not email:
            return None
        qs = User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('Bu elektron pochta allaqachon ro‘yxatdan o‘tgan.')
        return email


class CustomPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-input'
