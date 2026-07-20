import json
import os
from datetime import datetime
from typing import List, Dict, Tuple


class CurrencyConverter:
    """برنامج متقدم لتحويل العملات"""

    def __init__(self):
        self.history_file = "conversion_history.json"
        self.favorites_file = "favorite_rates.json"
        self.conversion_history: List[Dict] = []
        self.favorite_rates: Dict = {}
        self.load_data()

    def load_data(self):
        """تحميل البيانات المحفوظة"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.conversion_history = json.load(f)
            except:
                self.conversion_history = []

        if os.path.exists(self.favorites_file):
            try:
                with open(self.favorites_file, 'r', encoding='utf-8') as f:
                    self.favorite_rates = json.load(f)
            except:
                self.favorite_rates = {}

    def save_data(self):
        """حفظ البيانات"""
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(self.conversion_history, f, ensure_ascii=False, indent=2)

        with open(self.favorites_file, 'w', encoding='utf-8') as f:
            json.dump(self.favorite_rates, f, ensure_ascii=False, indent=2)

    def convert_dinare_to_dollar(self, amount: float, exchange_rate: float) -> float:
        """تحويل من دينار الى دولار"""
        return amount * exchange_rate

    def convert_dollar_to_dinare(self, amount: float, exchange_rate: float) -> float:
        """تحويل من دولار الى دينار"""
        return amount / exchange_rate

    def convert_multiple(self, amount: float, exchange_rate: float) -> Dict:
        """تحويل لعملات متعددة"""
        return {
            'dollar': self.convert_dinare_to_dollar(amount, exchange_rate),
            'dinar': amount,
            'euro': amount * exchange_rate * 0.92,  # تقريبي
            'pound': amount * exchange_rate * 0.79,  # تقريبي
            'riyal_saudi': amount * exchange_rate * 3.75,  # تقريبي
        }

    def add_to_history(self, from_curr: str, to_curr: str, amount: float,
                       result: float, rate: float):
        """إضافة عملية تحويل للسجل"""
        record = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'from': from_curr,
            'to': to_curr,
            'amount': amount,
            'result': round(result, 2),
            'rate': rate
        }
        self.conversion_history.append(record)
        self.save_data()

    def add_favorite_rate(self, name: str, rate: float):
        """حفظ سعر صرف مفضل"""
        self.favorite_rates[name] = rate
        self.save_data()

    def get_valid_input(self, prompt: str) -> float:
        """الحصول على إدخال صحيح"""
        while True:
            try:
                value = float(input(prompt))
                if value < 0:
                    print("❌ الرجاء إدخال رقم موجب!")
                    continue
                return value
            except ValueError:
                print("❌ إدخال غير صحيح! الرجاء إدخال رقم")

    def get_positive_int(self, prompt: str) -> int:
        """الحصول على رقم صحيح موجب"""
        while True:
            try:
                value = int(input(prompt))
                if value < 0:
                    print("❌ الرجاء إدخال رقم موجب!")
                    continue
                return value
            except ValueError:
                print("❌ إدخال غير صحيح! الرجاء إدخال رقم صحيح")

    def display_main_menu(self):
        """عرض القائمة الرئيسية"""
        print("\n" + "=" * 60)
        print("           🏦 برنامج تحويل العملات المتقدم 🏦")
        print("=" * 60)
        print("1️⃣  تحويل من دينار الى دولار")
        print("2️⃣  تحويل من دولار الى دينار")
        print("3️⃣  تحويل لعملات متعددة")
        print("4️⃣  عرض السجل الكامل")
        print("5️⃣  إحصائيات التحويلات")
        print("6️⃣  إدارة أسعار الصرف المفضلة")
        print("7️⃣  حساب متقدم")
        print("8️⃣  حذف السجل")
        print("9️⃣  خروج")
        print("=" * 60)

    def dinare_to_dollar(self):
        """تحويل من دينار الى دولار"""
        print("\n" + "-" * 60)
        print("🔄 تحويل من دينار الى دولار")
        print("-" * 60)
        amount = self.get_valid_input("ادخل المبلغ بالدينار: ")
        rate = self.get_valid_input("ادخل سعر الصرف: ")
        result = self.convert_dinare_to_dollar(amount, rate)
        self.add_to_history("دينار", "دولار", amount, result, rate)
        print(f"\n✅ النتيجة: {amount} دينار = {result:.2f} دولار")

    def dollar_to_dinare(self):
        """تحويل من دولار الى دينار"""
        print("\n" + "-" * 60)
        print("🔄 تحويل من دولار الى دينار")
        print("-" * 60)
        amount = self.get_valid_input("ادخل المبلغ بالدولار: ")
        rate = self.get_valid_input("ادخل سعر الصرف: ")
        result = self.convert_dollar_to_dinare(amount, rate)
        self.add_to_history("دولار", "دينار", amount, result, rate)
        print(f"\n✅ النتيجة: {amount} دولار = {result:.2f} دينار")

    def multi_currency_conversion(self):
        """تحويل لعملات متعددة"""
        print("\n" + "-" * 60)
        print("💱 تحويل لعملات متعددة")
        print("-" * 60)
        amount = self.get_valid_input("ادخل المبلغ بالدينار: ")
        rate = self.get_valid_input("ادخل سعر الصرف (دينار/دولار): ")
        results = self.convert_multiple(amount, rate)

        print(f"\n{'المبلغ:'} {amount} دينار عراقي")
        print(f"{'الدولار الأمريكي:'} ${results['dollar']:.2f}")
        print(f"{'اليورو:'} €{results['euro']:.2f}")
        print(f"{'الجنيه الاسترليني:'} £{results['pound']:.2f}")
        print(f"{'الريال السعودي:'} ﷼ {results['riyal_saudi']:.2f}")

    def show_full_history(self):
        """عرض السجل الكامل"""
        print("\n" + "-" * 60)
        print("📊 السجل الكامل للتحويلات")
        print("-" * 60)

        if not self.conversion_history:
            print("❌ لا توجد عمليات سابقة")
            return

        for i, record in enumerate(self.conversion_history, 1):
            print(f"\n{i}. التاريخ: {record['timestamp']}")
            print(f"   من: {record['from']} ← إلى: {record['to']}")
            print(f"   المبلغ: {record['amount']} → النتيجة: {record['result']}")
            print(f"   سعر الصرف: {record['rate']}")

    def show_statistics(self):
        """عرض الإحصائيات"""
        print("\n" + "-" * 60)
        print("📈 إحصائيات التحويلات")
        print("-" * 60)

        if not self.conversion_history:
            print("❌ لا توجد بيانات للإحصاء")
            return

        total_conversions = len(self.conversion_history)
        total_amount = sum(r['amount'] for r in self.conversion_history)
        avg_rate = sum(r['rate'] for r in self.conversion_history) / total_conversions

        dinare_to_dollar = sum(1 for r in self.conversion_history if r['from'] == 'دينار')
        dollar_to_dinare = sum(1 for r in self.conversion_history if r['from'] == 'دولار')

        print(f"\n📌 إجمالي التحويلات: {total_conversions}")
        print(f"💰 إجمالي المبالغ: {total_amount:.2f}")
        print(f"📊 متوسط سعر الصرف: {avg_rate:.2f}")
        print(f"🔄 تحويلات من دينار لدولار: {dinare_to_dollar}")
        print(f"🔄 تحويلات من دولار لدينار: {dollar_to_dinare}")

    def manage_favorites(self):
        """إدارة أسعار الصرف المفضلة"""
        while True:
            print("\n" + "-" * 60)
            print("⭐ إدارة الأسعار المفضلة")
            print("-" * 60)
            print("1. إضافة سعر جديد")
            print("2. عرض الأسعار المفضلة")
            print("3. استخدام سعر مفضل")
            print("4. حذف سعر مفضل")
            print("5. العودة")

            choice = input("\nاختر (1-5): ").strip()

            if choice == "1":
                name = input("ادخل اسم السعر (مثل: سعر اليوم): ").strip()
                rate = self.get_valid_input("ادخل قيمة سعر الصرف: ")
                self.add_favorite_rate(name, rate)
                print(f"✅ تم حفظ السعر: {name} = {rate}")

            elif choice == "2":
                if self.favorite_rates:
                    print("\n⭐ الأسعار المفضلة:")
                    for name, rate in self.favorite_rates.items():
                        print(f"  • {name}: {rate}")
                else:
                    print("❌ لا توجد أسعار مفضلة")

            elif choice == "3":
                if self.favorite_rates:
                    print("\nاختر سعر:")
                    for i, (name, rate) in enumerate(self.favorite_rates.items(), 1):
                        print(f"{i}. {name}: {rate}")
                    idx = self.get_positive_int("ادخل الرقم: ") - 1
                    if 0 <= idx < len(self.favorite_rates):
                        rate = list(self.favorite_rates.values())[idx]
                        amount = self.get_valid_input("ادخل المبلغ: ")
                        result = self.convert_dinare_to_dollar(amount, rate)
                        print(f"✅ {amount} دينار = {result:.2f} دولار")
                    else:
                        print("❌ اختيار غير صحيح")
                else:
                    print("❌ لا توجد أسعار مفضلة")

            elif choice == "4":
                if self.favorite_rates:
                    print("\nاختر سعر للحذف:")
                    for i, name in enumerate(self.favorite_rates.keys(), 1):
                        print(f"{i}. {name}")
                    idx = self.get_positive_int("ادخل الرقم: ") - 1
                    if 0 <= idx < len(self.favorite_rates):
                        key = list(self.favorite_rates.keys())[idx]
                        del self.favorite_rates[key]
                        self.save_data()
                        print(f"✅ تم حذف: {key}")
                    else:
                        print("❌ اختيار غير صحيح")
                else:
                    print("❌ لا توجد أسعار مفضلة")

            elif choice == "5":
                break
            else:
                print("❌ اختيار غير صحيح!")

    def advanced_calculation(self):
        """حسابات متقدمة"""
        print("\n" + "-" * 60)
        print("🧮 الحسابات المتقدمة")
        print("-" * 60)
        print("1. حساب العمولة")
        print("2. حساب معدل التحويل")
        print("3. مقارنة أسعار متعددة")
        print("4. العودة")

        choice = input("\nاختر (1-4): ").strip()

        if choice == "1":
            amount = self.get_valid_input("ادخل المبلغ: ")
            rate = self.get_valid_input("ادخل سعر الصرف: ")
            commission = float(input("ادخل نسبة العمولة (%): "))
            result = self.convert_dinare_to_dollar(amount, rate)
            commission_amount = result * (commission / 100)
            final_result = result - commission_amount
            print(f"\n📌 المبلغ الأصلي: {result:.2f} دولار")
            print(f"💸 العمولة ({commission}%): {commission_amount:.2f} دولار")
            print(f"✅ المبلغ النهائي: {final_result:.2f} دولار")

        elif choice == "2":
            old_amount = self.get_valid_input("ادخل المبلغ السابق: ")
            new_amount = self.get_valid_input("ادخل المبلغ الجديد: ")
            change_rate = ((new_amount - old_amount) / old_amount) * 100
            print(f"\n📊 معدل التغير: {change_rate:.2f}%")
            if change_rate > 0:
                print("📈 ارتفاع")
            else:
                print("📉 انخفاض")

        elif choice == "3":
            amount = self.get_valid_input("ادخل المبلغ: ")
            rates = []
            num_rates = self.get_positive_int("كم عدد الأسعار التي تريد مقارنتها: ")
            for i in range(num_rates):
                rate = self.get_valid_input(f"ادخل السعر {i + 1}: ")
                rates.append(rate)

            print(f"\n📊 المقارنة:")
            for i, rate in enumerate(rates, 1):
                result = self.convert_dinare_to_dollar(amount, rate)
                print(f"  السعر {i}: {rate} → {result:.2f} دولار")

        elif choice == "4":
            return
        else:
            print("❌ اختيار غير صحيح!")

    def clear_history(self):
        """حذف السجل"""
        confirm = input("\n⚠️ هل تريد حذف جميع السجلات؟ (نعم/لا): ").strip().lower()
        if confirm == 'نعم' or confirm == 'yes' or confirm == 'y':
            self.conversion_history = []
            self.save_data()
            print("✅ تم حذف السجل بنجاح")
        else:
            print("❌ تم الإلغاء")

    def run(self):
        """تشغيل البرنامج الرئيسي"""
        while True:
            self.display_main_menu()
            choice = input("\nاختر رقم العملية (1-9): ").strip()

            if choice == "1":
                self.dinare_to_dollar()
            elif choice == "2":
                self.dollar_to_dinare()
            elif choice == "3":
                self.multi_currency_conversion()
            elif choice == "4":
                self.show_full_history()
            elif choice == "5":
                self.show_statistics()
            elif choice == "6":
                self.manage_favorites()
            elif choice == "7":
                self.advanced_calculation()
            elif choice == "8":
                self.clear_history()
            elif choice == "9":
                print("\n👋 شكراً لاستخدام البرنامج! وداعاً 👋")
                break
            else:
                print("❌ اختيار غير صحيح! الرجاء إدخال رقم من 1 إلى 9")


def main():
    """البرنامج الرئيسي"""
    converter = CurrencyConverter()
    converter.run()


if __name__ == '__main__':
    main()
