# -*- coding: utf-8 -*-
import csv, html, json, os
from datetime import date

TODAY = "2026-12-07"

S = []
def add(**kw): S.append(kw)

# ---------------- SHIPPING ----------------
add(name="HudHud Worldwide Logistics", type="شحن", sub="وكيل شحن دولي / لوجستيات",
    site="https://hwl.ly", emails="sales@hwl.ly؛ info@hwl.ly", phones="+218 92 483 4830؛ +218 21 7137666",
    wa="", form="https://hwl.ly/ar", dept="المبيعات + خدمة العملاء", source="الموقع الرسمي + دليل FIATA",
    verify="مؤكد", prio=1, notes="عضو FIATA. يقدم شحن جوي وبحري وسريع وتخليصاً جمركياً. البريد sales@ هو الأنسب.")
add(name="International Shipping Agency (ISAC / ISCO)", type="شحن", sub="وكيل شحن وتخليص",
    site="https://internationalshipping.ly", emails="info@internationalshipping.ly؛ customer_service@internationalshipping.ly",
    phones="+218 21 4447942؛ +218 91 3697453", wa="", form="https://internationalshipping.ly/contact-us/",
    dept="المبيعات + خدمة العملاء + فرع بنغازي/مصراتة", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="قسم مبيعات مستقل وأرقام مباشرة. أقوى مرشح للطرود الصغيرة والتخليص.")
add(name="Arroban International Shipping", type="شحن", sub="وكيل شحن دولي",
    site="https://arroban.com", emails="info@arroban.com؛ shipping@arroban.com",
    phones="+218 21 3343695؛ +218 94 4952987", wa="+218 94 4952987", form="https://arroban.com/contact-us/",
    dept="الشحن الدولي", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=1,
    notes="واتساب معلن رسمياً. بريدان: info@ من الموقع وshipping@ من FIATA.")
add(name="Gazelle Express Services", type="شحن", sub="شحن سريع / وكيل",
    site="https://www.gazelle.ly ؛ https://gazelle-express.com", emails="info@gazelle.ly؛ sales@gazelle.ly؛ info@gazelle-express.com",
    phones="+218 92 2202350", wa="", form="https://gazelle-express.com/",
    dept="المبيعات", source="الموقعان الرسميان + دليل FIATA", verify="مؤكد", prio=1,
    notes="نطاقان مختلفان. نبدأ بـ info@gazelle.ly وsales@، ونستخدم gazelle-express كبديل عند عدم الرد.")
add(name="SKY Shipping & Logistics", type="شحن", sub="شحن ولوجستيات",
    site="https://sky.com.ly", emails="skylogistics@sky.com.ly", phones="+218 91 0525300", wa="",
    form="https://sky.com.ly/contact-us", dept="العمليات", source="الموقع الرسمي", verify="مؤكد", prio=1,
    notes="تنبيه: البريد sky@sky.com.ly المذكور سابقاً غير مطابق للموقع؛ الصحيح skylogistics@.")
add(name="Addawam Cargo", type="شحن", sub="شحن وتخليص",
    site="https://www.addawam.com", emails="info@addawam.com", phones="+218 477 8008 (كما هو منشور)", wa="",
    form="https://www.addawam.com/contact", dept="خدمة العملاء", source="الموقع الرسمي", verify="مؤكد", prio=1,
    notes="IATA/FIATA. رقم الموقع منشور بدون رمز طرابلس (يبدو 21 ناقصاً)؛ نستخدمه حرفياً.")
add(name="MESC — Middle East Shipping Co.", type="شحن", sub="وكيل شحن",
    site="https://mesc.ly", emails="middleeast@mesc.ly؛ ops@mesc.ly", phones="+218 91 5902890؛ +218 21 3340394", wa="",
    form="https://mesc.ly/contact/", dept="العمليات", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=1,
    notes="أرقام صفحة الاتصال: 91 5902890 و21 3340394. ops@ للعمليات وmiddleeast@ للاستفسار العام.")
add(name="Alruswa Shipping Agency", type="شحن", sub="وكيل شحن",
    site="https://alruswa.com", emails="info@alruswa.com؛ sales@alruswa.com", phones="+218 91 7287799؛ +218 92 4999514", wa="",
    form="https://alruswa.com/contact/", dept="المبيعات", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=1,
    notes="عضو FIATA. بريد المبيعات من الدليل.")
