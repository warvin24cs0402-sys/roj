import time
import random
import requests

# روابط الـ API الخاصة بالسيرفر المركزي
GET_GATES_URL = "http://127.0.0.1:8000/api/admin/gates"
UPDATE_COUNT_URL = "http://127.0.0.1:8000/api/camera/gates"

def fetch_current_gates_from_server():
    """جلب بيانات البوابات الحالية من السيرفر لمعرفة حالتها الحالية"""
    try:
        response = requests.get(GET_GATES_URL)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"❌ فشل الاتصال بالسيرفر المركزي لجلب البيانات: {e}")
    return {}

def send_new_count_to_server(gate_id, count):
    """إرسال العدد الجديد المستخلص من الكاميرا إلى السيرفر عبر الـ API"""
    url = f"{UPDATE_COUNT_URL}/{gate_id}/count"
    payload = {"current_count": count}
    try:
        response = requests.put(url, json=payload)
        if response.status_code == 200:
            print(f"📡 [ذكاء اصطناعي] تم تحديث الكاميرا للبوابة ({gate_id}): العدد الحالي = {count} سيارات.")
        else:
            print(f"⚠️ خطأ أثناء إرسال البيانات للسيرفر: {response.status_code}")
    except Exception as e:
        print(f"❌ فشل السيرفر في استقبال تحديث الكاميرا الحالية: {e}")

def run_ai_camera_system():
    """المحرك الرئيسي للكاميرات الذكية لمراقبة حركة السير 24 ساعة"""
    print("🤖 نظام الكاميرات والذكاء الاصطناعي شغال الآن...")
    print("📸 يتم مراقبة بوابات جامعة الموصل وتحديث السيرفر لحظياً...")
    
    # المعرفات الخاصة بالبوابات المراد مراقبتها
    monitored_gates = ["gate_01", "gate_02", "gate_03"]
    
    while True:
        # جلب البيانات الحالية من السيرفر قبل التعديل
        gates_data = fetch_current_gates_from_server()
        
        for gate_id in monitored_gates:
            gate_info = gates_data.get(gate_id)
            
            if gate_info:
                # إذا قام مسؤول الأمن بإغلاق البوابة، الكاميرا تصفر عداد السيارات تلقائياً
                if gate_info["status"] == "Closed":
                    new_count = 0
                else:
                    # محاكاة برمجية حية ودقيقة لزيادة ونقصان حركة السيارات الطبيعية
                    current_count = gate_info.get("current_count", 0)
                    change = random.choice([-2, -1, 0, 1, 2, 3])
                    new_count = max(0, current_count + change) # منع الأعداد السالبة
                
                # إرسال التحديث للسيرفر لحفظه في قاعدة البيانات
                send_new_count_to_server(gate_id, new_count)
                
        # الكاميرات تعيد فحص البوابات وإرسال الأعداد الجديدة كل 5 ثوانٍ بشكل مستمر
        time.sleep(5)

if __name__ == "__main__":
    # بدء تشغيل المنظومة
    run_ai_camera_system()