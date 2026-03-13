from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from orders import views

urlpatterns = [
    # لوحة الإدارة (Admin Panel)
    path('admin/', admin.site.urls),

    # الصفحات العامة (Frontend)
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('pricing/', views.pricing, name='pricing'),
    path('about/', views.about, name='about'),

    # النماذج والطلبات
    path('order/', views.order, name='order'),
    path('order/success/', views.success_page, name='success_page'),
    path('job/', views.job, name='job'),

    # لوحة الموظف والحسابات
    path('dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        redirect_authenticated_user=True
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]

# دعم الملفات الثابتة والوسائط (مهم جداً للصور والتنسيقات)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