add(name="Caspian Sea Shipping", type="شحن", sub="وكيل شحن",
    site="https://caspianseashipping.ly", emails="info@caspianseashipping.ly", phones="+218 91 1292500", wa="",
    form="https://caspianseashipping.ly/#contact", dept="العمليات", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="هاتف مباشر من FIATA.")
add(name="Fast Freight Shipping", type="شحن", sub="وكيل شحن",
    site="https://www.shipfastly.com", emails="info@shipfastly.com", phones="+218 91 5197664", wa="", form="",
    dept="العمليات", source="دليل FIATA", verify="مؤكد (الموقع متوقف)", prio=2,
    notes="الموقع لا يستجيب حالياً، لكن البريد والهاتف موثقان في FIATA.")
add(name="Etihad Shipping Libya", type="شحن", sub="وكيل شحن",
    site="https://www.etihadshipping.com", emails="logistic@etihadshipping.com", phones="+218 21 3409518", wa="", form="",
    dept="اللوجستيات", source="دليل FIATA", verify="مؤكد (الموقع موقوف)", prio=2,
    notes="الموقع يعرض صفحة تعليق. التواصل بالبريد/الهاتف.")
add(name="LibMar Shipping", type="شحن", sub="وكيل شحن",
    site="https://libyamar.com", emails="info@libyamar.com", phones="+218 91 1278177؛ +218 51 5227156", wa="",
    form="https://shipping.libyamar.com", dept="العمليات", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="مقر مصراتة. مناسب لشحنات من ميناء مصراتة.")
add(name="Manarat Al Madina Shipping", type="شحن", sub="وكيل شحن",
    site="", emails="arebi@masa-shipping.com.ly", phones="+218 91 2184936", wa="", form="",
    dept="الإدارة", source="دليل FIATA", verify="مؤكد", prio=2,
    notes="لا موقع إلكتروني. البريد على نطاق Masa Shipping.")
add(name="Melita Shipping", type="شحن", sub="شحن بحري وحاويات",
    site="https://melitashipping.com", emails="info@melitashipping.com", phones="+218 92 0010040", wa="",
    form="https://melitashipping.com", dept="الإدارة / العمليات", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="مقر بنغازي (الحواري). الموقع يذكر أن الرد يأتي من info@.")
add(name="North Delta Shipping", type="شحن", sub="وكيل شحن",
    site="https://northdelta.ly", emails="forwarder@northdelta.ly؛ agency@northdelta.ly",
    phones="+218 91 6100009؛ +218 91 2324100", wa="", form="https://northdelta.ly/en/",
    dept="Forwarding", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="بريد مخصص للشحن (forwarder@).")
add(name="Roban Global Maritime", type="شحن", sub="وكيل شحن / بحري",
    site="https://rubanmaritime.com", emails="info@rubanmaritime.com", phones="", wa="", form="https://rubanmaritime.com", dept="العمليات", source="الموقع الرسمي + دليل FIATA",
    verify="مؤكد", prio=2, notes="لا هاتف معلن على الموقع؛ التواصل بالبريد فقط.")
add(name="Samawat Maritime", type="شحن", sub="وكيل شحن",
    site="https://sdb.ly", emails="info@sdb.ly؛ a.abufares@sdb.ly", phones="+218 91 3105856", wa="",
    form="https://sdb.ly", dept="العمليات", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="مقر طرابلس. بريد ثانٍ ظاهر على الموقع (a.abufares@).")
add(name="Tripolitania Shipping", type="شحن", sub="وكيل شحن",
    site="https://tripolitania.ly", emails="info@tripolitania.ly", phones="+218 21 7164482؛ +218 91 5184482", wa="",
    form="https://tripolitania.ly", dept="الإدارة", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="عضو FIATA. عنوان طرابلس - حي الأندلس.")
add(name="Um Albehar Shipping", type="شحن", sub="وكيل شحن",
    site="https://www.uasco.ly", emails="info@uasco.ly", phones="+218 91 5181632", wa="",
    form="https://www.uasco.ly", dept="الإدارة", source="الموقع الرسمي + دليل FIATA", verify="مؤكد", prio=2,
    notes="مقر بنغازي — برج المدينة.")
