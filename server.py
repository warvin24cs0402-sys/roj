from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import database
import core_logic

# بناء السيرفر وتسميته
app = FastAPI(title="نظام بوابات جامعة الموصل - Backend API")

# تشغيل التهيئة الافتراضية لقاعدة البيانات عند إقلاع السيرفر
database.initialize_files()

# ==========================================
# نماذج البيانات المتوقعة في الطلبات (Schemas)
# ==========================================
class LoginData(BaseModel):
    username: str
    password: str

class GateUpdateData(BaseModel):
    status: str      # 'Open' أو 'Closed'
    direction: str   # 'Both', 'Entry', 'Exit', 'Emergency'

class CameraUpdateData(BaseModel):
    current_count: int

# ==========================================
# مسارات الـ API التشغيلية لنظام البوابات
# ==========================================

@app.post("/api/login", summary="تسجيل دخول المستخدمين والمسؤولين")
def login(data: LoginData):
    role = database.verify_user(data.username, data.password)
    if role:
        return {"status": "success", "role": role}
    raise HTTPException(status_code=401, detail="اسم المستخدم أو كلمة المرور خاطئة")

@app.get("/api/student/best-gate", summary="استقبال إحداثيات الطالب وإرجاع البوابة الأفضل له")
def get_best_gate_for_student(lat: float, lon: float):
    best_gate, top_3 = core_logic.process_student_view(lat, lon)
    if not best_gate:
        return {"message": "عذراً، لا توجد بوابات مفتوحة حالياً", "best_gate": None, "top_3": top_3}
    return {
        "best_gate": best_gate,
        "top_3": top_3
    }

@app.get("/api/admin/gates", summary="جلب قائمة البوابات الحالية للوحة تحكم الأمن")
def get_all_gates():
    return database.load_gates()

@app.put("/api/admin/gates/{gate_id}", summary="تحديث حالة البوابة والمسار من قبل مسؤول الأمن")
def update_gate(gate_id: str, data: GateUpdateData):
    success = database.update_gate_settings(gate_id, data.status, data.direction)
    if not success:
        raise HTTPException(status_code=404, detail="رمز البوابة غير صحيح أو غير موجود")
    return {"status": "success", "message": f"تم تحديث إعدادات البوابة {gate_id} بنجاح"}

@app.put("/api/camera/gates/{gate_id}/count", summary="تحديث عدد السيارات من كاميرا الذكاء الاصطناعي")
def update_camera_count(gate_id: str, data: CameraUpdateData):
    success = database.update_gate_count(gate_id, data.current_count)
    if not success:
        raise HTTPException(status_code=404, detail="رمز البوابة غير موجود")
    return {"status": "success", "message": "تم تحديث عدد السيارات بنجاح"}

# ==========================================
# آلية تشغيل السيرفر التلقائية بداخل بايثون
# ==========================================
if __name__ == "__main__":
    import uvicorn
    # تشغيل السيرفر على بورت 8000 ليكون جاهزاً لاستقبال اتصالات الواجهات والكاميرا
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)