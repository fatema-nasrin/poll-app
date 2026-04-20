from django.contrib import admin
from .models import Question,Choice

class ChoiceInline(admin.TabularInline):
    model=Choice
    extra=3

class QuestionAdmin(admin.ModelAdmin):
    fieldsets=[(None,{'fields':['question_text']}),('Publication Date',{'fields':['pub_date'],'classes':['collapse']}),]
    inlines=[ChoiceInline]
   

admin.site.site_header = "The Poll App"
admin.site.site_title = "Voting Admin Area"
admin.site.index_title = "welcome to our voting admin area"
admin.site.register(Question,QuestionAdmin)
