import math
import database

def haversine(lat1, lon1, lat2, lon2):
    """حساب المسافة الجغرافية الدقيقة بين نقطتين بالكيلومترات"""
    R = 6371.0  # نصف قطر الكرة الأرضية بالكيلومترات
    
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

def process_student_view(student_lat, student_lon):
    """تحليل البوابات واختيار الأفضل والأقرب للمستخدم بناءً على موقعه"""
    gates = database.load_gates()
    processed_gates = []
    
    for g_id, g_data in gates.items():
        # حساب المسافة بين موقع الطالب الحالي والبوابة
        dist = haversine(student_lat, student_lon, g_data["lat"], g_data["lon"])
        
        # صياغة نص الحالة بناءً على الازدحام الحالي
        if g_data["status"] == "Closed":
            status_text = "🔒 مغلقة حالياً بطلب من الأمن"
        else:
            count = g_data["current_count"]
            if count < 5:
                status_text = f"🟢 مفتوحة (سالكة جداً - {count} سيارات)"
            elif count < 15:
                status_text = f"🟡 مفتوحة (ازدحام متوسط - {count} سيارات)"
            else:
                status_text = f"🔴 مفتوحة (مزدحمة جداً - {count} سيارات)"
        
        processed_gates.append({
            "id": g_id,
            "name": g_data["name"],
            "status": g_data["status"],
            "direction": g_data["direction"],
            "current_count": g_data["current_count"],
            "distance_km": round(dist, 2),
            "status_text": status_text
        })
    
    # تصفية البوابات المفتوحة والمتاحة للدخول فقط لاحتساب الأفضل
    open_gates = [g for g in processed_gates if g["status"] == "Open" and g["direction"] in ["Both", "Entry"]]
    
    # اختيار البوابة الأقرب والأقل ازدحاماً عبر معادلة ترجيح ذكية
    if open_gates:
        open_gates.sort(key=lambda x: x["distance_km"] + (x["current_count"] * 0.02))
        best_gate = open_gates[0]
    else:
        best_gate = None
        
    # ترتيب جميع البوابات حسب القرب الجغرافي الخالص لعرضها للطالب
    processed_gates.sort(key=lambda x: x["distance_km"])
    top_3 = processed_gates[:3]
    
    return best_gate, top_3