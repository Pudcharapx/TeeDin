from pyexpat.errors import messages

from django.shortcuts import redirect, render
from django.contrib.auth import login

from myapp.forms import UserLoginForm, UserRegisterForm

# home page view
def home(request):
    return render(request, 'homepage.html')

# authentication views
def login_view(request):
    # 1. เช็คก่อนว่าถ้า User ล็อกอินอยู่แล้ว ให้เด้งไปหน้าแรกเลย จะได้ไม่ต้องล็อกอินซ้ำ
    if request.user.is_authenticated:
        return redirect('home') # *อย่าลืมเปลี่ยน 'home' เป็นชื่อ URL หน้าหลักของคุณนะครับ

    # 2. เมื่อมีการกดปุ่ม Submit (ส่งข้อมูลผ่าน POST)
    if request.method == 'POST':
        # AuthenticationForm ของ Django ต้องการ request ใส่เข้าไปด้วย
        form = UserLoginForm(request, data=request.POST)
        
        if form.is_valid():
            # ดึงข้อมูล User ที่ผ่านการตรวจสอบแล้ว
            user = form.get_user()
            
            # สั่งให้ User ล็อกอินเข้าสู่ระบบ
            login(request, user)
            
            # 3. จัดการระบบ "Keep me signed in for 30 days" (Remember Me)
            remember_me = form.cleaned_data.get('remember_me')
            if remember_me:
                # ถ้าติ๊กถูก: ตั้งค่า Session ให้หมดอายุใน 30 วัน (หน่วยเป็นวินาที)
                # 30 วัน * 24 ชั่วโมง * 60 นาที * 60 วินาที = 2,592,000 วินาที
                request.session.set_expiry(2592000)
            else:
                # ถ้าไม่ติ๊ก: ตั้งค่าเป็น 0 คือเมื่อปิดเบราว์เซอร์ Session จะหายไปทันที (ต้องล็อกอินใหม่รอบหน้า)
                request.session.set_expiry(0)
            
            # ส่งข้อความต้อนรับและ Redirect กลับไปหน้าหลัก
            messages.success(request, f"Welcome back, {user.email}!")
            return redirect('home') 
        else:
            # ถ้าข้อมูลผิด (เช่น รหัสผ่านไม่ถูกต้อง)
            messages.error(request, "Invalid email or password. Please try again.")
            
    # ถ้าเป็นการเปิดหน้าเว็บเข้ามาเฉยๆ (GET request) ให้แสดงฟอร์มเปล่า
    else:
        form = UserLoginForm()

    # ส่งตัวแปร form ไปให้ไฟล์ HTML ของคุณ (เช่น login.html)
    return render(request, 'login.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home') # ถ้าล็อกอินอยู่แล้วไม่ให้เข้าหน้าสมัครสมาชิก

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save() # บันทึกผู้ใช้ลงฐานข้อมูล (เข้ารหัสรหัสผ่านเรียบร้อยใน forms.py)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login') # สมัครเสร็จ เด้งไปหน้าเข้าสู่ระบบ
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegisterForm()

    return render(request, 'register.html', {'form': form})