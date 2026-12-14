from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


# 判断用户是否为管理员
def is_admin(user):
    return user.is_authenticated and user.is_staff


# 自定义管理员权限装饰器
def admin_required(view_func):

    # 保留原函数的信息
    @wraps(view_func)

    # 要求用户必须登录
    @login_required
    def wrapper(request, *args, **kwargs):

        # 普通客户禁止访问管理功能
        if not is_admin(request.user):
            raise PermissionDenied

        # 管理员正常执行原来的函数
        return view_func(request, *args, **kwargs)

    return wrapper