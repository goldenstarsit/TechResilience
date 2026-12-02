import re

import nh3
from django import template
from django.utils.html import linebreaks
from django.utils.safestring import mark_safe
from html import unescape
from django.utils.html import strip_tags

register = template.Library()


@register.filter
def safe_content(value):
    if not value:
        return ''

    if not re.search(r'<\s*/?\s*[a-zA-Z][^>]*>', value):
        value = linebreaks(value, autoescape=True)

    cleaned_html = nh3.clean(
        value,
        tags={
            'a', 'p', 'br', 'h2', 'h3', 'h4',
            'strong', 'em', 'b', 'i',
            'ul', 'ol', 'li', 'blockquote',
            'code', 'pre', 'hr',
        },
        attributes={
            'a': {'href', 'title'},
        },
        url_schemes={'http', 'https', 'mailto'},
    )

    return mark_safe(cleaned_html)


@register.filter
def plain_content(value):
    if not value:
        return ''

    decoded_text = unescape(value)
    return strip_tags(decoded_text)
