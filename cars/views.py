
# ===== 第四次作业：Django REST API =====

from functools import wraps

from rest_framework import viewsets, filters, permissions
from rest_framework.pagination import PageNumberPagination

from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .models import Car
from .serializers import CarSerializer
from .forms import CarForm


# ===== 第四次作业：API权限 =====

# 普通客户只能查看，管理员可以修改数据
class IsAdminOrReadOnly(permissions.BasePermission):

    def has_permission(self, request, view):

        # GET等只读请求允许登录用户访问
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated

        # 添加、修改、删除仅管理员可以操作
        return (
            request.user.is_authenticated
            and request.user.is_staff
        )


# 每页显示5辆汽车
class CarPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 100


# 汽车 REST API
class CarViewSet(viewsets.ModelViewSet):

    # 从数据库读取汽车
    queryset = Car.objects.all().order_by('id')

    # 使用序列化器转换数据
    serializer_class = CarSerializer

    # 设置分页
    pagination_class = CarPagination

    # 启用搜索功能
    filter_backends = [filters.SearchFilter]

    # 根据品牌、型号、颜色搜索
    search_fields = ['brand', 'model', 'color']

    # 普通客户只读，管理员可以管理汽车
    permission_classes = [IsAdminOrReadOnly]


# ===== 第六次作业：用户权限管理 =====

# 判断用户是否为管理员
def is_admin(user):
    return user.is_authenticated and user.is_staff


# 管理员权限装饰器
def admin_required(view_func):

    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):

        # 普通客户禁止访问管理功能
        if not is_admin(request.user):
            raise PermissionDenied

        # 管理员正常执行功能
        return view_func(request, *args, **kwargs)

    return wrapper


# ===== 第五次作业：汽车网页功能 =====

# 1. 显示汽车列表和搜索
@login_required
def car_list_page(request):

    # 从数据库读取所有汽车
    cars = Car.objects.all().order_by('id')

    # 获取搜索框输入的内容
    search = request.GET.get('search', '')

    if search:
        # 根据品牌或型号搜索
        cars = cars.filter(
            Q(brand__icontains=search) |
            Q(model__icontains=search)
        )

    # 返回汽车列表页面
    return render(request, 'cars/car_list.html', {
        'cars': cars,
        'search': search
    })


# 2. 查看汽车详细信息
@login_required
def car_detail_page(request, pk):

    # 根据汽车ID查找汽车
    car = get_object_or_404(Car, pk=pk)

    # 返回汽车详情页面
    return render(request, 'cars/car_detail.html', {
        'car': car
    })


# 3. 添加汽车：仅管理员
@admin_required
def car_create_page(request):

    if request.method == 'POST':

        # 接收用户提交的数据
        form = CarForm(request.POST)

        if form.is_valid():

            # 保存新汽车到数据库
            form.save()

            # 添加成功后返回汽车列表
            return redirect('car_list_page')

    else:
        # 显示空白表单
        form = CarForm()

    return render(request, 'cars/car_form.html', {
        'form': form,
        'title': 'Добавить автомобиль'
    })


# 4. 修改汽车：仅管理员
@admin_required
def car_update_page(request, pk):

    # 查找需要修改的汽车
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':

        # 使用原来的汽车数据创建表单
        form = CarForm(request.POST, instance=car)

        if form.is_valid():

            # 保存修改后的汽车信息
            form.save()

            # 返回汽车详情页面
            return redirect('car_detail_page', pk=car.pk)

    else:
        # 显示原来的汽车信息
        form = CarForm(instance=car)

    return render(request, 'cars/car_form.html', {
        'form': form,
        'car': car,
        'title': 'Редактировать автомобиль'
    })


# 5. 删除汽车：仅管理员
@admin_required
def car_delete_page(request, pk):

    # 查找需要删除的汽车
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':

        # 确认后删除汽车
        car.delete()

        # 返回汽车列表
        return redirect('car_list_page')

    # 显示删除确认页面
    return render(
        request,
        'cars/car_confirm_delete.html',
        {'car': car}
    )
