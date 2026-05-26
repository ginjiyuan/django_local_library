from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect

def redirect_to_catalogue(request):
    return redirect('catalogue/', permanent = True)
# the permanent = True part specifies that on the first site visit, 
# the home page redirects to catalogue, then afterwards, the browser 
# remembers the redirect and skips the home page entirely. The other 
# option is permanent = False also automatically redirects the user to 
# the new url, but this time the redirect isn't saved in cache, so the 
# brower has to make the request again (increased server load), which 
# makes the site slower.
