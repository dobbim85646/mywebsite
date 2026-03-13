from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from orders import views

urlpatterns = [
    # إدارة الموقع
    path('admin/', admin.site.urls),

    # الصفحات التعريفية (المحتوى العام)
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('pricing/', views.pricing, name='pricing'),
    path('about/', views.about, name='about'),

    # قسم الطلبات والتوظيف
    path('order/', views.order, name='order'),
    path('order/success/', views.success_page, name='success_page'), # صفحة النجاح التي صممناها
    path('join-team/', views.job, name='job'), # تغيير المسار ليكون أكثر وضوحاً

    # حسابات الموظفين ولوحة التحكم
    path('dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        redirect_authenticated_user=True # يمنع الموظف المسجل دخولاً من العودة لصفحة Login
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

]

# تفعيل دعم ملفات الصور والملفات الثابتة في بيئة التطوير
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
