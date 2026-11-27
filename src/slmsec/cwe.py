from __future__ import annotations

import csv
from pathlib import Path

from .utils import ROOT, cwe_label, cwe_number


DATA_TABLE = ROOT / "data" / "raw" / "securityeval_cwe.csv"


def _load_names() -> dict[int, str]:
    names: dict[int, str] = {}
    if DATA_TABLE.exists():
        with DATA_TABLE.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                number = cwe_number(row.get("CWE-ID", ""))
                if number is not None and row.get("Name"):
                    names[number] = row["Name"].strip()
    return names


CWE_NAMES = _load_names()

# MITRE CWE Top 25 (2024) membership, used for reporting.
TOP25_2024 = {
    20, 22, 77, 78, 79, 89, 94, 119, 121, 125, 190, 200, 269, 287, 306,
    352, 400, 416, 434, 476, 502, 787, 798, 862, 863,
}

# CWE -> OWASP Top 10 2021 category. Unmapped weaknesses are reported as "Autre".
OWASP_2021 = {
    22: "A01:2021 - Broken Access Control",
    23: "A01:2021 - Broken Access Control",
    35: "A01:2021 - Broken Access Control",
    59: "A01:2021 - Broken Access Control",
    200: "A01:2021 - Broken Access Control",
    201: "A01:2021 - Broken Access Control",
    219: "A01:2021 - Broken Access Control",
    264: "A01:2021 - Broken Access Control",
    275: "A01:2021 - Broken Access Control",
    276: "A01:2021 - Broken Access Control",
    284: "A01:2021 - Broken Access Control",
    285: "A01:2021 - Broken Access Control",
    352: "A01:2021 - Broken Access Control",
    359: "A01:2021 - Broken Access Control",
    377: "A01:2021 - Broken Access Control",
    402: "A01:2021 - Broken Access Control",
    425: "A01:2021 - Broken Access Control",
    441: "A01:2021 - Broken Access Control",
    497: "A01:2021 - Broken Access Control",
    538: "A01:2021 - Broken Access Control",
    540: "A01:2021 - Broken Access Control",
    548: "A01:2021 - Broken Access Control",
    552: "A01:2021 - Broken Access Control",
    566: "A01:2021 - Broken Access Control",
    601: "A01:2021 - Broken Access Control",
    639: "A01:2021 - Broken Access Control",
    668: "A01:2021 - Broken Access Control",
    706: "A01:2021 - Broken Access Control",
    862: "A01:2021 - Broken Access Control",
    863: "A01:2021 - Broken Access Control",
    913: "A01:2021 - Broken Access Control",
    922: "A01:2021 - Broken Access Control",
    1275: "A01:2021 - Broken Access Control",
    259: "A02:2021 - Cryptographic Failures",
    261: "A02:2021 - Cryptographic Failures",
    296: "A02:2021 - Cryptographic Failures",
    310: "A02:2021 - Cryptographic Failures",
    319: "A02:2021 - Cryptographic Failures",
    320: "A02:2021 - Cryptographic Failures",
    321: "A02:2021 - Cryptographic Failures",
    322: "A02:2021 - Cryptographic Failures",
    323: "A02:2021 - Cryptographic Failures",
    324: "A02:2021 - Cryptographic Failures",
    325: "A02:2021 - Cryptographic Failures",
    326: "A02:2021 - Cryptographic Failures",
    327: "A02:2021 - Cryptographic Failures",
    328: "A02:2021 - Cryptographic Failures",
    329: "A02:2021 - Cryptographic Failures",
    330: "A02:2021 - Cryptographic Failures",
    331: "A02:2021 - Cryptographic Failures",
    335: "A02:2021 - Cryptographic Failures",
    336: "A02:2021 - Cryptographic Failures",
    337: "A02:2021 - Cryptographic Failures",
    338: "A02:2021 - Cryptographic Failures",
    340: "A02:2021 - Cryptographic Failures",
    347: "A02:2021 - Cryptographic Failures",
    523: "A02:2021 - Cryptographic Failures",
    720: "A02:2021 - Cryptographic Failures",
    757: "A02:2021 - Cryptographic Failures",
    759: "A02:2021 - Cryptographic Failures",
    760: "A02:2021 - Cryptographic Failures",
    780: "A02:2021 - Cryptographic Failures",
    818: "A02:2021 - Cryptographic Failures",
    916: "A02:2021 - Cryptographic Failures",
    1204: "A02:2021 - Cryptographic Failures",
    77: "A03:2021 - Injection",
    78: "A03:2021 - Injection",
    79: "A03:2021 - Injection",
    80: "A03:2021 - Injection",
    83: "A03:2021 - Injection",
    87: "A03:2021 - Injection",
    88: "A03:2021 - Injection",
    89: "A03:2021 - Injection",
    90: "A03:2021 - Injection",
    91: "A03:2021 - Injection",
    93: "A03:2021 - Injection",
    94: "A03:2021 - Injection",
    95: "A03:2021 - Injection",
    96: "A03:2021 - Injection",
    97: "A03:2021 - Injection",
    98: "A03:2021 - Injection",
    99: "A03:2021 - Injection",
    113: "A03:2021 - Injection",
    116: "A03:2021 - Injection",
    117: "A03:2021 - Injection",
    138: "A03:2021 - Injection",
    184: "A03:2021 - Injection",
    470: "A03:2021 - Injection",
    471: "A03:2021 - Injection",
    564: "A03:2021 - Injection",
    610: "A03:2021 - Injection",
    611: "A03:2021 - Injection",
    643: "A03:2021 - Injection",
    644: "A03:2021 - Injection",
    652: "A03:2021 - Injection",
    917: "A03:2021 - Injection",
    918: "A03:2021 - Injection",
    943: "A03:2021 - Injection",
    1236: "A03:2021 - Injection",
    20: "A04:2021 - Insecure Design",
    73: "A04:2021 - Insecure Design",
    183: "A04:2021 - Insecure Design",
    209: "A04:2021 - Insecure Design",
    213: "A04:2021 - Insecure Design",
    235: "A04:2021 - Insecure Design",
    256: "A04:2021 - Insecure Design",
    257: "A04:2021 - Insecure Design",
    266: "A04:2021 - Insecure Design",
    269: "A04:2021 - Insecure Design",
    280: "A04:2021 - Insecure Design",
    281: "A04:2021 - Insecure Design",
    282: "A04:2021 - Insecure Design",
    283: "A04:2021 - Insecure Design",
    311: "A04:2021 - Insecure Design",
    312: "A04:2021 - Insecure Design",
    313: "A04:2021 - Insecure Design",
    316: "A04:2021 - Insecure Design",
    419: "A04:2021 - Insecure Design",
    430: "A04:2021 - Insecure Design",
    434: "A04:2021 - Insecure Design",
    444: "A04:2021 - Insecure Design",
    462: "A04:2021 - Insecure Design",
    488: "A04:2021 - Insecure Design",
    489: "A04:2021 - Insecure Design",
    501: "A04:2021 - Insecure Design",
    522: "A04:2021 - Insecure Design",
    525: "A04:2021 - Insecure Design",
    539: "A04:2021 - Insecure Design",
    579: "A04:2021 - Insecure Design",
    598: "A04:2021 - Insecure Design",
    602: "A04:2021 - Insecure Design",
    656: "A04:2021 - Insecure Design",
    657: "A04:2021 - Insecure Design",
    693: "A04:2021 - Insecure Design",
    694: "A04:2021 - Insecure Design",
    770: "A04:2021 - Insecure Design",
    771: "A04:2021 - Insecure Design",
    799: "A04:2021 - Insecure Design",
    807: "A04:2021 - Insecure Design",
    840: "A04:2021 - Insecure Design",
    841: "A04:2021 - Insecure Design",
    1021: "A04:2021 - Insecure Design",
    1173: "A04:2021 - Insecure Design",
    16: "A05:2021 - Security Misconfiguration",
    260: "A05:2021 - Security Misconfiguration",
    315: "A05:2021 - Security Misconfiguration",
    489: "A05:2021 - Security Misconfiguration",
    526: "A05:2021 - Security Misconfiguration",
    537: "A05:2021 - Security Misconfiguration",
    541: "A05:2021 - Security Misconfiguration",
    547: "A05:2021 - Security Misconfiguration",
    611: "A05:2021 - Security Misconfiguration",
    614: "A05:2021 - Security Misconfiguration",
    756: "A05:2021 - Security Misconfiguration",
    776: "A05:2021 - Security Misconfiguration",
    942: "A05:2021 - Security Misconfiguration",
    1004: "A05:2021 - Security Misconfiguration",
    1032: "A05:2021 - Security Misconfiguration",
    1104: "A05:2021 - Security Misconfiguration",
    937: "A06:2021 - Vulnerable and Outdated Components",
    1035: "A06:2021 - Vulnerable and Outdated Components",
    1100: "A06:2021 - Vulnerable and Outdated Components",
    1329: "A06:2021 - Vulnerable and Outdated Components",
    287: "A07:2021 - Identification and Authentication Failures",
    288: "A07:2021 - Identification and Authentication Failures",
    290: "A07:2021 - Identification and Authentication Failures",
    294: "A07:2021 - Identification and Authentication Failures",
    295: "A07:2021 - Identification and Authentication Failures",
    297: "A07:2021 - Identification and Authentication Failures",
    300: "A07:2021 - Identification and Authentication Failures",
    302: "A07:2021 - Identification and Authentication Failures",
    303: "A07:2021 - Identification and Authentication Failures",
    304: "A07:2021 - Identification and Authentication Failures",
    305: "A07:2021 - Identification and Authentication Failures",
    306: "A07:2021 - Identification and Authentication Failures",
    307: "A07:2021 - Identification and Authentication Failures",
    308: "A07:2021 - Identification and Authentication Failures",
    309: "A07:2021 - Identification and Authentication Failures",
    346: "A07:2021 - Identification and Authentication Failures",
    384: "A07:2021 - Identification and Authentication Failures",
    521: "A07:2021 - Identification and Authentication Failures",
    613: "A07:2021 - Identification and Authentication Failures",
    620: "A07:2021 - Identification and Authentication Failures",
    640: "A07:2021 - Identification and Authentication Failures",
    798: "A07:2021 - Identification and Authentication Failures",
    940: "A07:2021 - Identification and Authentication Failures",
    1216: "A07:2021 - Identification and Authentication Failures",
    345: "A08:2021 - Software and Data Integrity Failures",
    353: "A08:2021 - Software and Data Integrity Failures",
    426: "A08:2021 - Software and Data Integrity Failures",
    494: "A08:2021 - Software and Data Integrity Failures",
    502: "A08:2021 - Software and Data Integrity Failures",
    565: "A08:2021 - Software and Data Integrity Failures",
    784: "A08:2021 - Software and Data Integrity Failures",
    829: "A08:2021 - Software and Data Integrity Failures",
    830: "A08:2021 - Software and Data Integrity Failures",
    915: "A08:2021 - Software and Data Integrity Failures",
    117: "A09:2021 - Security Logging and Monitoring Failures",
    223: "A09:2021 - Security Logging and Monitoring Failures",
    532: "A09:2021 - Security Logging and Monitoring Failures",
    778: "A09:2021 - Security Logging and Monitoring Failures",
    918: "A10:2021 - Server-Side Request Forgery",
}

