"""مولّد تلقائياً — مكتبة pyefergy لـ APL.

مكتبة pyefergy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyefergy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEFERGY_FUNCS = {
    "باي_إيفرجي_يفيرجي": "pyefergy.Efergy",
    "باي_إيفرجي_يفيرجي_ابي_ورل": "pyefergy.Efergy.api_url",
    "باي_إيفرجي_يفيرجي_اسينك_أسبوع": "pyefergy.Efergy.async_week",
    "باي_إيفرجي_يفيرجي_اسينك_أول_بيانات": "pyefergy.Efergy.async_first_data",
    "باي_إيفرجي_يفيرجي_اسينك_بولس": "pyefergy.Efergy.async_pulse",
    "باي_إيفرجي_يفيرجي_اسينك_تاريف": "pyefergy.Efergy.async_tariff",
    "باي_إيفرجي_يفيرجي_اسينك_تشانيل_اجريجاتيد": "pyefergy.Efergy.async_channel_aggregated",
    "باي_إيفرجي_يفيرجي_اسينك_جلب_ريدينج": "pyefergy.Efergy.async_get_reading",
    "باي_إيفرجي_يفيرجي_اسينك_جلب_سيدس": "pyefergy.Efergy.async_get_sids",
    "باي_إيفرجي_يفيرجي_اسينك_جينيراتيد_كونسومبتيون_جراف": "pyefergy.Efergy.async_generated_consumption_graph",
    "باي_إيفرجي_يفيرجي_اسينك_جينيراتيد_كونسومبتيون_جراف_كوستريف": "pyefergy.Efergy.async_generated_consumption_graph_costrev",
    "باي_إيفرجي_يفيرجي_اسينك_جينيراتيد_كونسومبتيون_يكسبورت": "pyefergy.Efergy.async_generated_consumption_export",
    "باي_إيفرجي_يفيرجي_اسينك_جينيراتيد_كونسومبتيون_يمبورت": "pyefergy.Efergy.async_generated_consumption_import",
    "باي_إيفرجي_يفيرجي_اسينك_جينيراتيد_ينيرجي_ريفينوي_كاربون": "pyefergy.Efergy.async_generated_energy_revenue_carbon",
    "باي_إيفرجي_يفيرجي_اسينك_ستاتوس": "pyefergy.Efergy.async_status",
    "باي_إيفرجي_يفيرجي_اسينك_سنة": "pyefergy.Efergy.async_year",
    "باي_إيفرجي_يفيرجي_اسينك_شهر": "pyefergy.Efergy.async_month",
    "باي_إيفرجي_يفيرجي_اسينك_ضبط_بودجيت": "pyefergy.Efergy.async_set_budget",
    "باي_إيفرجي_يفيرجي_اسينك_فوريكاست": "pyefergy.Efergy.async_forecast",
    "باي_إيفرجي_يفيرجي_اسينك_كاربون": "pyefergy.Efergy.async_carbon",
    "باي_إيفرجي_يفيرجي_اسينك_كاونتري_قائمة": "pyefergy.Efergy.async_country_list",
    "باي_إيفرجي_يفيرجي_اسينك_كومب_أسبوع": "pyefergy.Efergy.async_comp_week",
    "باي_إيفرجي_يفيرجي_اسينك_كومب_سنة": "pyefergy.Efergy.async_comp_year",
    "باي_إيفرجي_يفيرجي_اسينك_كومب_شهر": "pyefergy.Efergy.async_comp_month",
    "باي_إيفرجي_يفيرجي_اسينك_كومب_كومبينيد": "pyefergy.Efergy.async_comp_combined",
    "باي_إيفرجي_يفيرجي_اسينك_كومب_يوم": "pyefergy.Efergy.async_comp_day",
    "باي_إيفرجي_يفيرجي_اسينك_كونسومبتيون_كو_2_جراف": "pyefergy.Efergy.async_consumption_co2_graph",
    "باي_إيفرجي_يفيرجي_اسينك_ماك": "pyefergy.Efergy.async_mac",
    "باي_إيفرجي_يفيرجي_اسينك_ماك_ستاتوس": "pyefergy.Efergy.async_mac_status",
    "باي_إيفرجي_يفيرجي_اسينك_هاوسيهولد": "pyefergy.Efergy.async_household",
    "باي_إيفرجي_يفيرجي_اسينك_هاوسيهولد_بيانات_ريفيرينك": "pyefergy.Efergy.async_household_data_reference",
    "باي_إيفرجي_يفيرجي_اسينك_هيد_سيمبل_تاريف": "pyefergy.Efergy.async_hid_simple_tarrif",
    "باي_إيفرجي_يفيرجي_اسينك_هيستوريكال_قيم": "pyefergy.Efergy.async_historical_values",
    "باي_إيفرجي_يفيرجي_اسينك_وقت_سيريس": "pyefergy.Efergy.async_time_series",
    "باي_إيفرجي_يفيرجي_اسينك_ويثير": "pyefergy.Efergy.async_weather",
    "باي_إيفرجي_يفيرجي_اسينك_يستيماتيد_كومبينيد": "pyefergy.Efergy.async_estimated_combined",
    "باي_إيفرجي_يفيرجي_اسينك_يوم": "pyefergy.Efergy.async_day",
    "باي_إيفرجي_يفيرجي_حدّث_بارامس": "pyefergy.Efergy.update_params",
    "باي_إيفرجي_يكسيبتيونس_API_استدعاء_حد": "pyefergy.exceptions.APICallLimit",
    "باي_إيفرجي_يكسيبتيونس_بيانات_خطأ": "pyefergy.exceptions.DataError",
    "باي_إيفرجي_يكسيبتيونس_سيرفيك_خطأ": "pyefergy.exceptions.ServiceError",
    "باي_إيفرجي_يكسيبتيونس_كونيكت_خطأ": "pyefergy.exceptions.ConnectError",
    "باي_إيفرجي_يكسيبتيونس_ينفاليد_اوث": "pyefergy.exceptions.InvalidAuth",
    "باي_إيفرجي_يكسيبتيونس_ينفاليد_بيريود": "pyefergy.exceptions.InvalidPeriod",
    "باي_إيفرجي_يكسيبتيونس_ينفاليد_كورينسي": "pyefergy.exceptions.InvalidCurrency",
    "باي_إيفرجي_يكسيبتيونس_ينفاليد_وفسيت": "pyefergy.exceptions.InvalidOffset",
}

PYEFERGY_CONSTS = {
    "باي_إيفرجي_COST": "pyefergy.COST",
    "باي_إيفرجي_DATA": "pyefergy.DATA",
    "باي_إيفرجي_DESC": "pyefergy.DESC",
    "باي_إيفرجي_ERROR": "pyefergy.ERROR",
    "باي_إيفرجي_HID": "pyefergy.HID",
    "باي_إيفرجي_ID": "pyefergy.ID",
    "باي_إيفرجي_MAC": "pyefergy.MAC",
    "باي_إيفرجي_MORE": "pyefergy.MORE",
    "باي_إيفرجي_SID": "pyefergy.SID",
    "باي_إيفرجي_SUM": "pyefergy.SUM",
    "باي_إيفرجي_TYPE": "pyefergy.TYPE",
    "باي_إيفرجي_UTC_وفسيت": "pyefergy.UTC_OFFSET",
    "باي_إيفرجي_افتراضي_TYPE": "pyefergy.DEFAULT_TYPE",
    "باي_إيفرجي_افتراضي_بيريود": "pyefergy.DEFAULT_PERIOD",
    "باي_إيفرجي_ستاتوس": "pyefergy.STATUS",
    "باي_إيفرجي_فيرسيون": "pyefergy.VERSION",
    "باي_إيفرجي_كاتشيتل": "pyefergy.CACHETTL",
    "باي_إيفرجي_كورينسي": "pyefergy.CURRENCY",
    "باي_إيفرجي_ليستوفماكس": "pyefergy.LISTOFMACS",
    "باي_إيفرجي_مهلة": "pyefergy.TIMEOUT",
    "باي_إيفرجي_ينستانت": "pyefergy.INSTANT",
}

IMPORT_MODULES = ['pyefergy', 'pyefergy.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:pyefergy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEFERGY_HELP = [
    "# pyefergy - مكتبة pyefergy للغة APL",
]

_PYEFERGY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyefergy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEFERGY_CONSTS:
        return PYEFERGY_CONSTS[word]
    if word in PYEFERGY_FUNCS:
        return PYEFERGY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEFERGY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEFERGY_TOKEN.sub(_pyefergy_replace, text)
