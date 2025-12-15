from django.db import models
from django.utils.translation import gettext_lazy as _

class ComponentType(models.TextChoices):
    CPU = 'CPU', _('Processor')
    GPU = 'GPU', _('Graphics Card')
    MOTHERBOARD = 'MOTHERBOARD', _('Motherboard')
    RAM = 'RAM', _('Memory')
    STORAGE = 'STORAGE', _('Storage')
    PSU = 'PSU', _('Power Supply')
    CASE = 'CASE', _('Case')
    COOLING = 'COOLING', _('Cooling')
    OS = 'OS', _('Operating System')
    PERIPHERAL = 'PERIPHERAL', _('Peripheral')
    OTHER = 'OTHER', _('Other')

class Component(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    type = models.CharField(max_length=50, choices=ComponentType.choices)
    brand = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='components/', blank=True, null=True)
    
    # Physical Specifications
    length_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, help_text="Length in millimeters")
    width_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, help_text="Width in millimeters")
    height_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, help_text="Height in millimeters")
    weight_g = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, help_text="Weight in grams")
    
    # Technical Specifications (JSON for flexibility)
    # Examples: {"socket": "LGA1700", "tdp": 125, "vram": "16GB", "frequency": "3200MHz"}
    specs = models.JSONField(default=dict, blank=True, help_text="Technical specifications (JSON)")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.name} ({self.type})"

class PCBuild(models.Model):
    name = models.CharField(max_length=255) # e.g., "Player Three"
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='builds/', blank=True, null=True)
    
    # Components relation through BuildComponent for customization options
    components = models.ManyToManyField(Component, through='BuildComponent', related_name='builds')
    
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class BuildComponent(models.Model):
    build = models.ForeignKey(PCBuild, on_delete=models.CASCADE)
    component = models.ForeignKey(Component, on_delete=models.CASCADE)
    is_default = models.BooleanField(default=False)
    price_adjustment = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, help_text="Price difference from base if applicable")
    
    class Meta:
        unique_together = ('build', 'component')

    def __str__(self):
        return f"{self.build.name} - {self.component.name}"

class Game(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='games/', blank=True, null=True)

    def __str__(self):
        return self.name

class Benchmark(models.Model):
    build = models.ForeignKey(PCBuild, on_delete=models.CASCADE, related_name='benchmarks')
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    fps_1080p = models.PositiveIntegerField(null=True, blank=True)
    fps_1440p = models.PositiveIntegerField(null=True, blank=True)
    fps_4k = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        unique_together = ('build', 'game')

    def __str__(self):
        return f"{self.build.name} - {self.game.name}"