add(name="Masa Shipping", type="شحن", sub="وكيل شحن",
    site="https://www.masa-shipping.com.ly", emails="info@masa-shipping.com.ly", phones="+218 91 1350304", wa="",
    form="https://www.masa-shipping.com.ly", dept="الإدارة", source="الموقع الرسمي", verify="مؤكد", prio=3,
    notes="مرتبط إدارياً بـ Manarat Al Madina؛ نتحقق من العلاقة عند الرد.")
add(name="Maersk Libya", type="شحن", sub="خط ملاحي",
    site="https://www.maersk.com/local-information/europe/libya", emails="", phones="", wa="",
    form="https://www.maersk.com/contact/email-us", dept="المبيعات", source="الموقع الرسمي",
    verify="مؤكد (نموذج فقط)", prio=3, notes="لا بريد معلن. الخدمة داخل ليبيا عبر وكيل محلي؛ الاستفسار عبر النموذج.")
add(name="Aramex Libya", type="شحن", sub="شحن سريع",
    site="https://www.aramex.com/ly/en", emails="", phones="", wa="", form="https://www.aramex.com/ly/en",
    dept="خدمة العملاء / الأعمال", source="الموقع الرسمي", verify="مؤكد (نموذج + CAPTCHA)", prio=3,
    notes="النموذج محمي بـ reCAPTCHA. لا يمكن إرساله آلياً؛ يتطلب تدخل المستخدم.")
add(name="DHL Libya", type="شحن", sub="شحن سريع",
    site="https://www.dhl.com", emails="", phones="", wa="", form="", dept="—", source="dhl.com",
    verify="غير متاح", prio=4, notes="لا توجد صفحة ليبيا (404). مستبعد من الدفعة الأولى؛ يلزم البحث عن الوكيل المحلي.")

# ---------------- BANKS ----------------
add(name="Central Bank of Libya", type="مؤسسة مالية", sub="مصرف مركزي / جهة تنظيمية",
    site="https://cbl.gov.ly", emails="", phones="+218 21 4441481؛ +218 21 3333599", wa="",
    form="https://cbl.gov.ly/contact/", dept="الرقابة المصرفية / السياسات", source="الموقع الرسمي",
    verify="مؤكد", prio=3, notes="ليس مصرف حسابات. يفيد في متطلبات التصدير والتحويلات والسياسات.")
add(name="Jumhouria Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.jbank.ly", emails="info@jbank.ly", phones="+218 21 3334031؛ +218 21 4442543", wa="",
    form="https://www.jbank.ly/ar/contact-us/", dept="الحوالات الخارجية / خدمات الشركات", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="أكبر مصرف تجاري. يعلن خدمات الحوالات الخارجية وحسابات بالعملة الأجنبية.")
add(name="National Commercial Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.ncb.ly", emails="ceoia@ncb.ly؛ ceofa@ncb.ly", phones="1501؛ +218 21 334680", wa="",
    form="https://www.ncb.ly/ar/أتصال-بنا", dept="خدمات الشركات / الحوالات", source="الموقع الرسمي",
    verify="جزئي", prio=2, notes="الصفحة تعرض بريد مكتب الرئيس التنفيذي فقط؛ الأفضل النموذج أو 1501 ثم طلب إدارة الحوالات.")
add(name="Wahda Bank", type="مصرف", sub="مصرف تجاري",
    site="https://wahdabank.com.ly", emails="info@wahdabank.com.ly", phones="061 3834323", wa="",
    form="https://wahdabank.com.ly/contact", dept="الحوالات الدولية", source="الموقع الرسمي",
    verify="مؤكد", prio=2, notes="مقر بنغازي. سويفت WAHBLYLXXXX.")
add(name="Sahara Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.saharabank.ly", emails="", phones="+218 21 3337182", wa="", form="",
    dept="الحوالات الخارجية", source="دليل مصرف ليبيا المركزي", verify="متوقف", prio=3,
    notes="الموقع يعيد 522 حالياً. الهاتف من دليل المركزي فقط.")
add(name="Bank of Commerce & Development", type="مصرف", sub="مصرف تجاري",
    site="https://www.bcd.ly", emails="info@bcd.ly", phones="+218 21 3660451", wa="",
    form="https://www.bcd.ly/ar/contact-us", dept="العمليات الخارجية", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="بريد ونموذج. يعلن خدمة العملاء والاعتمادات.")
