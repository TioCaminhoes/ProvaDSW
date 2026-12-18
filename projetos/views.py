from django.db import transaction
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from .models import Projeto
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import ProjetoForm, IntegranteFormSet
from django.contrib.auth.mixins import LoginRequiredMixin

class AuthorRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.autor != self.request.user:
            return render(request, "projetos/nao_autorizado.html")
        return super().dispatch(request, *args, **kwargs)

class IntegranteFormSetMixin:

    def get_formset(self):
        if self.request.method == 'POST':
            return IntegranteFormSet(self.request.POST, instance=self.object)
        else:
            return IntegranteFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['formset'] = IntegranteFormSet(self.request.POST, instance=self.object)
        else:
            context['formset'] = IntegranteFormSet(instance=self.object)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']
        if not formset.is_valid():
            return self.form_invalid(form)
        with transaction.atomic():
            form.instance.autor = self.request.user
            self.object = form.save()
            if formset.is_valid():
                formset.instance = self.object
                formset.save()
        return super().form_valid(form)

class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = "projetos"

class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"
    context_object_name = "projeto"

class ProjetoCreateView(IntegranteFormSetMixin, LoginRequiredMixin, CreateView):
    model = Projeto
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm

    def get_success_url(self):
        return reverse_lazy("projetos:detalhe", kwargs={"pk": self.object.pk})

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['formset'] = IntegranteFormSet(self.request.POST)
        else:
            context['formset'] = IntegranteFormSet()
        return context

class ProjetoUpdateView(AuthorRequiredMixin, IntegranteFormSetMixin, LoginRequiredMixin, UpdateView):
    model = Projeto
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm

    def get_success_url(self):
        return reverse_lazy("projetos:detalhe", kwargs={"pk": self.object.pk})

class ProjetoDeleteView(AuthorRequiredMixin, LoginRequiredMixin, DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")