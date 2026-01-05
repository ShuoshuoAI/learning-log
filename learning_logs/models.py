from django.db import models
from  django.contrib.auth.models import User

# Create your models here.
class Topic(models.Model):
    """用户学习的主题"""
    text = models.CharField(max_length=200)        #在数据库中预留200个字符空间
    date_added = models.DateTimeField(auto_now_add=True)    #记录日期和时间数据
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        """返回模型的字符串表示"""
        return self.text 

class Entry(models.Model):
    """学到的有关某个主题的具体知识"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)  #设置外键并通过外键进行级联删除
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        """处理模型的额外信息"""
        verbose_name_plural = 'entries'    #确定Entry的复数形式

    def __str__(self):
        """返回一个表示条目的简单字符串"""
        return f"{self.text[:50]}..."

    