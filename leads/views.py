from django.shortcuts import render, get_object_or_404, redirect
from leads.models import Lead
from leads.forms import LeadForm, CustomUserForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
# Create your views here.

def register(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if user.role == 'admin':
                return redirect('dashboard')
    else:
        form = CustomUserForm()
    return render(request, 'leads/register.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'leads/login.html'

    def get_success_url(self):
        if self.request.user.role == 'admin':
            return redirect('dashboard')
        else:
            return redirect('lead_list')

@login_required
def dashboard(request):
    total = Lead.objects.count()
    new = Lead.objects.filter(status='new').count()
    contacted = Lead.objects.filter(status='contacted').count()
    closed = Lead.objects.filter(status='closed').count()
    rate = round(closed/total * 100)if total else 0

    return render(request, 'leads/dashboard.html',{
        'total':total, 'new':new,
        'contacted':contacted, 'closed':closed, 'rate':rate,
    })
@login_required
def lead_list(request):
    leads = Lead.objects.all().order_by('created_at')
    return render(request,'leads/lead_list.html',{'leads':leads})
@login_required
def add_lead(request):
    form = LeadForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lead_list')
    return render(request,'leads/lead_form.html',{'form':form,'title':'Add lead'})
    
@login_required
def update_lead(request,pk):
    lead = get_object_or_404(Lead,pk=pk)
    form = LeadForm(request.POST or None, instance=lead)
    if form.is_valid():
        form.save()
        return redirect('lead_list')
    return render(request, 'leads/lead_form.html',{'form':form, 'title':'Upate lead'})