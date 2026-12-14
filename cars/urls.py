from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CarViewSet,
    car_list_page,
    car_detail_page,
    car_create_page,
    car_update_page,
    car_delete_page,
)



# 创建路由
router = DefaultRouter()

# 注册汽车API接口
router.register(
    r'cars',
    CarViewSet,
    basename='car'
)

# 配置访问地址
urlpatterns = [
    path('', include(router.urls)),
]

# ===== 第五次作业：网页路由 =====

from django.urls import path
from .views import (
    car_list_page,
    car_detail_page,
    car_create_page,
    car_update_page,
    car_delete_page
)

# 汽车网页路由
urlpatterns += [
    # 汽车列表和搜索
    path('web/', car_list_page, name='car_list_page'),

    # 添加汽车
    path('web/add/', car_create_page, name='car_create_page'),

    # 汽车详细信息
    path('web/<int:pk>/', car_detail_page,
         name='car_detail_page'),

    # 编辑汽车
    path('web/<int:pk>/edit/', car_update_page,
         name='car_update_page'),

    # 删除汽车
    path('web/<int:pk>/delete/', car_delete_page,
         name='car_delete_page'),
]


# ===== 第五次作业：HTML网页路由 =====

from .views import (
    car_list_page,
    car_detail_page,
    car_create_page,
    car_update_page,
    car_delete_page,
)

# 汽车列表
urlpatterns += [
    path('web/', car_list_page, name='car_list_page'),

    # 汽车详情
    path('web/<int:pk>/', car_detail_page,
         name='car_detail_page'),

    # 添加汽车
    path('web/create/', car_create_page,
         name='car_create_page'),

    # 编辑汽车
    path('web/<int:pk>/edit/', car_update_page,
         name='car_update_page'),

    # 删除汽车
    path('web/<int:pk>/delete/', car_delete_page,
         name='car_delete_page'),
]
