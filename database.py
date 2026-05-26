import json
import os

# أسماء ملفات حفظ البيانات في المجلد
GATES_FILE = "gates.json"
USERS_FILE = "users.json"

def initialize_files():
    """تهيئة ملفات النظام الافتراضية إذا لم تكن موجودة"""
    # 1. تهيئة حسابات المستخدمين والمسؤولين
    if not os.path.exists(USERS_FILE):
        default_users = {
            "admin": {"password": "123", "role": "admin"},
            "student1": {"password": "123", "role": "user"}
        }
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump(default_users, f, ensure_ascii=False, indent=4)
    
    # 2. تهيئة بيانات بوابات جامعة الموصل الافتراضية مع الإحداثيات الجغرافية
    if not os.path.exists(GATES_FILE):
        default_gates = {
            "gate_01": {
                "name": "بوابة المجموعة الثقافية",
                "status": "Open",
                "direction": "Both",
                "current_count": 3,
                "lat": 36.380,
                "lon": 43.140
            },
            "gate_02": {
                "name": "بوابة الملعب",
                "status": "Open",
                "direction": "Both",
                "current_count": 18,
                "lat": 36.388,
                "lon": 43.148
            },
            "gate_03": {
                "name": "بوابة الهندسة",
                "status": "Closed",
                "direction": "Entry",
                "current_count": 0,
                "lat": 36.383,
                "lon": 43.142
            }
        }
        with open(GATES_FILE, "w", encoding="utf-8") as f:
            json.dump(default_gates, f, ensure_ascii=False, indent=4)

def verify_user(username, password):
    """التحقق من بيانات تسجيل الدخول وإرجاع صلاحية المستخدم"""
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            users = json.load(f)
        if username in users and users[username]["password"] == password:
            return users[username]["role"]
    except Exception:
        pass
    return None

def load_gates():
    """جلب بيانات جميع البوابات الحالية"""
    try:
        with open(GATES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def update_gate_settings(gate_id, status, direction):
    """تحديث حالة البوابة والمسار من قبل مسؤول الأمن"""
    gates = load_gates()
    if gate_id in gates:
        gates[gate_id]["status"] = status
        gates[gate_id]["direction"] = direction
        with open(GATES_FILE, "w", encoding="utf-8") as f:
            json.dump(gates, f, ensure_ascii=False, indent=4)
        return True
    return False

def update_gate_count(gate_id, count):
    """تحديث عدد السيارات القادم من كاميرا الذكاء الاصطناعي"""
    gates = load_gates()
    if gate_id in gates:
        gates[gate_id]["current_count"] = count
        with open(GATES_FILE, "w", encoding="utf-8") as f:
            json.dump(gates, f, ensure_ascii=False, indent=4)
        return True
    return False