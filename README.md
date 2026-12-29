Last updated: 2026-12-02

# مكتبة requests للغة APL

كلمات عربية إضافية للغة APL (requests).

## التثبيت

```
عمار مكتبة تحميل requests
```

أو من داخل مشروعك:

```apl
استورد requests
```

## الاستخدام

المكتبة مكتوبة بـ Python القياسي بس، مفيش أي حزمة خارجية.

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `احذف` | `requests.delete` | دالة |
| `رأس` | `response.headers.get` | دالة |
| `خيارات` | `requests.options` | دالة |
| `اطلب` | `requests.request` | دالة |
| `اتصل` | `requests.Session` | دالة |
| `جيت` | `requests.get` | دالة |
| `put` | `requests.put` | دالة |
| `head` | `requests.head` | دالة |
| `ادخل` | `requests.post` | دالة |
| `جبر` | `requests.patch` | دالة |
| `جسون_طلبات` | `response.json()` | دالة |
| `بيانات_جسون` | `response.json()` | دالة |
| `كوكي_طلبات` | `response.cookies.get` | دالة |
| `مصادقة_أساسية_طلبات` | `HTTPBasicAuth` | دالة |
| `مصادقة_ملخصة` | `HTTPDigestAuth` | دالة |
| `خطأ_http` | `requests.exceptions.HTTPError` | دالة |
| `خطأ_اتصال` | `requests.exceptions.ConnectionError` | دالة |
| `انتهت_مهلة_طلبات` | `requests.exceptions.Timeout` | دالة |
| `انتهت_مهلة_الاتصال` | `requests.exceptions.ConnectTimeout` | دالة |
| `انتهت_مهلة_القراءة` | `requests.exceptions.ReadTimeout` | دالة |
| `توجيهات_كثيرة` | `requests.exceptions.TooManyRedirects` | دالة |
| `رابط_غير_صالح` | `requests.exceptions.InvalidURL` | دالة |
| `مدة_الطلب` | `response.elapsed.total_seconds` | دالة |
| `احفظ_ملف_طلبات` | `open` | دالة |
| `محتوى_تدفقي` | `response.iter_content` | دالة |
| `أغلق_جلسة` | `session.close` | دالة |
| `جلسة_جيت` | `session.get` | دالة |
| `جلسة_بوست` | `session.post` | دالة |
| `جلسة_حذف` | `session.delete` | دالة |
| `أرسل_إلى` | `requests.post` | دالة |
| `احصل_على` | `requests.get` | دالة |
| `بوست` | `requests.post` | دالة |
| `جلسة_طلبات` | `requests.Session` | دالة |
| `صحح` | `requests.patch` | دالة |
| `ضع_في` | `requests.put` | دالة |

## الملفات

- `apl-library.json` — إعدادات المكتبة اللي مدير الحزم بيقراها.
- `requests_funcs.py` — كود المكتبة.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي وحدات من مكتبة Python القياسية، والحقوق هناك لمؤسسة Python وبرخصة PSF.
