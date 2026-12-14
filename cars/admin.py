from django.contrib import admin
from .models import Car


# 注册汽车模型到管理员后台
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):

    # 后台列表显示的字段
    list_display = [
        'id',
        'brand',
        'model',
        'year',
        'price_per_day',
        'is_available'
    ]

    # 右侧筛选功能
    list_filter = [
        'brand',
        'year',
        'is_available'
    ]

    # 根据品牌、型号搜索
    search_fields = [
        'brand',
        'model'
    ]

    # 按照编号排序
    ordering = ['id']
