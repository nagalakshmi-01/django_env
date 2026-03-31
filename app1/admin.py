from django.contrib import admin
from app1.models import school
# Register your models here.
class school_admin(admin.ModelAdmin):
    list_display=['scl_name','scl_id','scl_hm']
    ordering=['scl_id']
admin.site.register(school,school_admin)
