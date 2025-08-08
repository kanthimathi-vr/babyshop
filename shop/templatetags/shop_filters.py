from django import template

register = template.Library()

@register.filter
def to_range(start, end):
    return range(start, end + 1)


@register.filter
def mul(value, arg):
    """Multiply the value by the argument"""
    try:
        return value * arg
    except Exception:
        return ''