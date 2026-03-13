from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .models import User, Listing, Bid, Comment, Category

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {"message": "Invalid username and/or password."})
    return render(request, "auctions/login.html")

def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))

def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {"message": "Passwords must match."})
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {"message": "Username already taken."})
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    return render(request, "auctions/register.html")

def index(request):
    listings = Listing.objects.filter(active=True)
    return render(request, "auctions/index.html", {"listings": listings})

def listing_page(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    comments = listing.comments.all()
    current_price = listing.current_price()
    in_watchlist = request.user.is_authenticated and listing in request.user.watchlist.all()
    return render(request, "auctions/listing.html", {
        "listing": listing,
        "comments": comments,
        "current_price": current_price,
        "in_watchlist": in_watchlist
    })

@login_required
def create_listing(request):
    if request.method == "POST":
        title = request.POST["title"]
        description = request.POST["description"]
        starting_bid = float(request.POST["starting_bid"])
        image_url = request.POST.get("image_url", "")
        category_id = request.POST.get("category")
        category = Category.objects.get(pk=category_id) if category_id else None
        listing = Listing(
            title=title,
            description=description,
            starting_bid=starting_bid,
            image_url=image_url,
            category=category,
            created_by=request.user
        )
        listing.save()
        return redirect('index')
    categories = Category.objects.all()
    return render(request, "auctions/create_listing.html", {"categories": categories})

@login_required
def toggle_watchlist(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    user = request.user
    if listing in user.watchlist.all():
        user.watchlist.remove(listing)
    else:
        user.watchlist.add(listing)
    return redirect('listing_page', listing_id=listing.id)

@login_required
def watchlist(request):
    listings = request.user.watchlist.all()
    return render(request, "auctions/watchlist.html", {"listings": listings})

def categories(request):
    categories = Category.objects.all()
    return render(request, "auctions/categories.html", {"categories": categories})

def category_listings(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    listings = category.listings.filter(active=True)
    return render(request, "auctions/category_listings.html", {"category": category, "listings": listings})

@login_required
def place_bid(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    bid_amount = float(request.POST["bid"])
    current_price = listing.current_price()
    in_watchlist = listing in request.user.watchlist.all()

    if bid_amount >= listing.starting_bid and bid_amount > current_price:
        bid = Bid(listing=listing, bidder=request.user, amount=bid_amount)
        bid.save()
        return redirect('listing_page', listing_id=listing.id)

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "error": "Your bid must be higher than the current price.",
        "comments": listing.comments.all(),
        "current_price": current_price,
        "in_watchlist": in_watchlist
    })

@login_required
def add_comment(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    comment_text = request.POST.get("comment")
    if comment_text:
        comment = Comment(listing=listing, user=request.user, comment_text=comment_text)
        comment.save()
    return redirect('listing_page', listing_id=listing.id)

@login_required
def close_auction(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    if request.user == listing.created_by:
        highest_bid = listing.bids.order_by('-amount').first()
        if highest_bid:
            listing.winner = highest_bid.bidder
        listing.active = False
        listing.save()
    return redirect('listing_page', listing_id=listing.id)
