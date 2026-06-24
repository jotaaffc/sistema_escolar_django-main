from django import forms

from portal.models import Professor  # ERRO 3: importação incorreta. Deve ser: from portal.models import Professor. CORREÇÃO: foi corrigido o erro 3, que estava apontando que a classe Professor não existia em models.py. A importação foi alterada para: from portal.models import Professor

class ProfessorForm(forms.ModelForm):
    class Meta:  # A classe meta serve para configurar o form
        model = Professor  # Define o model que o form representa
        fields = ['nome', 'sobrenome', 'email', 'telefone', 'registro',]
