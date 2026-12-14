
# Django后台管理
from django.contrib import admin

# URL路由
from django.urls import path, include

# 用户登录和退出
from django.contrib.auth import views as auth_views

# 页面重定向
from django.views.generic import RedirectView

urlpatterns = [

    # Django后台
    path('admin/', admin.site.urls),

    # 汽车REST API和网页路由
    path('api/', include('cars.urls')),

    # 用户登录
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    # 用户退出
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # 首页跳转到汽车列表
    path(
        '',
        RedirectView.as_view(
            pattern_name='car_list_page'
        ),
        name='home'
    ),
]
