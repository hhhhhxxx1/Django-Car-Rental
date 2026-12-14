from django import forms
from .models import Car


# 汽车信息表单
class CarForm(forms.ModelForm):

    class Meta:

        # 绑定汽车数据库模型
        model = Car

        # 设置表单中显示的字段
        fields = [
            'brand',
            'model',
            'year',
            'color',
            'price_per_day',
            'is_available'
        ]

        # 设置俄语字段名称
        labels = {
            'brand': 'Марка',
            'model': 'Модель',
            'year': 'Год выпуска',
            'color': 'Цвет',
            'price_per_day': 'Цена в день',
            'is_available': 'Доступность'
        }

        # 设置表单输入框类型和CSS样式
        widgets = {

            # 品牌：文本输入框
            'brand': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            # 型号：文本输入框
            'model': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            # 生产年份：数字输入框
            'year': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),

            # 颜色：文本输入框
            'color': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            # 每日租金：数字输入框
            'price_per_day': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),

            # 是否可以租赁：复选框
            'is_available': forms.CheckboxInput()
        }