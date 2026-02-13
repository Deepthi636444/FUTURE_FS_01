from django import template

register = template.Library()


@register.filter
def split(value, key):
    """
    Returns the value turned into a list split on the key.
    Usage:
        {{ value|split:"," }}
    """
    return value.split(key)


@register.filter
def strip(value):
    """
    Removes leading and trailing whitespace from a string.
    Usage:
        {{ value|strip }}
    """
    return value.strip() if isinstance(value, str) else value
