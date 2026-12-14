from rest_framework import serializers
from .models import Car
from datetime import date


# 汽车数据序列化器
class CarSerializer(serializers.ModelSerializer):

    class Meta:
        # 指定汽车数据库模型
        model = Car

        # 返回所有汽车字段
        fields = '__all__'

        # ID 和创建时间不允许手动修改
        read_only_fields = ['id', 'created_at']

    # 验证汽车生产年份
    def validate_year(self, value):

        # 年份不能超过当前年份
        if value > date.today().year:
            raise serializers.ValidationError(
                "生产年份不能超过当前年份"
            )

        return value
