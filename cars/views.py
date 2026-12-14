from rest_framework import viewsets, filters, permissions
from rest_framework.pagination import PageNumberPagination

from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required

from .models import Car
from .serializers import CarSerializer
from .forms import CarForm

# 导入独立的管理员权限装饰器
from .decorators import admin_required


# ===== REST API 权限管理 =====

class IsAdminOrReadOnly(permissions.BasePermission):

    def has_permission(self, request, view):

        # 普通登录用户只能查看数据
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated

        # 只有管理员可以添加、修改和删除
        return (
            request.user.is_authenticated
            and request.user.is_staff
        )


# ===== API 分页 =====

class CarPagination(PageNumberPagination):

    # 默认每页显示5辆汽车
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 100


# ===== 汽车 REST API =====

class CarViewSet(viewsets.ModelViewSet):

    # 获取数据库中的所有汽车
    queryset = Car.objects.all().order_by('id')

    # 序列化器：转换汽车数据
    serializer_class = CarSerializer

    # 分页设置
    pagination_class = CarPagination

    # 搜索功能
    filter_backends = [filters.SearchFilter]
    search_fields = ['brand', 'model', 'color']

    # API 权限控制
    permission_classes = [IsAdminOrReadOnly]


# ===== 汽车列表页面 =====

# 用户必须登录
@login_required
def car_list_page(request):

    cars = Car.objects.all().order_by('id')

    # 获取搜索框中的内容
    search = request.GET.get('search', '')

    if search:
        # 根据品牌或型号搜索汽车
        cars = cars.filter(
            Q(brand__icontains=search) |
            Q(model__icontains=search)
        )

    # 将数据传递给HTML模板
    return render(request, 'cars/car_list.html', {
        'cars': cars,
        'search': search
    })


# ===== 汽车详情页面 =====

@login_required
def car_detail_page(request, pk):

    # 根据ID查找汽车，不存在则返回404
    car = get_object_or_404(Car, pk=pk)

    return render(request, 'cars/car_detail.html', {
        'car': car
    })


# ===== 添加汽车 =====

# 只有管理员可以访问
@admin_required
def car_create_page(request):

    if request.method == 'POST':

        # 接收表单数据
        form = CarForm(request.POST)

        # 验证数据是否合法
        if form.is_valid():

            # 保存到数据库
            form.save()

            return redirect('car_list_page')

    else:
        # 创建空白表单
        form = CarForm()

    return render(request, 'cars/car_form.html', {
        'form': form,
        'title': 'Добавить автомобиль'
    })


# ===== 修改汽车 =====

@admin_required
def car_update_page(request, pk):

    # 查找需要修改的汽车
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':

        # 修改已有汽车的数据
        form = CarForm(request.POST, instance=car)

        if form.is_valid():

            form.save()

            return redirect('car_detail_page', pk=car.pk)

    else:
        # 显示汽车原来的数据
        form = CarForm(instance=car)

    return render(request, 'cars/car_form.html', {
        'form': form,
        'car': car,
        'title': 'Редактировать автомобиль'
    })


# ===== 删除汽车 =====

@admin_required
def car_delete_page(request, pk):

    # 查找需要删除的汽车
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':

        # 确认后删除汽车
        car.delete()

        return redirect('car_list_page')

    # 显示删除确认页面
    return render(
        request,
        'cars/car_confirm_delete.html',
        {'car': car}
    )