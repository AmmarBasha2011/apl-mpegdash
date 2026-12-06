"""مولّد تلقائياً — مكتبة mpegdash لـ APL.

مكتبة mpegdash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mpegdash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPEGDASH_FUNCS = {
    "مبيجداش_بارسير_مبيجداش_بارسير": "mpegdash.parser.MPEGDASHParser",
    "مبيجداش_بارسير_مبيجداش_بارسير_اكتب": "mpegdash.parser.MPEGDASHParser.write",
    "مبيجداش_بارسير_مبيجداش_بارسير_بارس": "mpegdash.parser.MPEGDASHParser.parse",
    "مبيجداش_بارسير_مبيجداش_بارسير_توبريتيكسمل": "mpegdash.parser.MPEGDASHParser.toprettyxml",
    "مبيجداش_بارسير_مبيجداش_بارسير_جلب_اس_دوك": "mpegdash.parser.MPEGDASHParser.get_as_doc",
    "مبيجداش_بارسير_مبيجداش_بارسير_حمّل_كسملدوم": "mpegdash.parser.MPEGDASHParser.load_xmldom",
    "مبيجداش_بريتيبرينتير_بريتي_برينت": "mpegdash.prettyprinter.pretty_print",
    "مبيجداش_نوديس_PSSH": "mpegdash.nodes.PSSH",
    "مبيجداش_نوديس_PSSH_اكتب": "mpegdash.nodes.PSSH.write",
    "مبيجداش_نوديس_PSSH_بارس": "mpegdash.nodes.PSSH.parse",
    "مبيجداش_نوديس_S": "mpegdash.nodes.S",
    "مبيجداش_نوديس_S_اكتب": "mpegdash.nodes.S.write",
    "مبيجداش_نوديس_S_بارس": "mpegdash.nodes.S.parse",
    "مبيجداش_نوديس_URL": "mpegdash.nodes.URL",
    "مبيجداش_نوديس_URL_اكتب": "mpegdash.nodes.URL.write",
    "مبيجداش_نوديس_URL_بارس": "mpegdash.nodes.URL.parse",
    "مبيجداش_نوديس_XML_نود": "mpegdash.nodes.XMLNode",
    "مبيجداش_نوديس_XML_نود_اكتب": "mpegdash.nodes.XMLNode.write",
    "مبيجداش_نوديس_XML_نود_بارس": "mpegdash.nodes.XMLNode.parse",
    "مبيجداش_نوديس_أساس_URL": "mpegdash.nodes.BaseURL",
    "مبيجداش_نوديس_أساس_URL_اكتب": "mpegdash.nodes.BaseURL.write",
    "مبيجداش_نوديس_أساس_URL_بارس": "mpegdash.nodes.BaseURL.parse",
    "مبيجداش_نوديس_ادابتاتيون_ضبط": "mpegdash.nodes.AdaptationSet",
    "مبيجداش_نوديس_ادابتاتيون_ضبط_اكتب": "mpegdash.nodes.AdaptationSet.write",
    "مبيجداش_نوديس_ادابتاتيون_ضبط_بارس": "mpegdash.nodes.AdaptationSet.parse",
    "مبيجداش_نوديس_بروجرام_ينفورماتيون": "mpegdash.nodes.ProgramInformation",
    "مبيجداش_نوديس_بروجرام_ينفورماتيون_اكتب": "mpegdash.nodes.ProgramInformation.write",
    "مبيجداش_نوديس_بروجرام_ينفورماتيون_بارس": "mpegdash.nodes.ProgramInformation.parse",
    "مبيجداش_نوديس_بيريود": "mpegdash.nodes.Period",
    "مبيجداش_نوديس_بيريود_اكتب": "mpegdash.nodes.Period.write",
    "مبيجداش_نوديس_بيريود_بارس": "mpegdash.nodes.Period.parse",
    "مبيجداش_نوديس_ديسكريبتور": "mpegdash.nodes.Descriptor",
    "مبيجداش_نوديس_ديسكريبتور_اكتب": "mpegdash.nodes.Descriptor.write",
    "مبيجداش_نوديس_ديسكريبتور_بارس": "mpegdash.nodes.Descriptor.parse",
    "مبيجداش_نوديس_ريبريسينتاتيون": "mpegdash.nodes.Representation",
    "مبيجداش_نوديس_ريبريسينتاتيون_أساس": "mpegdash.nodes.RepresentationBase",
    "مبيجداش_نوديس_ريبريسينتاتيون_أساس_اكتب": "mpegdash.nodes.RepresentationBase.write",
    "مبيجداش_نوديس_ريبريسينتاتيون_أساس_بارس": "mpegdash.nodes.RepresentationBase.parse",
    "مبيجداش_نوديس_ريبريسينتاتيون_اكتب": "mpegdash.nodes.Representation.write",
    "مبيجداش_نوديس_ريبريسينتاتيون_بارس": "mpegdash.nodes.Representation.parse",
    "مبيجداش_نوديس_سوب_ريبريسينتاتيون": "mpegdash.nodes.SubRepresentation",
    "مبيجداش_نوديس_سوب_ريبريسينتاتيون_اكتب": "mpegdash.nodes.SubRepresentation.write",
    "مبيجداش_نوديس_سوب_ريبريسينتاتيون_بارس": "mpegdash.nodes.SubRepresentation.parse",
    "مبيجداش_نوديس_سوبسيت": "mpegdash.nodes.Subset",
    "مبيجداش_نوديس_سوبسيت_اكتب": "mpegdash.nodes.Subset.write",
    "مبيجداش_نوديس_سوبسيت_بارس": "mpegdash.nodes.Subset.parse",
    "مبيجداش_نوديس_سيجمينت_URL": "mpegdash.nodes.SegmentURL",
    "مبيجداش_نوديس_سيجمينت_URL_اكتب": "mpegdash.nodes.SegmentURL.write",
    "مبيجداش_نوديس_سيجمينت_URL_بارس": "mpegdash.nodes.SegmentURL.parse",
    "مبيجداش_نوديس_سيجمينت_أساس": "mpegdash.nodes.SegmentBase",
    "مبيجداش_نوديس_سيجمينت_أساس_اكتب": "mpegdash.nodes.SegmentBase.write",
    "مبيجداش_نوديس_سيجمينت_أساس_بارس": "mpegdash.nodes.SegmentBase.parse",
    "مبيجداش_نوديس_سيجمينت_تيمبلات": "mpegdash.nodes.SegmentTemplate",
    "مبيجداش_نوديس_سيجمينت_تيمبلات_اكتب": "mpegdash.nodes.SegmentTemplate.write",
    "مبيجداش_نوديس_سيجمينت_تيمبلات_بارس": "mpegdash.nodes.SegmentTemplate.parse",
    "مبيجداش_نوديس_سيجمينت_تيميلين": "mpegdash.nodes.SegmentTimeline",
    "مبيجداش_نوديس_سيجمينت_تيميلين_اكتب": "mpegdash.nodes.SegmentTimeline.write",
    "مبيجداش_نوديس_سيجمينت_تيميلين_بارس": "mpegdash.nodes.SegmentTimeline.parse",
    "مبيجداش_نوديس_سيجمينت_قائمة": "mpegdash.nodes.SegmentList",
    "مبيجداش_نوديس_سيجمينت_قائمة_اكتب": "mpegdash.nodes.SegmentList.write",
    "مبيجداش_نوديس_سيجمينت_قائمة_بارس": "mpegdash.nodes.SegmentList.parse",
    "مبيجداش_نوديس_كس_نص_يليمينت": "mpegdash.nodes.XsStringElement",
    "مبيجداش_نوديس_كس_نص_يليمينت_اكتب": "mpegdash.nodes.XsStringElement.write",
    "مبيجداش_نوديس_كس_نص_يليمينت_بارس": "mpegdash.nodes.XsStringElement.parse",
    "مبيجداش_نوديس_كونتينت_بروتيكتيون": "mpegdash.nodes.ContentProtection",
    "مبيجداش_نوديس_كونتينت_بروتيكتيون_اكتب": "mpegdash.nodes.ContentProtection.write",
    "مبيجداش_نوديس_كونتينت_بروتيكتيون_بارس": "mpegdash.nodes.ContentProtection.parse",
    "مبيجداش_نوديس_كونتينت_كومبونينت": "mpegdash.nodes.ContentComponent",
    "مبيجداش_نوديس_كونتينت_كومبونينت_اكتب": "mpegdash.nodes.ContentComponent.write",
    "مبيجداش_نوديس_كونتينت_كومبونينت_بارس": "mpegdash.nodes.ContentComponent.parse",
    "مبيجداش_نوديس_مبيجداش": "mpegdash.nodes.MPEGDASH",
    "مبيجداش_نوديس_مبيجداش_اكتب": "mpegdash.nodes.MPEGDASH.write",
    "مبيجداش_نوديس_مبيجداش_بارس": "mpegdash.nodes.MPEGDASH.parse",
    "مبيجداش_نوديس_مدى": "mpegdash.nodes.Range",
    "مبيجداش_نوديس_مدى_اكتب": "mpegdash.nodes.Range.write",
    "مبيجداش_نوديس_مدى_بارس": "mpegdash.nodes.Range.parse",
    "مبيجداش_نوديس_مولتيبل_سيجمينت_أساس": "mpegdash.nodes.MultipleSegmentBase",
    "مبيجداش_نوديس_مولتيبل_سيجمينت_أساس_اكتب": "mpegdash.nodes.MultipleSegmentBase.write",
    "مبيجداش_نوديس_مولتيبل_سيجمينت_أساس_بارس": "mpegdash.nodes.MultipleSegmentBase.parse",
    "مبيجداش_نوديس_ميتريكس": "mpegdash.nodes.Metrics",
    "مبيجداش_نوديس_ميتريكس_اكتب": "mpegdash.nodes.Metrics.write",
    "مبيجداش_نوديس_ميتريكس_بارس": "mpegdash.nodes.Metrics.parse",
    "مبيجداش_نوديس_يفينت": "mpegdash.nodes.Event",
    "مبيجداش_نوديس_يفينت_اكتب": "mpegdash.nodes.Event.write",
    "مبيجداش_نوديس_يفينت_بارس": "mpegdash.nodes.Event.parse",
    "مبيجداش_نوديس_يفينت_تدفق": "mpegdash.nodes.EventStream",
    "مبيجداش_نوديس_يفينت_تدفق_اكتب": "mpegdash.nodes.EventStream.write",
    "مبيجداش_نوديس_يفينت_تدفق_بارس": "mpegdash.nodes.EventStream.parse",
    "مبيجداش_وتيلس_اكتب_اتر_قيمة": "mpegdash.utils.write_attr_value",
    "مبيجداش_وتيلس_اكتب_تشيلد_نود": "mpegdash.utils.write_child_node",
    "مبيجداش_وتيلس_اكتب_نود_قيمة": "mpegdash.utils.write_node_value",
    "مبيجداش_وتيلس_بارس_اتر_قيمة": "mpegdash.utils.parse_attr_value",
    "مبيجداش_وتيلس_بارس_تشيلد_نوديس": "mpegdash.utils.parse_child_nodes",
    "مبيجداش_وتيلس_بارس_نود_قيمة": "mpegdash.utils.parse_node_value",
}

MPEGDASH_CONSTS = {
}

IMPORT_MODULES = ['mpegdash', 'mpegdash.nodes', 'mpegdash.parser', 'mpegdash.prettyprinter', 'mpegdash.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mpegdash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPEGDASH_HELP = [
    "# mpegdash - مكتبة mpegdash للغة APL",
]

_MPEGDASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mpegdash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPEGDASH_CONSTS:
        return MPEGDASH_CONSTS[word]
    if word in MPEGDASH_FUNCS:
        return MPEGDASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPEGDASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPEGDASH_TOKEN.sub(_mpegdash_replace, text)
