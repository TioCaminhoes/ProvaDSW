from django.core.exceptions import ValidationError

def validate_resumo_length(value):
    if len(value) < 20:
        raise ValidationError("O resumo deve ter pelo menos 20 caracteres, foram fornecidos apenas %(length)d.", params={'length': len(value)})


def validar_tamanho_arquivo(value):
    tamanho_maximo = 10 * 1024 * 1024 
    if value.size > tamanho_maximo:
        raise ValidationError(f"O arquivo excede o tamanho máximo permitido de {tamanho_maximo / (1024 * 1024)} MB.")