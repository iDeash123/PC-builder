from django.contrib import admin
from .models import Component, PCBuild, BuildComponent, Game, Benchmark

@admin.register(Component)
class ComponentAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'brand', 'price', 'is_active')
    list_filter = ('type', 'brand', 'is_active')
    search_fields = ('name', 'brand', 'specs')
    prepopulated_fields = {'slug': ('name',)}

class BuildComponentInline(admin.TabularInline):
    model = BuildComponent
    extra = 1

class BenchmarkInline(admin.TabularInline):
    model = Benchmark
    extra = 1

@admin.register(PCBuild)
class PCBuildAdmin(admin.ModelAdmin):
    list_display = ('name', 'base_price', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [BuildComponentInline, BenchmarkInline]

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('name',)
