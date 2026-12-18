from django.conf import settings
from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator, MaxValueValidator, MinValueValidator, FileExtensionValidator
from .validators import validate_resumo_length, validar_tamanho_arquivo


class Projeto(models.Model):
    class Area(models.TextChoices):
        INFORMATICA = "INF", "Informática"
        ALIMENTOS = "ALI", "Alimentos"
        MEIO_AMBIENTE = "AMB", "Meio ambiente"
        EDUCACAO = "EDU", "Educação"
        OUTRAS = "OUT", "Outras"

    titulo = models.CharField("título", max_length=120, unique=True, validators=[MinLengthValidator(10)])
    resumo = models.TextField("resumo", validators=[validate_resumo_length])
    area = models.CharField("área", max_length=3, choices=Area, default=Area.INFORMATICA)
    orientador = models.CharField("orientador", max_length=100)
    coorientador = models.CharField("coorientador", max_length=100, blank=True)
    criado_em = models.DateTimeField("cadastrado em", auto_now_add=True)
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="autor",
        on_delete=models.CASCADE,
        related_name="projetos",
        null=True,
        editable=False,
    )
    banners = models.ImageField("banners", upload_to="banners/", blank=True, null=True, validators=[validar_tamanho_arquivo, FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])])

    class Meta:
        ordering = ["titulo"]
        verbose_name = "projeto"
        verbose_name_plural = "projetos"

    def __str__(self):
        return self.titulo


class Integrante(models.Model):
    nome = models.CharField("nome", max_length=100)
    matricula = models.CharField("matrícula", max_length=14, validators=[MinLengthValidator(14), MaxLengthValidator(14)])
    projeto = models.ForeignKey(
        Projeto,
        verbose_name="projeto",
        on_delete=models.CASCADE,
        related_name="integrantes",
    )

    class Meta:
        ordering = ["nome"]
        verbose_name = "integrante"
        verbose_name_plural = "integrantes"

    def __str__(self):
        return self.nome
