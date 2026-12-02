# SQLi Training Lab — Render

مشروع Flask تعليمي متعمّد الضعف لشرح واختبار SQL Injection باستخدام قاعدة بيانات SQLite تجريبية.

## تشغيل محلياً

```bash
pip install -r requirements.txt
python app.py
```

افتح `http://127.0.0.1:5000`.

## بيانات الاختبار

- Username: `student`
- Password: `student123`

## اختبار SQL Injection

ضع هذه القيمة في حقل Username:

```sql
' OR 1=1 -- 
```

واكتب أي قيمة في حقل Password. عند نجاح الاستعلام ستظهر صفحة نجاح ورسالة Alert.

## النشر على Render

1. ارفع محتويات هذا المجلد إلى مستودع GitHub جديد.
2. افتح https://render.com وسجّل الدخول.
3. اختر **New +** ثم **Blueprint**.
4. اربط مستودع GitHub الذي رفعت إليه المشروع.
5. سيقرأ Render ملف `render.yaml` وينشئ خدمة الويب.
6. بعد اكتمال النشر افتح رابط الخدمة الذي يعطيك إياه Render.

يمكن أيضاً إنشاء **New Web Service** يدوياً واستخدام:
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`

## تحذير أمني مهم

هذا التطبيق يحتوي عمداً على SQL Injection في استعلام تسجيل الدخول، وهو مخصص للتدريب فقط.
قاعدة البيانات تحتوي حسابات وهمية فقط. لا تضف بيانات شخصية أو كلمات مرور حقيقية،
ولا تستخدم هذا التطبيق كنظام تسجيل دخول فعلي أو تنشره كجزء من موقع إنتاجي.
