"""
برنامج آلة حاسبة بسيط يدعم العمليات الأساسية
تم إنشاؤه لتطبيق مفاهيم هندسة البرمجيات
"""

class Calculator:
    """فئة آلة الحاسبة التي تحتوي على العمليات الحسابية الأساسية"""
    
    def add(self, a, b):
        """جمع عددين"""
        return a + b
    
    def subtract(self, a, b):
        """طرح عددين"""
        return a - b
    
    def multiply(self, a, b):
        """ضرب عددين"""
        return a * b
    
    def divide(self, a, b):
        """قسمة عددين"""
        if b == 0:
            raise ValueError("لا يمكن القسمة على صفر")
        return a / b
    
    def power(self, a, b):
        """الأس (الرفع إلى قوة)"""
        return a ** b
    
    def modulus(self, a, b):
        """الباقي من القسمة"""
        if b == 0:
            raise ValueError("لا يمكن القسمة على صفر")
        return a % b


def run_calculator():
    """تشغيل واجهة الآلة الحاسبة في الوضع التفاعلي"""
    calc = Calculator()
    
    print("=" * 50)
    print("مرحبًا بك في آلة الحاسبة البسيطة")
    print("=" * 50)
    print("العمليات المتاحة:")
    print("1. الجمع (+)")
    print("2. الطرح (-)")
    print("3. الضرب (*)")
    print("4. القسمة (/)")
    print("5. الأس (^)")
    print("6. الباقي (%)")
    print("7. الخروج")
    print("=" * 50)
    
    while True:
        try:
            operation = input("\nاختر العملية (1-7): ").strip()
            
            if operation == '7':
                print("\nشكرًا لاستخدامك آلة الحاسبة. إلى اللقاء!")
                break
            
            if operation not in ['1', '2', '3', '4', '5', '6']:
                print("الرجاء اختيار رقم صحيح من 1 إلى 7")
                continue
            
            try:
                num1 = float(input("أدخل الرقم الأول: "))
                num2 = float(input("أدخل الرقم الثاني: "))
            except ValueError:
                print("الرجاء إدخال أرقام صحيحة")
                continue
            
            result = None
            operation_name = ""
            
            if operation == '1':
                result = calc.add(num1, num2)
                operation_name = "الجمع"
                operator = "+"
            elif operation == '2':
                result = calc.subtract(num1, num2)
                operation_name = "الطرح"
                operator = "-"
            elif operation == '3':
                result = calc.multiply(num1, num2)
                operation_name = "الضرب"
                operator = "*"
            elif operation == '4':
                try:
                    result = calc.divide(num1, num2)
                    operation_name = "القسمة"
                    operator = "/"
                except ValueError as e:
                    print(f"خطأ: {e}")
                    continue
            elif operation == '5':
                result = calc.power(num1, num2)
                operation_name = "الأس"
                operator = "^"
            elif operation == '6':
                try:
                    result = calc.modulus(num1, num2)
                    operation_name = "الباقي"
                    operator = "%"
                except ValueError as e:
                    print(f"خطأ: {e}")
                    continue
            
            print(f"\nنتيجة {operation_name}: {num1} {operator} {num2} = {result}")
            
        except KeyboardInterrupt:
            print("\n\nتم إيقاف البرنامج بواسطة المستخدم")
            break
        except Exception as e:
            print(f"حدث خطأ غير متوقع: {e}")


if __name__ == "__main__":
    run_calculator()