add(name="North Africa Bank", type="مصرف", sub="مصرف تجاري",
    site="https://nab.ly", emails="Cs@nab.ly", phones="", wa="",
    form="https://nab.ly/about-us/contact/contact-us/", dept="الحوالات الدولية", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="البريد مستخرج من حماية Cloudflare على الموقع. يفضل تأكيده عند الرد.")
add(name="Aman Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.aman-bank.com", emails="", phones="+218 21 3660600", wa="",
    form="https://www.aman-bank.com/about-aman-bank/contact-us", dept="خدمات الشركات", source="الموقع الرسمي",
    verify="جزئي", prio=2, notes="نموذج فقط. الهاتف من دليل المركزي.")
add(name="Al-Ejmaa Al-Arabi Bank", type="مصرف", sub="مصرف تجاري",
    site="https://ejmaa.aabank.ly", emails="", phones="+218 61 9090128", wa="", form="",
    dept="الحوالات الخارجية", source="دليل مصرف ليبيا المركزي", verify="متوقف", prio=4,
    notes="الموقع يعيد 401. الهاتف من دليل المركزي.")
add(name="Libyan Foreign Bank", type="مصرف", sub="تمويل خارجي واستثمار",
    site="https://www.lfb.ly", emails="info@lafbank.com؛ CustomerCare@lafbank.com",
    phones="+218 21 3350155", wa="", form="https://www.lfb.ly/en/contact-us/",
    dept="Trade Finance / Global Transaction Banking", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="الأنسب تقنياً لاستفسار تحصيل حصيلة التصدير. يعلن Trade Finance وGTB.")
add(name="Bank ABC Libya (First Gulf Libyan Bank)", type="مصرف", sub="مصرف تجاري",
    site="https://www.bankfab.com/ar-ly", emails="info@fglb.ly", phones="+218 21 3622262", wa="",
    form="https://www.bankfab.com/ar-ly/contact-us", dept="الحوالات / الشركات", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="بريد ونموذج. مصرف دولي؛ احتمال تعامل أفضل مع الحوالات الأجنبية.")
add(name="Alwaha Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.alwahabank.ly", emails="support@alwahabank.ly", phones="0900501501", wa="",
    form="https://www.alwahabank.ly/ar/help#contact", dept="خدمة العملاء", source="الموقع الرسمي",
    verify="مؤكد", prio=2, notes="بريد دعم ونموذج. نطلب تحويل الاستفسار لإدارة الحوالات.")
add(name="United Bank for Commerce & Investment", type="مصرف", sub="مصرف تجاري",
    site="https://www.ubci-libya.com", emails="info@ubci-libya.com", phones="+218 21 3345601", wa="",
    form="https://www.ubci-libya.com/ContactUs", dept="الحوالات الخارجية", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="بريد ونموذج.")
add(name="ATIB Bank", type="مصرف", sub="مصرف تجاري",
    site="https://atib.ly", emails="contact@atib.ly؛ info@atib.ly", phones="+218 21 3660780", wa="",
    form="https://atib.ly/contact-atib", dept="الحوالات الدولية", source="الموقع الرسمي",
    verify="مؤكد", prio=1, notes="بريدان معلنان. نبدأ بـ contact@.")
add(name="Mediterranean Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.meditbank.ly", emails="", phones="+218 61 9082161", wa="", form="",
    dept="الحوالات الخارجية", source="دليل مصرف ليبيا المركزي", verify="متوقف", prio=4,
    notes="النطاق يعرض صفحة Plesk افتراضية. الهاتف من دليل المركزي.")
add(name="Nouran Bank", type="مصرف", sub="مصرف تجاري",
    site="https://nub.ly", emails="info@nub.ly", phones="", wa="",
    form="https://nub.ly/contact-us/", dept="الحوالات الخارجية", source="الموقع الرسمي",
    verify="مؤكد", prio=2, notes="بريد ونموذج.")
add(name="Alwafa Bank", type="مصرف", sub="مصرف تجاري",
    site="https://alwafabank.com", emails="", phones="+218 21 4815139", wa="", form="",
    dept="الحوالات الخارجية", source="دليل مصرف ليبيا المركزي", verify="متوقف", prio=4,
    notes="الموقع يعيد 401. الهاتف من دليل المركزي.")
