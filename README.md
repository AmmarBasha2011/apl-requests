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
| `تصفح_طلبات` | `params` | دالة |
| `ادخل` | `requests.post` | دالة |
| `جبر` | `requests.patch` | دالة |
| `استجابة_طلبات` | `response` | دالة |
| `رد` | `response` | دالة |
| `نتيجة` | `response` | دالة |
| `مخرجات` | `response` | دالة |
| `خرج` | `response` | دالة |
| `نص_الاستجابة` | `response.text` | دالة |
| `محتوى` | `response.content` | دالة |
| `محتوى_الاستجابة` | `response.content` | دالة |
| `بايت_الاستجابة` | `response.content` | دالة |
| `خام` | `response.raw` | دالة |
| `جسون_طلبات` | `response.json()` | دالة |
| `بيانات_جسون` | `response.json()` | دالة |
| `html` | `response.text` | دالة |
| `صفحة_طلبات` | `params` | دالة |
| `مصدر` | `response.text` | دالة |
| `كود` | `response.text` | دالة |
| `حالة_طلبات` | `response.status_code` | دالة |
| `رمز_الحالة` | `response.status_code` | دالة |
| `ناجح` | `response.ok` | دالة |
| `نجاح_طلبات` | `response.ok` | دالة |
| `فشل` | `response.status_code >= 400` | دالة |
| `خطأ_طلبات` | `response.status_code >= 400` | دالة |
| `غير_موجود_طلبات` | `response.status_code == 404` | دالة |
| `ممنوع` | `response.status_code == 403` | دالة |
| `غير_مصرح_طلبات` | `response.status_code == 401` | دالة |
| `توجيه` | `response.is_redirect` | دالة |
| `توجيه_دائم` | `response.is_permanent_redirect` | دالة |
| `رؤوس` | `response.headers` | دالة |
| `نوع_المحتوى` | `response.headers.get('Content-Type')` | دالة |
| `طول_المحتوى` | `response.headers.get('Content-Length')` | دالة |
| `الترميز` | `response.encoding` | دالة |
| `زمن_الاستجابة` | `response.elapsed` | دالة |
| `رابط_الاستجابة` | `response.url` | دالة |
| `روابط_التوجيه` | `response.history` | دالة |
| `كوكيز` | `response.cookies` | دالة |
| `كوكي_طلبات` | `response.cookies.get` | دالة |
| `ضع_كوكي_طلبات` | `requests.cookies.set` | دالة |
| `احذف_كوكي_طلبات` | `requests.cookies.clear` | دالة |
| `مسح_كوكي` | `requests.cookies.clear` | دالة |
| `رابط_كامل` | `response.url` | دالة |
| `رابط_أساسي` | `response.url.split('?')[0]` | دالة |
| `رابط_توجيهي` | `response.headers.get('Location')` | دالة |
| `رابط_التالي` | `response.headers.get('Location')` | دالة |
| `معاملات` | `params` | دالة |
| `استعلام_طلبات` | `params` | دالة |
| `معاملات_طلب` | `params` | دالة |
| `فلتر_طلبات` | `params` | دالة |
| `حد` | `params` | دالة |
| `ترتيب_طلبات` | `params` | دالة |
| `بيانات` | `data` | دالة |
| `نموذج_طلبات` | `data` | دالة |
| `جسم` | `json` | دالة |
| `json_data` | `json` | دالة |
| `ملف` | `files` | دالة |
| `مرفقات` | `files` | دالة |
| `رؤوس_الطلب` | `headers` | دالة |
| `وكيل_المستخدم` | `headers` | دالة |
| `تفويض` | `headers` | دالة |
| `رمز_طلبات` | `headers` | دالة |
| `مفتاح_ api_طلبات` | `headers` | دالة |
| `مهلة` | `timeout` | دالة |
| `انتظار` | `timeout` | دالة |
| `محاولة_جديدة` | `retry` | دالة |
| `أعد_المحاولة` | `retry` | دالة |
| `عدد_المحاولات` | `max_retries` | دالة |
| `تحقق_طلبات` | `verify` | دالة |
| `شهادة` | `verify` | دالة |
| `اسمح_التوجيه` | `allow_redirects` | دالة |
| `تابع_التوجيه` | `allow_redirects` | دالة |
| `بروكسي` | `proxies` | دالة |
| `وكيل` | `proxies` | دالة |
| `مصادقة_طلبات` | `auth` | دالة |
| `مستخدم` | `auth` | دالة |
| `كلمة_مرور` | `auth` | دالة |
| `مصادقة_أساسية_طلبات` | `HTTPBasicAuth` | دالة |
| `مصادقة_ملخصة` | `HTTPDigestAuth` | دالة |
| `خطأ_http` | `requests.exceptions.HTTPError` | دالة |
| `خطأ_اتصال` | `requests.exceptions.ConnectionError` | دالة |
| `انتهت_مهلة_طلبات` | `requests.exceptions.Timeout` | دالة |
| `انتهت_مهلة_الاتصال` | `requests.exceptions.ConnectTimeout` | دالة |
| `انتهت_مهلة_القراءة` | `requests.exceptions.ReadTimeout` | دالة |
| `توجيهات_كثيرة` | `requests.exceptions.TooManyRedirects` | دالة |
| `رابط_غير_صالح` | `requests.exceptions.InvalidURL` | دالة |
| `كاش_طلبات` | `cache` | دالة |
| `تخزين_مؤقت_طلبات` | `cache` | دالة |
| `مسح_الكاش` | `requests.cache.clear` | دالة |
| `تعطيل_الكاش` | `requests.cache.disabled` | دالة |
| `تفعيل_الكاش` | `requests.cache.enabled` | دالة |
| `مدة_الطلب` | `response.elapsed.total_seconds` | دالة |
| `سرعة_التنزيل` | `len(response.content) / response.elapsed.total_seconds` | دالة |
| `احفظ_ملف_طلبات` | `open` | دالة |
| `تدفق_طلبات` | `stream` | دالة |
| `محتوى_تدفقي` | `response.iter_content` | دالة |
| `حجم_القطعة` | `chunk_size` | دالة |
| `أغلق_جلسة` | `session.close` | دالة |
| `جلسة_جيت` | `session.get` | دالة |
| `جلسة_بوست` | `session.post` | دالة |
| `جلسة_حذف` | `session.delete` | دالة |
| `صفحة_تالية` | `response.links.get('next')` | دالة |
| `صفحة_سابقة` | `response.links.get('prev')` | دالة |
| `صفحة_أولى` | `response.links.get('first')` | دالة |
| `صفحة_أخيرة` | `response.links.get('last')` | دالة |
| `رقم_الصفحة` | `params.get('page')` | دالة |
| `حجم_الصفحة` | `params.get('per_page')` | دالة |
| `إجمالي_الصفحات` | `response.headers.get('X-Total-Pages')` | دالة |
| `إجمالي_العناصر` | `response.headers.get('X-Total-Count')` | دالة |
| `حيث` | `params` | دالة |
| `يساوي` | `params` | دالة |
| `أكبر_من` | `params` | دالة |
| `أصغر_من` | `params` | دالة |
| `مثل` | `params` | دالة |
| `في` | `params` | دالة |
| `بين` | `params` | دالة |
| `فارغ` | `params` | دالة |
| `غير_فارغ` | `params` | دالة |
| `رتب_حسب` | `params` | دالة |
| `ترتيب_حسب` | `params` | دالة |
| `تصاعدي` | `params` | دالة |
| `تنازلي` | `params` | دالة |
| `أحدث` | `params` | دالة |
| `أقدم` | `params` | دالة |
| `حقول` | `params` | دالة |
| `اختر` | `params` | دالة |
| `أدرج` | `params` | دالة |
| `استبعد` | `params` | دالة |
| `عدد` | `params` | دالة |
| `مجموع_طلبات` | `params` | دالة |
| `متوسط_طلبات` | `params` | دالة |
| `أدنى` | `params` | دالة |
| `أعلى` | `params` | دالة |
| `آمن` | `verify=True` | دالة |
| `غير_آمن` | `verify=False` | دالة |
| `تحقق_ssl` | `verify` | دالة |
| `شهادة_عميل` | `cert` | دالة |
| `مفتاح_عميل` | `cert` | دالة |
| `حزمة_ca` | `verify` | دالة |
| `استخدم_بروكسي` | `proxies` | دالة |
| `بروكسي_http` | `proxies` | دالة |
| `بروكسي_https` | `proxies` | دالة |
| `بروكسي_socks5` | `proxies` | دالة |
| `بدون_بروكسي` | `proxies` | دالة |
| `ضغط_gzip` | `headers` | دالة |
| `قبول_الضغط` | `headers` | دالة |
| `فك_الضغط` | `response.content` | دالة |
| `ضع_الترميز` | `response.encoding` | دالة |
| `ترميز_ظاهري` | `response.apparent_encoding` | دالة |
| `ترميز_utf8` | `response.encoding = 'utf-8'` | دالة |
| `etag_الرد` | `response.headers.get('ETag')` | دالة |
| `آخر_تعديل` | `response.headers.get('Last-Modified')` | دالة |
| `تحكم_التخزين` | `response.headers.get('Cache-Control')` | دالة |
| `انتهاء` | `response.headers.get('Expires')` | دالة |
| `رمز_csrf` | `headers` | دالة |
| `خيارات_الإطار` | `headers` | دالة |
| `أمان_النقل_الصارم` | `headers` | دالة |
| `سياسة_أمان_المحتوى` | `headers` | دالة |
| `متصفح` | `headers` | دالة |
| `هاتف` | `headers` | دالة |
| `سطح_مكتب` | `headers` | دالة |
| `كروم` | `headers` | دالة |
| `فايرفوكس` | `headers` | دالة |
| `سفاري` | `headers` | دالة |
| `روبوت` | `headers` | دالة |
| `قبول_اللغة` | `headers` | دالة |
| `العربية` | `headers` | دالة |
| `الإنجليزية` | `headers` | دالة |
| `الفرنسية` | `headers` | دالة |
| `قبول_جسون` | `headers` | دالة |
| `قبول_html` | `headers` | دالة |
| `قبول_xml` | `headers` | دالة |
| `قبول_نص` | `headers` | دالة |
| `قبول_الكل` | `headers` | دالة |
| `معرف_الطلب` | `response.headers.get('X-Request-Id')` | دالة |
| `معرف_الارتباط` | `response.headers.get('X-Correlation-Id')` | دالة |
| `معرف_التتبع` | `response.headers.get('X-Trace-Id')` | دالة |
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
