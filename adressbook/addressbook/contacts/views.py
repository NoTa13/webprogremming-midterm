from django.shortcuts import render, redirect
from django.views.generic import DetailView
from .models import Contact
from .forms import ContactForm
from django.core.paginator import Paginator  

def contact_list(request):
    contacts = Contact.objects.all()
    paginator = Paginator(contacts, 10)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'contacts/contact_list.html', {'page_obj': page_obj})


class ContactDetailView(DetailView):
    model = Contact
    template_name = 'contacts/contact_detail.html'
    context_object_name = 'contact'


def add_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/contact_form.html', {'form': form})