add(name="Al-Tadamun Bank", type="مصرف", sub="مصرف تجاري",
    site="https://www.tab.ly", emails="cs@tab.ly", phones="021 3620292", wa="", form="https://www.tab.ly",
    dept="خدمة العملاء", source="الموقع الرسمي", verify="مؤكد", prio=2,
    notes="بريد خدمة العملاء. نطلب تحويل الاستفسار لإدارة الحوالات.")
add(name="Libyan Islamic Bank", type="مصرف", sub="مصرف إسلامي",
    site="https://www.lib.com.ly", emails="", phones="+218 21 4440035", wa="", form="",
    dept="الحوالات الخارجية", source="دليل مصرف ليبيا المركزي", verify="متوقف", prio=4,
    notes="خطأ في شهادة TLS عند الفتح. الهاتف من دليل المركزي.")
add(name="Yaqeen Bank", type="مصرف", sub="مصرف تجاري",
    site="https://yaqeenbank.ly", emails="", phones="+218 21 3660890", wa="",
    form="https://yaqeenbank.ly/contact/", dept="الحوالات الخارجية", source="الموقع الرسمي",
    verify="جزئي", prio=2, notes="نموذج فقط. الهاتف من الموقع.")
add(name="Andalus Bank", type="مصرف", sub="مصرف تجاري",
    site="https://andalusbank.com", emails="", phones="+218 21 4445023؛ +218 21 4445024", wa="",
    form="https://andalusbank.com/help-and-support/contact-us-form/", dept="الحوالات الخارجية", source="الموقع الرسمي",
    verify="جزئي", prio=2, notes="نموذج فقط.")
add(name="Arab Islamic Bank for Investment", type="مصرف", sub="مصرف إسلامي",
    site="https://www.aiib.ly", emails="info@aiib.ly", phones="+218 21 3661121", wa="",
    form="https://www.aiib.ly/contact/", dept="الحوالات", source="الموقع الرسمي", verify="مؤكد", prio=2,
    notes="بريد ونموذج.")
add(name="Daman Islamic Bank", type="مصرف", sub="مصرف إسلامي",
    site="https://dib.ly", emails="info@dib.ly", phones="+218 91 8765555", wa="",
    form="https://dib.ly/contact/", dept="الحوالات", source="الموقع الرسمي", verify="مؤكد", prio=3,
    notes="مقر بنغازي.")
add(name="Islamic Finance Bank", type="مصرف", sub="مصرف إسلامي",
    site="https://ifb.ly/ar", emails="info@ifb.ly", phones="+218 92 0818181", wa="",
    form="https://ifb.ly/ar/contact", dept="الحوالات", source="الموقع الرسمي", verify="مؤكد", prio=3,
    notes="مقر بنغازي.")
add(name="NU Bank (National Union)", type="مصرف", sub="مصرف تجاري",
    site="https://nubank.ly", emails="info@nubank.ly", phones="+218 91 0756655", wa="", form="",
    dept="الحوالات", source="الموقع الرسمي", verify="مؤكد", prio=3, notes="مقر بنغازي.")
add(name="Imaar Bank", type="مصرف", sub="مصرف تجاري",
    site="https://imaarbank.ly", emails="info@imaarbank.ly", phones="+218 91 2957777", wa="",
    form="https://imaarbank.ly/Home/Contact", dept="الحوالات", source="الموقع الرسمي", verify="مؤكد", prio=3,
    notes="البريد مستخرج من حماية الموقع.")
add(name="Siraj Islamic Bank", type="مصرف", sub="مصرف إسلامي",
    site="https://www.sib.com.ly", emails="info@sib.com.ly", phones="+218 91 2502716", wa="",
    form="https://www.sib.com.ly/contact-us", dept="الحوالات", source="الموقع الرسمي", verify="مؤكد", prio=2,
    notes="مقر بنغازي.")

