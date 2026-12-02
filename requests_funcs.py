"""
APL - Requests HTTP Library
Full HTTP client with Arabic keywords
"""

REQUESTS_FUNCS = {
    "احذف": "requests.delete",
    "خيارات": "requests.options",
    "اطلب": "requests.request",
    "اتصل": "requests.Session",
    "جيت": "requests.get",
    "head": "requests.head",
    "ادخل": "requests.post",
    "put": "requests.put",
    "جبر": "requests.patch",
    "جسون_طلبات": "response.json",
    "بيانات_جسون": "response.json",
    "رأس": "response.headers.get",
    "كوكي_طلبات": "response.cookies.get",
    "مصادقة_أساسية_طلبات": "requests.auth.HTTPBasicAuth",
    "مصادقة_ملخصة": "requests.auth.HTTPDigestAuth",
    "خطأ_http": "requests.exceptions.HTTPError",
    "خطأ_اتصال": "requests.exceptions.ConnectionError",
    "انتهت_مهلة_طلبات": "requests.exceptions.Timeout",
    "انتهت_مهلة_الاتصال": "requests.exceptions.ConnectTimeout",
    "انتهت_مهلة_القراءة": "requests.exceptions.ReadTimeout",
    "توجيهات_كثيرة": "requests.exceptions.TooManyRedirects",
    "رابط_غير_صالح": "requests.exceptions.InvalidURL",
    "مدة_الطلب": "response.elapsed.total_seconds",
    "احفظ_ملف_طلبات": "open",
    "محتوى_تدفقي": "response.iter_content",
    "أغلق_جلسة": "session.close",
    "جلسة_جيت": "session.get",
    "جلسة_بوست": "session.post",
    "جلسة_حذف": "session.delete",
    "أرسل_إلى": "requests.post",
    "احصل_على": "requests.get",
    "بوست": "requests.post",
    "جلسة_طلبات": "requests.Session",
    "صحح": "requests.patch",
    "ضع_في": "requests.put",
}

REQUESTS_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(REQUESTS_FUNCS.keys(), key=len, reverse=True)) + r")\s*\("

REQUESTS_HELP = [
    "# requests - طلبات HTTP (كل كلمة تُكتب متبوعة بقوس)",
    "احصل_على(رابط) / جيت(رابط)     - GET",
    "أرسل_إلى(رابط, بيانات=..) / بوست(رابط) - POST",
    "ضع_في(رابط, بيانات=..) / put(رابط) - PUT",
    "صحح(رابط, بيانات=..) / جبر(رابط) - PATCH",
    "احذف(رابط)                      - DELETE",
    "خيارات(رابط)                    - OPTIONS",
    "head(رابط)                      - HEAD",
    "اطلب(طريقة, رابط)               - requests.request",
    "اتصل() / جلسة_طلبات()           - requests.Session()",
    "جسون_طلبات() / بيانات_جسون()    - response.json() (المتغير اسمه response)",
    "رأس(اسم)                       - response.headers.get",
    "كوكي_طلبات(اسم)                - response.cookies.get",
    "محتوى_تدفقي(حجم)               - response.iter_content",
    "مدة_الطلب()                    - response.elapsed.total_seconds()",
    "جلسة_جيت / جلسة_بوست / جلسة_حذف / أغلق_جلسة - session.get/post/delete/close (المتغير اسمه session)",
    "مصادقة_أساسية_طلبات(م, ك) / مصادقة_ملخصة(م, ك) - requests.auth",
    "خطأ_http / خطأ_اتصال / انتهت_مهلة_طلبات / ... - requests.exceptions.*",
]

IMPORT_NAME = "requests"
IMPORT_CHECK = r"requests\."
IMPORT_STATEMENT = "import requests"
