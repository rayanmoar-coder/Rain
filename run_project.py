"""
برنامج لتنفيذ المشروع كاملاً
"""

import subprocess
import sys
import os


def main():
    """الدالة الرئيسية لتشغيل المشروع"""
    print("=" * 60)
    print("مشروع آلة الحاسبة مع اختبارات الوحدة")
    print("تطبيق مفاهيم هندسة البرمجيات")
    print("=" * 60)
    
    while True:
        print("\nالرجاء اختيار أحد الخيارات:")
        print("1. تشغيل آلة الحاسبة")
        print("2. تشغيل اختبارات الوحدة")
        print("3. تشغيل آلة الحاسبة ثم الاختبارات")
        print("4. الخروج")
        
        choice = input("\nاختر رقم الخيار (1-4): ").strip()
        
        if choice == '1':
            print("\n" + "=" * 40)
            print("تشغيل آلة الحاسبة...")
            print("=" * 40)
            
            # استيراد وتشغيل الآلة الحاسبة
            from calculator import run_calculator
            run_calculator()
            
        elif choice == '2':
            print("\n" + "=" * 40)
            print("تشغيل اختبارات الوحدة...")
            print("=" * 40)
            
            # تشغيل الاختبارات
            subprocess.run([sys.executable, "test_calculator.py"])
            
        elif choice == '3':
            print("\n" + "=" * 40)
            print("تشغيل آلة الحاسبة...")
            print("=" * 40)
            
            # تشغيل الآلة الحاسبة
            from calculator import run_calculator
            run_calculator()
            
            print("\n" + "=" * 40)
            print("تشغيل اختبارات الوحدة...")
            print("=" * 40)
            
            # تشغيل الاختبارات
            subprocess.run([sys.executable, "test_calculator.py"])
            
        elif choice == '4':
            print("\nشكرًا لك، إلى اللقاء!")
            break
            
        else:
            print("الرجاء اختيار رقم صحيح بين 1 و 4")


if __name__ == "__main__":
    main()