# ---------------- first batch ----------------
READY = {
    "HudHud Worldwide Logistics",
    "International Shipping Agency (ISAC / ISCO)",
    "Arroban International Shipping",
    "Gazelle Express Services",
    "SKY Shipping & Logistics",
    "Addawam Cargo",
    "Jumhouria Bank",
    "Libyan Foreign Bank",
    "Bank of Commerce & Development",
    "Bank ABC Libya (First Gulf Libyan Bank)",
}
SENT = {
    "HudHud Worldwide Logistics",
    "International Shipping Agency (ISAC / ISCO)",
    "Arroban International Shipping",
    "Gazelle Express Services",
}

# ---------------- derived ----------------
def channel(x):
    e = bool(x["emails"]); f = bool(x["form"]); p = bool(x["phones"])
    if "CAPTCHA" in x["verify"]: return "نموذج موقع (CAPTCHA)"
    if e and f: return "بريد إلكتروني + نموذج"
    if e: return "بريد إلكتروني"
    if f: return "نموذج موقع"
    if p: return "هاتف"
    return "—"

def msg_type(x):
    return "رسالة شركات الشحن" if x["type"] == "شحن" else "رسالة المصارف"

for x in S:
    x["channel"] = channel(x)
    x["msg"] = msg_type(x)

os.makedirs("output", exist_ok=True)

# base csv
base_cols = ["اسم الجهة","النوع","النوع الفرعي","رابط الموقع","البريد الإلكتروني","الهاتف","واتساب",
             "نموذج التواصل","القسم/الإدارة","مصدر التحقق","حالة التحقق","الأولوية","ملاحظات"]
with open("01_قاعدة_الجهات.csv","w",encoding="utf-8-sig",newline="") as f:
    w = csv.writer(f)
    w.writerow(base_cols)
    for x in S:
        w.writerow([x["name"],x["type"],x["sub"],x["site"],x["emails"],x["phones"],x["wa"],
                    x["form"],x["dept"],x["source"],x["verify"],x["prio"],x["notes"]])

# log csv
log_cols = ["اسم الجهة","النوع","رابط الموقع","البريد أو الهاتف","قناة التواصل","الرسالة المستخدمة",
            "تاريخ الإرسال","حالة الإرسال","الرد المستلم","هل تقبل التعامل مع الأفراد؟",
            "هل تسمح بشحن المنتجات من ليبيا؟","هل يمكن استقبال الأموال في ليبيا؟",
            "الرسوم والشروط","التصنيف (A/B/C/D)","الإجراء التالي"]
with open("02_سجل_المتابعة.csv","w",encoding="utf-8-sig",newline="") as f:
    w = csv.writer(f)
    w.writerow(log_cols)
    for x in S:
        contact = x["emails"] if x["emails"] else (x["phones"] if x["phones"] else x["form"])
        if x["name"] in SENT:
            status = "أُرسلت"
            nxt = "المتابعة الآن — انتظر ردوداً خلال 3–5 أيام عمل"
        elif x["name"] in READY:
            status = "جاهزة — بانتظار إرسال المستخدم"
            nxt = "مراجعة الرسالة في 05_رسائل_الدفعة_الأولى ثم الإرسال من w@w.com.ly وتسجيل التاريخ"
        else:
            status = "لم يُرسل"
            nxt = "الدفعة الثانية — بعد ردود/متابعة الدفعة الأولى"
        w.writerow([x["name"],x["type"],x["site"],contact,x["channel"],x["msg"],
                    "2026-12-07" if x["name"] in SENT else "",
                    status,"","","","","","",nxt])

# dashboard
data = []
for x in S:
    data.append({
        "name": x["name"], "type": x["type"], "sub": x["sub"], "site": x["site"],
        "emails": x["emails"], "phones": x["phones"], "wa": x["wa"], "form": x["form"],
        "dept": x["dept"], "source": x["source"], "verify": x["verify"],
        "prio": x["prio"], "notes": x["notes"], "channel": x["channel"], "msg": x["msg"],
        "batch": 1 if x["name"] in READY else 0
    })

total = len(S)
ships = sum(1 for x in S if x["type"]=="شحن")
banks = total - ships
verified = sum(1 for x in S if x["verify"].startswith("مؤكد"))
partial = sum(1 for x in S if "جزئي" in x["verify"])
down = sum(1 for x in S if x["verify"]=="متوقف" or "غير متاح" in x["verify"])
hi = sum(1 for x in S if x["prio"]==1)
ready = len(READY)

