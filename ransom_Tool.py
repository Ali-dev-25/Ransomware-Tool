
"""
Security Tool / App Locker
--------------------------
هذا السكربت يراقب العمليات الجارية في النظام.
عند اكتشاف تشغيل برنامج محدد (مثل الرسام)، يقوم بفتح شاشة قفل
تمنع المستخدم من العمل حتى يتم إدخال كلمة المرور الصحيحة.
"""

import os
import time
import threading
import tkinter as tk
from tkinter import messagebox

# --- إعدادات البرنامج ---
TARGET_PROCESS = "mspaint.exe"
PASSWORD = "12345"             
BACKGROUND_COLOR = "black"      

# متغيرات التحكم
is_locked = False
root = None

def on_closing():
    """
    وظيفة لمنع إغلاق النافذة بالطرق التقليدية (زر X).
    تظهر رسالة تحذيرية بدلاً من الإغلاق.
    """
    messagebox.showwarning('Security Alert', 'You cannot close this program until you enter the password!')

def check_password(entry_field):
    """
    التحقق من صحة كلمة المرور المدخلة.
    """
    global is_locked, root
    user_input = entry_field.get()

    if user_input == PASSWORD:
        is_locked = False
        if root:
            os.system(f"taskkill /f /im {TARGET_PROCESS}")
        if root:
            root.destroy()
            is_locked = False
            root.destroy()  
    else:
        
        messagebox.showerror('Access Denied', 'Wrong Password! Application will be closed.')
        

def show_lock_screen():
    """
    إنشاء وعرض واجهة القفل بملء الشاشة.
    يتم تعطيل خيارات التصغير والإغلاق لضمان عدم تجاوز الحماية.
    """
    global root, is_locked
    if is_locked:
        return
    is_locked = True
    root = tk.Tk()
    
    # --- إعدادات النافذة ---
    root.title("Security Lock")
    root.attributes("-fullscreen", True)  
    root.attributes("-topmost", True)     
    root.resizable(False, False)          
    root.configure(bg=BACKGROUND_COLOR)
    
    # تعطيل زر الإغلاق الافتراضي
    root.protocol("WM_DELETE_WINDOW", on_closing)

    # --- عناصر الواجهة ---
    tk.Label(root, text="\n\n\n", bg=BACKGROUND_COLOR).pack()

    # رسالة التحذير
    warning_label = tk.Label(
        root, 
        text=" RESTRICTED ACCESS \nThis application is locked.", 
        fg="red", 
        bg=BACKGROUND_COLOR, 
        font=("Arial", 24, "bold")
    )
    warning_label.pack(pady=20)
    
    tk.Label(root, text="Enter Password:", fg="white", bg=BACKGROUND_COLOR, font=("Arial", 12)).pack()
    
    entry = tk.Entry(root, show='*', font=("Arial", 14))
    entry.pack(pady=5)
    
    login_btn = tk.Button(
        root, 
        text="Unlock", 
        command=lambda: check_password(entry), 
        bg="white", 
        fg="black", 
        font=("Arial", 12, "bold"),
        width=15
    )
    login_btn.pack(pady=20)

    # بدء الواجهة
    root.mainloop()

def monitor_process():
    """
    المراقبة المستمرة للنظام.
    تفحص العمليات كل ثانية، وإذا وجدت البرنامج المستهدف، تطلق شاشة القفل.
    """
    print(f"[*] Monitoring started for: {TARGET_PROCESS}")
    while True:
        try:
            process_list = os.popen('tasklist').read().lower()
            
            if TARGET_PROCESS.lower() in process_list:
                if not is_locked:
                    show_lock_screen()
            
            time.sleep(1) 
            
        except Exception as e:
            print(f"Error in monitoring: {e}")
            time.sleep(1)

def main():
    """
    نقطة انطلاق البرنامج.
    """
    monitor_thread = threading.Thread(target=monitor_process)
    monitor_thread.daemon = True 
    monitor_thread.start()

    # إبقاء البرنامج الرئيسي يعمل
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Program stopped by user.")

if __name__ == "__main__":
    main()