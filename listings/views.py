from django.shortcuts import render,get_object_or_404
from .models import Listing
from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger
from listings.choices import city_choices,bedroom_choices,price_choices,state_choices


# Create your views here.
def index(request):
    listings=Listing.objects.order_by('-list_date').filter(is_published=True)
    paginator=Paginator(listings,2)
    page=request.GET.get('page')
    pages_listings = paginator.get_page(page)

    context={
        'listings':pages_listings
    }
    return render(request,'listings/listings.html',context)

def listing(request,listing_id):
    listing=get_object_or_404(Listing,pk=listing_id)
    context={
        'listing':listing
    }
    return render(request,'listings/listing.html',context)



def search(request):
    query_list =Listing.objects.order_by('-list_date')
    if 'kayword' in request.GET:
        keyword=request.GET['keyword']
        if keyword:
            query_list=query_list.filter(description__icontain=keyword)

    if 'city' in request.GET:
        keyword=request.GET['city']
        if keyword:
            query_list=query_list.filter(city__icontain=keyword)
    context={
    'city_choices': city_choices,
    'bedroom_choices':bedroom_choices,
    'price_choices':price_choices,
    'state_choices': state_choices,
    'listings':query_list
    }
    return render(request,'listings/search.html',context)