def esc(s): return html.escape(str(s), quote=True)

rows = []
for x in S:
    contact = x["emails"].replace("؛","<br>") if x["emails"] else (x["phones"].replace("؛","<br>") if x["phones"] else "—")
    link = f'<a href="{esc(x["site"])}" target="_blank" rel="noopener">{esc(x["site"])}</a>' if x["site"] else "—"
    badge = "b-hi" if x["prio"]==1 else ("b-mid" if x["prio"]==2 else "b-low")
    vclass = "v-ok" if x["verify"].startswith("مؤكد") else ("v-part" if "جزئي" in x["verify"] else "v-down")
    is_ready = x["name"] in READY
    is_sent = x["name"] in SENT
    st_txt = "أُرسلت" if is_sent else ("رسالة جاهزة" if is_ready else "لم يُرسل")
    st_cls = "st st-sent" if is_sent else ("st st-ready" if is_ready else "st")
    rows.append(f"""<tr data-type="{esc(x['type'])}" data-prio="{x['prio']}" data-verify="{esc(x['verify'])}" data-batch="{1 if is_ready else 0}">
<td><strong>{esc(x['name'])}</strong><br><span class="muted">{esc(x['sub'])}</span></td>
<td>{esc(x['type'])}</td><td>{link}</td><td class="contact">{contact}</td>
<td>{esc(x['channel'])}</td><td><span class="{vclass}">{esc(x['verify'])}</span></td>
<td><span class="{badge}">P{x['prio']}</span></td><td><span class="{st_cls}">{st_txt}</span></td></tr>""")

