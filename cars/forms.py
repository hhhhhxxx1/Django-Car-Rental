from django import forms
from .models import Car


# 汽车信息表单
class CarForm(forms.ModelForm):

    class Meta:
        # 使用第四次作业的汽车模型
        model = Car

        # 表单中显示的字段
        fields = [
            'brand',
            'model',
            'year',
            'color',
            'price_per_day',
            'is_available'
        ]

        # 设置表单输入框
        widgets = {
            'brand': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'model': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'year': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),
            'color': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'price_per_day': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),
            'is_available': forms.CheckboxInput()
        }