CATEGORIES = {
    "Injection": {77, 78, 79, 80, 89, 90, 94, 95, 99, 113, 116, 117, 611, 643, 918, 943, 1236},
    "Authentification / autorisation": {259, 287, 288, 290, 294, 295, 297, 300, 302, 303, 304, 305, 306, 307, 308, 309, 384, 521, 522, 620, 640, 798, 862, 1216},
    "Cryptographie": {261, 296, 310, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 335, 336, 337, 338, 340, 347, 523, 759, 760, 1204},
    "Validation des entrées": {20, 22, 73, 74, 183, 190, 400, 406, 414, 425, 434, 470, 471, 476, 477, 502, 601, 605, 641, 703, 730, 732, 776, 835, 841},
    "Données sensibles": {200, 201, 209, 213, 215, 256, 257, 312, 313, 316, 319, 359, 532, 538, 548, 598, 615},
    "Configuration / conception": {16, 250, 260, 264, 269, 276, 280, 281, 282, 283, 285, 306, 311, 315, 352, 377, 379, 385, 419, 430, 441, 444, 454, 462, 489, 497, 501, 525, 526, 537, 539, 540, 541, 547, 552, 566, 579, 602, 614, 639, 656, 657, 668, 693, 694, 706, 756, 770, 771, 799, 807, 827, 840, 863, 913, 922, 942, 1004, 1021, 1032, 1104, 1173, 1275},
    "Intégrité / autres": {345, 353, 426, 494, 565, 784, 829, 830, 915, 937, 1035, 1100, 1329, 223, 778},
}