html_doc = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>لوحة متابعة المراسلات — ليبيا</title>
<style>
:root{{--bg:#0f1115;--card:#171a21;--line:#262b36;--txt:#e8eaf0;--mut:#9098a8;--accent:#c9a227;--ok:#2ecc71;--part:#f1c40f;--down:#e74c3c}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--txt);font-family:"Segoe UI",Tahoma,Arial,sans-serif}}
.wrap{{max-width:1400px;margin:0 auto;padding:28px 20px 60px}}
header{{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;border-bottom:1px solid var(--line);padding-bottom:18px;margin-bottom:22px}}
h1{{margin:0;font-size:26px}} .sub{{color:var(--mut);font-size:13px;margin-top:6px}}
.badge-note{{background:#2a2410;color:#f3d36b;border:1px solid #5c4b16;padding:8px 12px;border-radius:8px;font-size:12px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-bottom:20px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px}}
.card .n{{font-size:30px;font-weight:700;color:var(--accent)}} .card .l{{font-size:12px;color:var(--mut);margin-top:4px}}
.toolbar{{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}}
button{{background:var(--card);color:var(--txt);border:1px solid var(--line);border-radius:99px;padding:8px 14px;font-size:13px;cursor:pointer}}
button.on{{background:var(--accent);color:#15130a;border-color:var(--accent);font-weight:700}}
.search{{background:var(--card);border:1px solid var(--line);border-radius:99px;padding:8px 14px;color:var(--txt);min-width:240px;outline:none}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:13px}}
th{{background:#1d212a;text-align:right;padding:11px 10px;color:#cfd4de;font-weight:600;white-space:nowrap}}
td{{padding:10px;border-top:1px solid var(--line);vertical-align:top}}
tr:hover td{{background:#1b1f28}} a{{color:#8fb7ff;text-decoration:none;font-size:12px}} .muted{{color:var(--mut);font-size:11px}} .contact{{font-size:12px;line-height:1.6}}
.b-hi{{background:#3a2a0b;color:#f5c84c;padding:2px 8px;border-radius:99px;font-size:11px}}
.b-mid{{background:#20293a;color:#9db8e8;padding:2px 8px;border-radius:99px;font-size:11px}}
.b-low{{background:#262626;color:#aaa;padding:2px 8px;border-radius:99px;font-size:11px}}
.v-ok{{color:var(--ok)}} .v-part{{color:var(--part)}} .v-down{{color:var(--down)}}
.st{{color:var(--mut);font-size:11px;border:1px dashed #3a4150;padding:2px 8px;border-radius:99px}}
.st-ready{{color:#8ee6a8;border:1px solid #2b5c3a;background:#12241a;border-style:solid}}
.st-sent{{color:#8ee6a8;border:1px solid #2b5c3a;background:#12241a;border-style:solid}}
footer{{margin-top:22px;color:var(--mut);font-size:12px;line-height:1.8}}
@media(max-width:700px){{.cards{{grid-template-columns:repeat(2,1fr)}} th:nth-child(3),td:nth-child(3){{display:none}}}}
</style></head><body><div class="wrap">
<header><div><h1>لوحة متابعة المراسلات — ليبيا</h1>
<div class="sub">شحن دولي وتحصيل حصيلة التصدير · المرسل: م. سيف الدين أبو شحمه · w@w.com.ly · آخر تحديث {TODAY}</div></div>
<div class="badge-note">{len(READY)-len(SENT)} رسائل جاهزة للنسخ — الإرسال يدوي من بريدك بعد المراجعة — 4 مرسلة حتى الآن</div></header>
<div class="cards">
<div class="card"><div class="n">{total}</div><div class="l">إجمالي الجهات</div></div>
<div class="card"><div class="n">{ships}</div><div class="l">شركات شحن</div></div>
<div class="card"><div class="n">{banks}</div><div class="l">مصارف ومؤسسات مالية</div></div>
<div class="card"><div class="n">{verified}</div><div class="l">بيانات مؤكدة</div></div>
<div class="card"><div class="n">{hi}</div><div class="l">أولوية أولى</div></div>
<div class="card"><div class="n">{len(READY)-len(SENT)}</div><div class="l">رسائل جاهزة للإرسال</div></div>
<div class="card"><div class="n">{len(SENT)}</div><div class="l">رسائل مرسلة</div></div>
</div>
<div class="toolbar">
<button class="on" data-f="all">الكل</button>
<button data-f="ship">شحن</button>
<button data-f="bank">مصارف</button>
<button data-f="p1">أولوية 1</button>
<button data-f="batch1">الدفعة الأولى (10)</button>
<button data-f="ok">مؤكد فقط</button>
<input class="search" id="q" placeholder="ابحث بالاسم أو البريد...">
</div>
<table><thead><tr><th>الجهة</th><th>النوع</th><th>الموقع</th><th>البريد / الهاتف</th><th>القناة</th><th>التحقق</th><th>الأولوية</th><th>الحالة</th></tr></thead>
<tbody id="tb">{''.join(rows)}</tbody></table>
<footer>
مصادر التحقق: المواقع الرسمية، دليل المصارف التجارية لمصرف ليبيا المركزي، ودليل أعضاء FIATA (ليبيا).<br>
الحالات: مؤكد = ظاهر على المصدر الرسمي · جزئي = نموذج فقط أو بريد محمي · متوقف = الموقع لا يعمل حالياً · رسالة جاهزة = مسودة مكتوبة بانتظار إرسال المستخدم.<br>
ملاحظة: لا يوجد إرسال تلقائي. تُنسخ الرسالة من ملف الدفعة الأولى وتُرسل يدوياً، ثم يُسجَّل تاريخ الإرسال والرد في <code>02_سجل_المتابعة.csv</code>.
</footer></div>
<script>
const rows=[...document.querySelectorAll('#tb tr')];
let f='all';
function apply(){{const q=document.getElementById('q').value.trim().toLowerCase();
 rows.forEach(r=>{{const t=r.dataset.type,p=r.dataset.prio,v=r.dataset.verify,b=r.dataset.batch;
  let ok=(f==='all')||(f==='ship'&&t==='شحن')||(f==='bank'&&t!=='شحن')||(f==='p1'&&p==='1')||(f==='batch1'&&b==='1')||(f==='ok'&&v.startsWith('مؤكد'));
  if(q) ok=ok&&r.innerText.toLowerCase().includes(q); r.style.display=ok?'':'none';}});}}
document.querySelectorAll('.toolbar button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.toolbar button').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;apply();}});
document.getElementById('q').oninput=apply;
</script></body></html>"""

with open("04_لوحة_المتابعة.html","w",encoding="utf-8") as f:
    f.write(html_doc)

with open("data.json","w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=1)

print("total",total,"ships",ships,"banks",banks,"verified",verified,"partial",partial,"down",down,"prio1",hi,"ready",ready)
print("files:", os.listdir("."))
