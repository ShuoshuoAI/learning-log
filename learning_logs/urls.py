"""定义learning_logs的URL模式"""

from django.urls import path

from . import views

app_name = 'learning_logs'  # 这是命名空间，避免不同应用的URL冲突
urlpatterns = [
    # 主页 - 匹配由ll_project转发过来的根路径请求
    path('', views.index, name='index'),
    # 这里的''是相对于父级URL配置的路径
    # 由于父级已经匹配了根路径，这里就是处理真正的根路径请求

    #显示所有主题的界面
    path('topics/', views.topics, name='topics'),

    #特定主题的详细页面
    path('topics/<int:topic_id>/', views.topic, name='topic'),

    #用于添加新主题的网页
    path('new_topic/', views.new_topic, name='new_topic'),

    #用于添加新条目的界面
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),

    #用于编辑条目的界面
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
    
]