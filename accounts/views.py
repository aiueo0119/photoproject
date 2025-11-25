from django.shortcuts import render
from django.views.generic import CreateView,TemplateView
#forms.pyの CustomUserCreationForm クラスを持ってくる
from .forms import CustomUserCreationForm
#フォームの更新が成功した時の
#リダイレクト先 = reverse_lazy
from django.urls import reverse_lazy
# Create your views here.
#サインアップページ
#ユーザーアカウント準備
class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy('accounts:signup_success')

    def form_valid(self, form):
        user = form.save()
        self.object = user
        return super().form_valid(form)
    
class SignUpSuccessView(TemplateView):
    template_name = "signup_success.html"