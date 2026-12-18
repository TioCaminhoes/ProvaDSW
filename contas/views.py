
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView


class SignUpView(CreateView):
    template_name = "contas/signup.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("projetos:index") 