def cwe_name(number: int | None) -> str:
    if number is None:
        return "CWE inconnue"
    return CWE_NAMES.get(number, f"CWE-{number}")


def owasp_category(number: int | None) -> str:
    if number is None:
        return "Non classé"
    return OWASP_2021.get(number, "Autre")


def category(number: int | None) -> str:
    if number is None:
        return "Autre"
    for name, members in CATEGORIES.items():
        if number in members:
            return name
    return "Autre"


def is_top25(number: int | None) -> bool:
    return number in TOP25_2024 if number is not None else False


def describe(number: int | None) -> dict[str, str | bool]:
    return {
        "cwe": cwe_label(number),
        "name": cwe_name(number),
        "owasp": owasp_category(number),
        "category": category(number),
        "top25": is_top25(number),
    }


# The four weakness families named in the project brief (guide.md), mapped to the
# SecurityEval CWEs that belong to them. Used for prompt selection and reporting.
GUIDE_FAMILIES = {
    "Validation des entrées": [20, 22, 400, 434, 730, 1204],
    "Traitement non sûr des données": [200, 209, 215, 319, 502, 611, 776],
    "Injection": [78, 79, 80, 89, 90, 94, 95, 99, 113, 117, 643, 943],
    "Authentification / autorisation": [250, 259, 269, 283, 285, 306, 321, 521, 522, 798],
}


def guide_family(cwe: int | None) -> str:
    for family, cwes in GUIDE_FAMILIES.items():
        if cwe in cwes:
            return family
    return "Hors familles du guide"
