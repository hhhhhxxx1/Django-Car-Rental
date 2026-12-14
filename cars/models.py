
from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from datetime import date


# 汽车信息模型
class Car(models.Model):

    # 汽车品牌
    brand = models.CharField(max_length=100)

    # 汽车型号
    model = models.CharField(max_length=100)

    # 生产年份
    year = models.IntegerField(
        validators=[
            MinValueValidator(1900),
            MaxValueValidator(date.today().year)
        ]
    )

    # 汽车颜色
    color = models.CharField(max_length=50)

    # 每日租赁价格
    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    # 汽车是否可以租赁
    is_available = models.BooleanField(default=True)

    # 创建时间
    created_at = models.DateTimeField(auto_now_add=True)

    # 在后台显示汽车品牌和型号
    def __str__(self):
        return f"{self.brand} {self.model}"

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"

        # 第六次作业：额外的汽车权限
        permissions = [
            ("can_search_car", "Может искать автомобили"),
        ]
