"""Product presentation only: no authorization, storage, or request side effects."""
from types import MappingProxyType

BRAND_NAME = '超級有料的搶答系統'
LABELS = MappingProxyType({
    'home_question': '你是？', 'teacher': '老師', 'student': '學生',
    'home': '回首頁', 'code': '課堂碼：', 'group': '組別：',
})


def template_context():
    return {'site_brand_name': BRAND_NAME, 'site_labels': LABELS}
