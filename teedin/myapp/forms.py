from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import CustomUser

class UserLoginForm(AuthenticationForm):
    # Field สำหรับ Email
    username = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={
            'class': 'w-full px-5 py-4 bg-surface-container-low border-none rounded-lg focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all duration-300 placeholder:text-outline-variant text-on-surface font-medium',
            'placeholder': 'name@luxury-estate.com',
            'id': 'email'
        })
    )
    
    # Field สำหรับ Password
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'w-full px-5 py-4 bg-surface-container-low border-none rounded-lg focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all duration-300 placeholder:text-outline-variant text-on-surface font-medium',
            'placeholder': '••••••••',
            'id': 'password'
        })
    )

    # Field สำหรับ Remember Me (Keep me signed in for 30 days)
    remember_me = forms.BooleanField(
        required=False,
        label="Keep me signed in for 30 days",
        widget=forms.CheckboxInput(attrs={
            'class': 'h-4 w-4 rounded border-outline-variant text-primary focus:ring-primary transition-all cursor-pointer',
            'id': 'remember'
        })
    )

class UserRegisterForm(forms.ModelForm):
    # ฟิลด์รหัสผ่านที่ต้องมี 2 ช่อง
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'w-full pl-12 pr-4 py-4 bg-surface-container-low border-none rounded-xl focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all placeholder:text-outline-variant text-primary font-medium',
            'placeholder': '••••••••',
            'id': 'password'
        })
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'w-full pl-12 pr-4 py-4 bg-surface-container-low border-none rounded-xl focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all placeholder:text-outline-variant text-primary font-medium',
            'placeholder': '••••••••',
            'id': 'confirm_password'
        })
    )
    # Checkbox ยอมรับเงื่อนไข
    terms = forms.BooleanField(
        required=True,
        error_messages={'required': 'You must agree to the Terms of Service and Privacy Policy.'},
        widget=forms.CheckboxInput(attrs={
            'class': 'w-5 h-5 text-secondary border-outline-variant rounded focus:ring-secondary cursor-pointer',
            'id': 'terms'
        })
    )

    class Meta:
        model = CustomUser
        fields = ['full_name', 'email', 'phone_number']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full pl-12 pr-4 py-4 bg-surface-container-low border-none rounded-xl focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all placeholder:text-outline-variant text-primary font-medium',
                'placeholder': 'Johnathan Doe',
                'id': 'full_name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full pl-12 pr-4 py-4 bg-surface-container-low border-none rounded-xl focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all placeholder:text-outline-variant text-primary font-medium',
                'placeholder': 'john@modernestate.com',
                'id': 'email'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full pl-12 pr-4 py-4 bg-surface-container-low border-none rounded-xl focus:ring-2 focus:ring-primary focus:bg-surface-container-lowest transition-all placeholder:text-outline-variant text-primary font-medium',
                'placeholder': '+1 (555) 000-0000',
                'id': 'phone'
            }),
        }

    # ฟังก์ชันตรวจสอบว่ารหัสผ่าน 2 ช่องตรงกันหรือไม่
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data

    # ฟังก์ชันสำหรับบันทึกข้อมูลและเข้ารหัสรหัสผ่าน
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"]) # เข้ารหัส Password
        if commit:
            user.save()
        return user