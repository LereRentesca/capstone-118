from django.shortcuts import render
from django.views.generic import (
    TemplateView
)


# Create your views here.
# Class-based views
class HomePageView(TemplateView):
    template_name = "pages/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["data"] = "Example of a logic from class based views"
        print(context)
        return context

# Function-based views
def about(request):
    context = {"data":"Example of a logic", "isConnected":True}
    return render(request, "pages/about.html", context)