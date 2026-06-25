# apps/core/templatetags/auth_extras.py
from django import template
from django.contrib.auth.models import Group

register = template.Library()

@register.filter(name='has_group')
def has_group(user, group_name):
    """
    Cek apakah user memiliki grup tertentu.
    Gunakan di template: {% if user|has_group:"Admin" %}
    """
    try:
        groups = user.groups.all().values_list('name', flat=True)
        return group_name in groups
    except:
        return False

@register.filter(name='in_groups')
def in_groups(user, group_names):
    """
    Cek apakah user memiliki salah satu dari beberapa grup.
    Gunakan di template: {% if user|in_groups:"Admin,Editor" %}
    """
    try:
        group_list = [g.strip() for g in group_names.split(',')]
        user_groups = user.groups.all().values_list('name', flat=True)
        return any(group in user_groups for group in group_list)
    except:
        return False