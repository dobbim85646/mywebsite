from django.contrib import admin
from .models import WebsiteRequest, JobRequest, JobAssignment

# تحسين عرض طلبات المواقع
@admin.register(WebsiteRequest)
class WebsiteRequestAdmin(admin.ModelAdmin):
    # الأعمدة التي تظهر في الجدول الرئيسي
    list_display = ('name', 'email', 'package', 'website_type', 'created')
    # إضافة فلاتر جانبية للتصفية السريعة
    list_filter = ('package', 'website_type', 'created')
    # إضافة شريط بحث (بالاسم أو الإيميل)
    search_fields = ('name', 'email', 'description')
    # ترتيب العرض (الأحدث أولاً)
    ordering = ('-created',)

# تحسين عرض طلبات التوظيف
@admin.register(JobRequest)
class JobRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'skills', 'created')
    list_filter = ('created',)
    search_fields = ('name', 'email', 'skills')
    # جعل الإيميل قابلاً للنقر لفتح بريدك مباشرة
    list_display_links = ('name', 'email')

# تحسين إدارة المهام البرمجية (الأكثر أهمية)
@admin.register(JobAssignment)
class JobAssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'assigned_to', 'price', 'is_approved', 'created')
    # إمكانية تعديل حالة الموافقة والسعر مباشرة من الجدول دون الدخول للتفاصيل
    list_editable = ('is_approved', 'price')
    list_filter = ('is_approved', 'assigned_to', 'created')
    search_fields = ('title', 'description')
    # تحسين اختيار الموظف ليظهر كقائمة بحث إذا زاد عدد الموظفين
    raw_id_fields = ('assigned_to',)

    # إضافة لمسة جمالية: تلوين المهام حسب الحالة (اختياري)
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('assigned_to')

# تخصيص نصوص لوحة الإدارة لتناسب علامتك التجارية
admin.site.site_header = "إدارة شركة تطوير المواقع"
admin.site.site_title = "لوحة التحكم"
admin.site.index_title = "مرحباً بك في وحدة التحكم الرقمية"
