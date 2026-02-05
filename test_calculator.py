"""
برنامج اختبار وحدة (Unit Test) لآلة الحاسبة
يطبق مفاهيم اختبار البرمجيات في هندسة البرمجيات
"""

import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """فئة اختبار آلة الحاسبة"""
    
    def setUp(self):
        """تهيئة كائن الآلة الحاسبة قبل كل اختبار"""
        self.calc = Calculator()
    
    def test_add(self):
        """اختبار عملية الجمع"""
        self.assertEqual(self.calc.add(5, 3), 8)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)
        self.assertEqual(self.calc.add(2.5, 3.5), 6.0)
        self.assertEqual(self.calc.add(-5, -3), -8)
    
    def test_subtract(self):
        """اختبار عملية الطرح"""
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(5, 10), -5)
        self.assertEqual(self.calc.subtract(0, 0), 0)
        self.assertEqual(self.calc.subtract(3.5, 1.5), 2.0)
        self.assertEqual(self.calc.subtract(-5, -3), -2)
    
    def test_multiply(self):
        """اختبار عملية الضرب"""
        self.assertEqual(self.calc.multiply(4, 3), 12)
        self.assertEqual(self.calc.multiply(-4, 3), -12)
        self.assertEqual(self.calc.multiply(0, 5), 0)
        self.assertEqual(self.calc.multiply(2.5, 4), 10.0)
        self.assertEqual(self.calc.multiply(-2, -3), 6)
    
    def test_divide(self):
        """اختبار عملية القسمة"""
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(9, 3), 3)
        self.assertEqual(self.calc.divide(5, 2), 2.5)
        self.assertEqual(self.calc.divide(-10, 2), -5)
        
        # اختبار القسمة على صفر
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)
    
    def test_power(self):
        """اختبار عملية الأس"""
        self.assertEqual(self.calc.power(2, 3), 8)
        self.assertEqual(self.calc.power(5, 0), 1)
        self.assertEqual(self.calc.power(4, 0.5), 2.0)
        self.assertEqual(self.calc.power(3, -1), 1/3)
        self.assertEqual(self.calc.power(10, 2), 100)
    
    def test_modulus(self):
        """اختبار عملية الباقي"""
        self.assertEqual(self.calc.modulus(10, 3), 1)
        self.assertEqual(self.calc.modulus(15, 5), 0)
        self.assertEqual(self.calc.modulus(7, 2), 1)
        self.assertEqual(self.calc.modulus(-10, 3), 2)  # في بايثون، -10 % 3 = 2
        
        # اختبار الباقي عند القسمة على صفر
        with self.assertRaises(ValueError):
            self.calc.modulus(10, 0)
    
    def test_edge_cases(self):
        """اختبار الحالات الخاصة والحدودية"""
        # أعداد كبيرة
        self.assertEqual(self.calc.add(1e10, 1e10), 2e10)
        
        # أعداد صغيرة جداً
        self.assertEqual(self.calc.multiply(1e-10, 1e-10), 1e-20)
        
        # اختبار الدقة في العمليات العشرية
        result = self.calc.divide(1, 3)
        self.assertAlmostEqual(result, 0.3333333333333333, places=10)


def run_all_tests():
    """تشغيل جميع الاختبارات وعرض النتائج"""
    print("=" * 60)
    print("بدء اختبارات وحدة آلة الحاسبة")
    print("=" * 60)
    
    # إنشاء كائن TestSuite وإضافة الاختبارات
    suite = unittest.TestLoader().loadTestsFromTestCase(TestCalculator)
    
    # تشغيل الاختبارات وعرض النتائج
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("=" * 60)
    print("ملخص النتائج:")
    print(f"عدد الاختبارات التي تم تشغيلها: {result.testsRun}")
    print(f"عدد الاختبارات الفاشلة: {len(result.failures)}")
    print(f"عدد الاختبارات التي بها أخطاء: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("جميع الاختبارات ناجحة! ✓")
    else:
        print("بعض الاختبارات فشلت! ✗")
        
        # عرض تفاصيل الاختبارات الفاشلة
        if result.failures:
            print("\nتفاصيل الاختبارات الفاشلة:")
            for test, traceback in result.failures:
                print(f"\n{test}:")
                print(traceback)
        
        # عرض تفاصيل الاختبارات التي بها أخطاء
        if result.errors:
            print("\nتفاصيل الاختبارات التي بها أخطاء:")
            for test, traceback in result.errors:
                print(f"\n{test}:")
                print(traceback)
    
    print("=" * 60)


if __name__ == "__main__":
    run_all_tests()