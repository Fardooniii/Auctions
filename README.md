# Commerce – Online Auction Web App

Commerce is an **online auction web application** built with **Django, Python, JavaScript, HTML, and CSS** as part of **:contentReference[oaicite:0]{index=0}**. It allows users to create auction listings, place bids, add comments, and manage a personal watchlist. Users can browse active listings by category and interact with auctions in real-time.

Once signed in, users can:  
- **Create new auction listings** with a title, description, starting bid, optional image, and optional category.  
- **View all active listings** with details like current price, description, and image.  
- **View individual listing pages** to place bids, add comments, add/remove from watchlist, or close auctions (if they created the listing).  
- **Place bids** that must meet the starting price and exceed existing bids; errors are shown for invalid bids.  
- **Add comments** on listings, which are displayed on the listing page.  
- **Manage a personal watchlist** to track listings of interest.  
- **Browse listings by category** and see all active listings within a selected category.  
- **Receive auction results**: if a listing is closed, the highest bidder is declared the winner.  

Administrators can use the **Django admin interface** to view, add, edit, and delete listings, bids, and comments.  

**How to run the project:**  
- Download and unzip the distribution code  
- Open terminal and `cd` into the `commerce` directory  
- Run `python manage.py makemigrations`  
- Run `python manage.py migrate`  
- Run `python manage.py runserver`  
- Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser to start using the app
