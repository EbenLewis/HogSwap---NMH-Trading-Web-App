# listings/views.py
from datetime import datetime, time
from django.utils.timezone import make_aware
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render
from .models import Listing, Category

def _aware_day_start(s: str):
    """'YYYY-MM-DD' -> aware datetime at 00:00, or None"""
    if not s:
        return None
    try:
        d = datetime.fromisoformat(s).date()
        return make_aware(datetime.combine(d, time.min))
    except ValueError:
        return None

def _aware_day_end(s: str):
    """'YYYY-MM-DD' -> aware datetime at 23:59:59, or None"""
    if not s:
        return None
    try:
        d = datetime.fromisoformat(s).date()
        return make_aware(datetime.combine(d, time.max))
    except ValueError:
        return None

def listings_catalog(request):
    qs = Listing.objects.select_related("owner", "category").all()

   
    q          = request.GET.get("q", "").strip()
    categories = request.GET.getlist("category")      
    conditions = request.GET.getlist("condition")     
    date_from  = request.GET.get("date_from")       
    date_to    = request.GET.get("date_to")
    has_image  = request.GET.get("has_image") == "on"
    sort       = request.GET.get("sort", "recent")

    
    if q:
        qs = qs.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q) |
            Q(owner__username__icontains=q) |
            Q(category__name__icontains=q)
        )

    if categories:
        qs = qs.filter(category_id__in=categories)

    if conditions:
        qs = qs.filter(condition__in=conditions)

    start_dt = _aware_day_start(date_from)
    end_dt   = _aware_day_end(date_to)
    if start_dt:
        qs = qs.filter(posted__gte=start_dt)
    if end_dt:
        qs = qs.filter(posted__lte=end_dt)

    if has_image:
        qs = qs.exclude(image="").exclude(image__isnull=True)

    
    if sort == "oldest":
        qs = qs.order_by("posted")
    elif sort == "alpha":
        qs = qs.order_by("title")
    else:
        qs = qs.order_by("-posted")

    
    page_obj = Paginator(qs, 12).get_page(request.GET.get("page"))
    params = request.GET.copy(); params.pop("page", None)

    return render(request, "listings/catalog.html", {
        "page_obj": page_obj,
        "categories": Category.objects.all() if 'Category' in globals() else [],
        "selected_categories": [int(i) for i in categories] if categories else [],
        "selected_conditions": set(conditions),
        "q": q,
        "date_from": date_from,  
        "date_to": date_to,
        "has_image": has_image,
        "sort": sort,
        "query_without_page": params.urlencode(),
    })


def feed(request):
    listings = dict(Listing.objects.all().values())
    print(listings)
    return render(request, 'listings/feed.html', listings)


def item_details(request, slug):
    listing = get_object_or_404(Listing, slug=slug)
    context = {"listing":listing}
    return render(request, 'listings/item_details.html', context)

# @login_required(login_url=reverse_lazy('auth:login'))
def post_item(request):
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.save()
            return redirect('feed')
    else:
        form = ListingForm()
    context = {'form':form}
    return render(request, 'listings/post_item.html', context)

def about(request):
    return render(request, "listings/about.html")
