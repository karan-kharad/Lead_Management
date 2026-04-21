from django import forms
from leads.models import Lead, CustomUser

class TailwindModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'w-full px-4 py-2.5 rounded-lg border border-slate-200 focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-500 transition-all outline-none text-slate-700 bg-white placeholder:text-slate-400'

class LeadForm(TailwindModelForm):
    class Meta:
        model = Lead
        fields = ['first_name', 'last_name', 'email', 'company', 'source', 'status']

class CustomUserForm(TailwindModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-200 focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-500 transition-all outline-none text-slate-700 bg-white placeholder:text-slate-400'}))
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password', 'role', 'phone_number']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user