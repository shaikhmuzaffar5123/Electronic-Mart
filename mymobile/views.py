from django.shortcuts import render, redirect
from .models import login, state, city, area, customer_detail, product_detail, product_category, feedback, product_cart, \
    product_order, card_detail, FEEDBACK_TABLE
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.db import transaction
from django.urls import reverse
from .models import login, state, city, area, customer_detail, product_detail, product_category, feedback, product_cart, \
    product_order, card_detail, FEEDBACK_TABLE, product_stock_detail
from django.core.paginator import Paginator
from django.core import signing
from django.core.mail import send_mail
from django.db.models import Sum
# Create your views here.
from django.core.paginator import (
    Paginator,
    EmptyPage,
    PageNotAnInteger,
)


def basic(request):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,

        }
        return render(request, 'basic.html', details)
    except:
        pass
    return render(request, 'basic.html')


def index(request):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()
        product_list = product_detail.objects.all()

        paginator = Paginator(product_list, 6)
        page_number = request.GET.get('page')
        productdetails = paginator.get_page(page_number)

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        uid = request.session['log_id']
        print(uid)

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
            'productdetails': productdetails,

        }
        return render(request, 'index.html', details)
    except:
        pass
    product_list = product_detail.objects.all()

    paginator = Paginator(product_list, 6)
    page_number = request.GET.get('page')
    productdetails = paginator.get_page(page_number)

    details = {
        'productdetails': productdetails,
    }

    return render(request, 'index.html', details)


def about(request):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,

        }
        return render(request, 'about.html', details)
    except:
        pass
    return render(request, 'about.html')


def product(request):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()
        productdetails = product_detail.objects.all()

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        default_page = 1
        page = request.GET.get('page', default_page)

        # Get queryset of items to paginate
        items = product_detail.objects.all()

        # Paginate items
        items_per_page = 6
        paginator = Paginator(items, items_per_page)

        try:
            items_page = paginator.page(page)
        except PageNotAnInteger:
            items_page = paginator.page(default_page)
        except EmptyPage:
            items_page = paginator.page(paginator.num_pages)

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
            'productdetails': productdetails,
            'items_page': items_page,

        }
        return render(request, 'product.html', details)
    except:
        pass
    productdetails = product_detail.objects.all()
    default_page = 1
    page = request.GET.get('page', default_page)

    # Get queryset of items to paginate
    items = product_detail.objects.all()

    # Paginate items
    items_per_page = 6
    paginator = Paginator(items, items_per_page)

    try:
        items_page = paginator.page(page)
    except PageNotAnInteger:
        items_page = paginator.page(default_page)
    except EmptyPage:
        items_page = paginator.page(paginator.num_pages)
    details = {
        'productdetails': productdetails,
        'items_page': items_page,
    }
    return render(request, 'product.html', details)


def contact(request):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
        }
        return render(request, 'contact.html', details)
    except:
        pass
    return render(request, 'contact.html')


def viewdata(request):
    if request.method == 'POST':
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("Confirm Password")

        if login.objects.filter(Email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect(index)

        hashed_password = make_password(password)

        logindata = login(
            Email=email,
            Phone=phone,
            Password=hashed_password,
            Role="USER",
            Status="1"
        )
        logindata.save()

        messages.success(request, 'Registration successful. You can login now.')

    else:
        messages.error(request, 'Invalid request.')

    return redirect(index)


def checklogin(request):
    if request.method == 'POST':
        username = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = login.objects.get(Email=username)

            # Verify hashed password
            if check_password(password, user.Password):
                is_valid = True

            # Support old plaintext passwords
            elif user.Password == password:
                is_valid = True

                # Upgrade old password to hashed format
                user.Password = make_password(password)
                user.save(update_fields=['Password'])

            else:
                is_valid = False

            if is_valid and user.Status == "1":
                request.session.flush()
                request.session['log_user'] = user.Email
                request.session['log_id'] = user.id

                messages.success(request, 'Successfully Logged In')
                return redirect(index)

        except login.DoesNotExist:
            pass

        messages.error(request, 'Invalid email or password.')

    return redirect(index)



def logout(request):
    request.session.flush()
    messages.success(request, 'You have been logged out successfully.')
    return redirect(index)



def completeprofile(request):
    uid = request.session.get('log_id')

    if not uid:
        messages.error(request, 'Please login first.')
        return redirect(index)

    if request.method == 'POST':
        uname = request.POST.get("name")
        uaddress = request.POST.get("address")
        udob = request.POST.get("dob")
        file = request.FILES.get('dp')
        uarea = request.POST.get("areaname")
        ucity = request.POST.get("cityname")
        ustate = request.POST.get("statename")

        if not all([uname, uaddress, udob, uarea, ucity, ustate]):
            messages.error(request, 'Please fill all required fields.')
            return redirect('completeprofile')

        try:
            user = login.objects.get(id=uid)

            existing_profile = customer_detail.objects.filter(L_id=user).first()

            if existing_profile:
                messages.error(request, 'Your profile already exists.')
                return redirect('yourprofile')

            userdata = customer_detail(
                L_id=user,
                Name=uname,
                Dob=udob,
                Address=uaddress,
                Area_id=area.objects.get(id=uarea),
                City=city.objects.get(id=ucity),
                State_id=state.objects.get(id=ustate)
            )

            if file:
                userdata.dp = file

            userdata.save()

            messages.success(request, 'Profile created successfully.')
            return redirect('yourprofile')

        except (login.DoesNotExist, area.DoesNotExist, city.DoesNotExist, state.DoesNotExist):
            messages.error(request, 'Invalid user or location details.')
            return redirect('completeprofile')

    return render(request, 'completeprofile.html')

def editprofile(request):
    uid = request.session.get('log_id')

    if not uid:
        messages.error(request, 'Please login first.')
        return redirect('index.html')

    try:
        user = login.objects.get(id=uid)
        profiledata = customer_detail.objects.get(L_id=user)

        if request.method == 'POST':
            uname = request.POST.get('name')
            uaddress = request.POST.get('address')
            udob = request.POST.get('dob')
            file = request.FILES.get('dp')
            uarea = request.POST.get('areaname')
            ucity = request.POST.get('cityname')
            ustate = request.POST.get('statename')

            if not all([uname, uaddress, udob, uarea, ucity, ustate]):
                messages.error(request, 'Please fill all required fields.')
            else:
                profiledata.Name = uname
                profiledata.Address = uaddress
                profiledata.Dob = udob
                profiledata.Area_id = area.objects.get(id=uarea)
                profiledata.City = city.objects.get(id=ucity)
                profiledata.State_id = state.objects.get(id=ustate)

                if file:
                    profiledata.dp = file

                profiledata.save()

                messages.success(request, 'Profile updated successfully.')
                return redirect('yourprofile')

        details = {
            'profiledata': profiledata,
            'statedetail': state.objects.all(),
            'citydetail': city.objects.all(),
            'areadetail': area.objects.all(),
        }

        return render(request, 'editprofile.html', details)

    except (login.DoesNotExist, customer_detail.DoesNotExist):
        messages.error(request, 'Profile not found.')
        return redirect('yourprofile')

    except (area.DoesNotExist, city.DoesNotExist, state.DoesNotExist):
        messages.error(request, 'Invalid location details.')
        return redirect('yourprofile')


def yourprofile(request):
    uid = request.session.get('log_id')

    if not uid:
        messages.error(request, 'Please login to access your profile.')
        return redirect(index)

    try:
        user = login.objects.get(id=uid)

        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        details = {
            'logdetail': [user],
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
        }

        return render(request, 'yourprofile.html', details)

    except login.DoesNotExist:
        request.session.flush()
        messages.error(request, 'Please login again.')
        return redirect(index)


def productView(request, myid):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()
        productdetails = product_detail.objects.get(id=myid)
        stockdata = product_stock_detail.objects.filter(
            Pro_id=productdetails
        ).aggregate(total_stock=Sum('Quantity'))

        available_stock = stockdata['total_stock'] or 0

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
            'productdetails': productdetails,
            'available_stock': available_stock,

        }
        return render(request, 'single.html', details)
    except:
        pass
    productdetails = product_detail.objects.get(id=myid)
    stockdata = product_stock_detail.objects.filter(
        Pro_id=productdetails
    ).aggregate(total_stock=Sum('Quantity'))

    available_stock = stockdata['total_stock'] or 0
    details = {
        'productdetails': productdetails,
        'available_stock': available_stock,
    }
    return render(request, 'single.html', details)


def categorywiseproduct(request, pcid):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()
        productdetails = product_detail.objects.filter(Pro_Cat=product_category(id=pcid))

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        default_page = 1
        page = request.GET.get('page', default_page)

        # Get queryset of items to paginate
        items = product_detail.objects.filter(Pro_Cat=product_category(id=pcid))

        # Paginate items
        items_per_page = 3
        paginator = Paginator(items, items_per_page)

        try:
            items_page = paginator.page(page)
        except PageNotAnInteger:
            items_page = paginator.page(default_page)
        except EmptyPage:
            items_page = paginator.page(paginator.num_pages)

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
            'productdetails': productdetails,
            'items_page': items_page,

        }
        return render(request, 'categorywiseproduct.html', details)
    except:
        pass
    productdetails = product_detail.objects.filter(Pro_Cat=product_category(id=pcid))
    default_page = 1
    page = request.GET.get('page', default_page)

    # Get queryset of items to paginate
    items = product_detail.objects.filter(Pro_Cat=product_category(id=pcid))

    # Paginate items
    items_per_page = 3
    paginator = Paginator(items, items_per_page)

    try:
        items_page = paginator.page(page)
    except PageNotAnInteger:
        items_page = paginator.page(default_page)
    except EmptyPage:
        items_page = paginator.page(paginator.num_pages)

    details = {
        'productdetails': productdetails,
        'items_page': items_page,
    }
    return render(request, 'categorywiseproduct.html', details)


def SubmitReviewContact(request):
    if request.method == 'POST':
        name = request.POST.get("Name")
        email = request.POST.get("Sender")
        comment = request.POST.get("Message")

        subreview = feedback(Name=name, Email=email, Comment=comment)
        subreview.save()
        messages.success(request, 'Your response recorded Successfully.')

    return redirect(contact)



def Cart(request):
    uid = request.session.get('log_id')

    if not uid:
        messages.error(request, 'Please login to view your cart.')
        return redirect(index)

    try:
        user = login.objects.get(id=uid)

        cartitems = product_cart.objects.filter(
            L_id=user,
            Order_status=0
        )
        print("CART ITEMS:", cartitems.count())

        carttotal = cartitems.aggregate(
            Sum("Final_price")
        ).get("Final_price__sum") or 0

        uname = customer_detail.objects.filter(L_id=user)

        cartview = {
            'cartitems': cartitems,
            'carttotal': carttotal,
            'uname': uname,
        }
        print("CART ITEMS DATA:", list(cartitems.values()))
        return render(request, 'checkout.html', cartview)

    except login.DoesNotExist:
        request.session.flush()
        messages.error(request, 'Please login again.')
        return redirect(index)



def addtocart(request):
    if request.method != 'POST':
        return redirect(index)

    uid = request.session.get('log_id')

    if not uid:
        messages.error(request, 'Please login to add products to cart.')
        return redirect(index)

    try:
        user = login.objects.get(id=uid)

        proid = request.POST.get('pid')
        quantity = int(request.POST.get('quant[1]', 1))

        if quantity < 1 or quantity > 10:
            messages.error(request, 'Please select quantity between 1 and 10.')
            return redirect('ProductDetail', myid=proid)

        product = product_detail.objects.get(id=proid)
        # Check available stock
        stockdata = product_stock_detail.objects.filter(
            Pro_id=product
        ).aggregate(total_stock=Sum('Quantity'))

        available_stock = stockdata['total_stock'] or 0

        if available_stock <= 0:
            messages.error(request, 'Sorry, this product is out of stock.')
            return redirect('ProductDetail', myid=proid)

        if quantity > available_stock:
            messages.error(
                request,
                f'Only {available_stock} units are available.'
            )
            return redirect('ProductDetail', myid=proid)
        price = int(product.Pro_price)
        finalprice = price * quantity

        cartdata = product_cart(
            Product_id=product,
            L_id=user,
            Product_name=product.Pro_name,
            Price=price,
            Quantity=quantity,
            Final_price=finalprice,
            Order_status=0
        )

        cartdata.save()

        messages.success(request, 'Product added to cart successfully!')
        return redirect(Cart)

    except login.DoesNotExist:
        request.session.flush()
        messages.error(request, 'Please login again.')
        return redirect(index)

    except (product_detail.DoesNotExist, ValueError, TypeError):
        messages.error(request, 'Invalid product or quantity.')
        return redirect('product.html')


def OrderComplete(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        address = request.POST.get("address")
        uid = request.session['log_id']
        cust_detail = customer_detail.objects.filter(
            L_id_id=uid
        ).first()

        if not address and cust_detail:
            address = cust_detail.Address

        if not address:
            messages.error(request, "Please enter your delivery address.")
            return redirect('Cart')
        paymentopt = request.POST.get("payment")
        print(paymentopt)
        if paymentopt == "online":
            return render(request, 'payment.html')
        else:
            try:
                with transaction.atomic():

                    cart_items = list(
                        product_cart.objects.filter(
                            L_id=uid,
                            Order_status=0
                        ).select_related('Product_id').order_by('Product_id_id')
                    )

                    if not cart_items:
                        messages.error(request, "Your cart is empty.")
                        return redirect('Cart')

                    # Product-wise requested quantity
                    requested_quantities = {}

                    for item in cart_items:
                        product_id = item.Product_id_id
                        requested_quantities[product_id] = (
                                requested_quantities.get(product_id, 0)
                                + item.Quantity
                        )

                    # Lock and validate stock
                    stock_rows_by_product = {}

                    for product_id in sorted(requested_quantities):

                        stock_rows = list(
                            product_stock_detail.objects.select_for_update().filter(
                                Pro_id_id=product_id,
                                Quantity__gt=0
                            ).order_by('Updated_time', 'id')
                        )

                        available_stock = sum(row.Quantity for row in stock_rows)

                        if requested_quantities[product_id] > available_stock:
                            messages.error(
                                request,
                                f"Only {available_stock} units are available."
                            )
                            return redirect('Cart')

                        stock_rows_by_product[product_id] = stock_rows

                    # Calculate cart total
                    carttotal = sum(item.Final_price for item in cart_items)

                    # Create order
                    orderdata = product_order(
                        L_id=login(id=uid),
                        Address=address,
                        Total_amount=carttotal,
                        Payment_status=paymentopt,
                        order_status=0
                    )

                    orderdata.save()

                    # Reduce stock
                    for product_id, requested_qty in requested_quantities.items():

                        remaining = requested_qty

                        for stock_row in stock_rows_by_product[product_id]:

                            if remaining <= 0:
                                break

                            deduct_qty = min(stock_row.Quantity, remaining)

                            stock_row.Quantity -= deduct_qty
                            stock_row.save()

                            remaining -= deduct_qty

                    # Update cart
                    for item in cart_items:
                        item.Order_id = orderdata.id
                        item.Order_status = 1
                        item.save()
                messages.success(request, "Your order has been placed successfully!")
                return render(request, 'orderplaced.html')

            except Exception as e:
                messages.error(request, "Unable to place order. Please try again.")
                print("Order Error:", e)
                return redirect('Cart')


def payment(request):
    return render(request, 'payment.html')



from django.db import transaction
from django.db.models import Sum

def verifypayment(request):
    if request.method != 'POST':
        return render(request, 'payment.html')

    uid = request.session.get('log_id')

    if not uid:
        messages.error(request, 'Please login to continue.')
        return redirect(index)

    try:
        user = login.objects.get(id=uid)

        name = request.POST.get("name", "").strip()
        card_number = request.POST.get("number", "").strip()
        card_cvv = request.POST.get("security-code", "").strip()
        exp_date = request.POST.get("expiration-month-and-year", "").strip()

        if not all([name, card_number, card_cvv, exp_date]):
            messages.error(request, 'Please fill all payment details.')
            return redirect('Cart')

        cartitems = product_cart.objects.filter(
            L_id=user,
            order_status='pending'
        )

        carttotal = cartitems.aggregate(
            total=Sum("Final_price")
        )["total"] or 0

        if carttotal <= 0:
            messages.error(request, 'Your cart is empty.')
            return redirect('Cart')

        carddetail = card_detail.objects.first()

        if not carddetail:
            messages.error(request, 'Demo card is not configured.')
            return redirect('Cart')

        if (
            carddetail.name.strip().lower() != name.lower()
            or carddetail.card_number != card_number
            or carddetail.card_cvv != card_cvv
            or carddetail.exp_date != exp_date
        ):
            messages.error(request, 'Payment failed. Wrong payment details.')
            return redirect('Cart')

        cust_detail = customer_detail.objects.filter(L_id=user).first()

        if not cust_detail or not cust_detail.Address:
            messages.error(request, 'Please complete your delivery address.')
            return redirect('Cart')

        with transaction.atomic():
            # Lock the demo card record during payment
            carddetail = card_detail.objects.select_for_update().get(
                id=carddetail.id
            )

            if carddetail.card_balance < carttotal:
                messages.error(request, 'Insufficient card balance.')
                return redirect('Cart')

            # Deduct demo balance
            carddetail.card_balance -= carttotal
            carddetail.save(update_fields=['card_balance'])

            # Create order
            orderdata = product_order.objects.create(
                L_id=user,
                Address=cust_detail.Address,
                Total_amount=carttotal,
                Payment_status="online",
                order_status="placed"
            )

            # Update only this user's pending cart items
            cartitems.update(
                Order_id=orderdata.id,
                Order_status=1
            )

        messages.success(request, 'Demo payment successful.')
        return render(request, 'orderplaced.html')

    except login.DoesNotExist:
        request.session.flush()
        messages.error(request, 'Please login again.')
        return redirect(index)


def orderplaced(request):
    return render(request, 'orderplaced.html')


def RemoveFromCart(request, did):
    product_cart.objects.filter(id=did).delete()

    cartitems = product_cart.objects.all()
    carttotal = product_cart.objects.aggregate(Sum("Final_price"))
    carttotal = carttotal.get("Final_price__sum")

    print(carttotal)
    uid = request.session['log_id']
    uname = customer_detail.objects.filter(L_id=login(id=uid))

    context = {
        'cartitems': cartitems,
        'carttotal': carttotal,
        'uname': uname,
    }

    return render(request, 'checkout.html', context)


def SubmitReview(request):
    uid = request.session['log_id']
    if request.method == 'POST':
        ratings = request.POST.get("input-1")
        feedback = request.POST.get("feedback")
        print(ratings)
        print(feedback)
        subreview = FEEDBACK_TABLE(L_ID=login(id=uid), RATINGS=ratings, COMMENT=feedback)
        subreview.save()

    return redirect(index)


def SearchResult(request):
    if request.method == 'GET':
        search = request.GET.get("search")
        print(search)
        post = product_detail.objects.all().filter(Pro_name__icontains=search)
        print(post)
        default_page = 1
        page = request.GET.get('page', default_page)

        # Get queryset of items to paginate
        items = product_detail.objects.filter(Pro_name__icontains=search)

        # Paginate items
        items_per_page = 4
        paginator = Paginator(items, items_per_page)

        try:
            items_page = paginator.page(page)
        except PageNotAnInteger:
            items_page = paginator.page(default_page)
        except EmptyPage:
            items_page = paginator.page(paginator.num_pages)

        productview = {
            'items_page': items_page,
            'post': post
        }
        return render(request, 'searchresult.html', productview)


def forgotpassword(request):
    if request.method == 'POST':
        username = request.POST.get('email')

        if not username:
            messages.error(request, 'Please enter your email.')
            return redirect(index)

        try:
            user = login.objects.get(Email=username)

            token = signing.dumps(
                {
                    'user_id': user.id,
                    'email': user.Email
                },
                salt='mymobile.password_reset'
            )

            reset_url = request.build_absolute_uri(
                reverse('reset_password', kwargs={'token': token})
            )

            message = (
                f'Hello,\n\n'
                f'Click the link below to reset your password:\n\n'
                f'{reset_url}\n\n'
                f'This link expires in 1 hour.\n'
                f'If you did not request this, ignore this email.'
            )

            send_mail(
                'Reset Your E-commerce Password',
                message,
                None,
                [user.Email],
                fail_silently=False,
            )

        except login.DoesNotExist:
            pass

        messages.info(
            request,
            'If this email is registered, a password reset link will be sent.'
        )
        return redirect(index)

    return redirect(index)

def reset_password(request, token):
    try:
        data = signing.loads(
            token,
            salt='mymobile.password_reset',
            max_age=3600
        )

        user = login.objects.get(
            id=data['user_id'],
            Email=data['email']
        )

    except (signing.BadSignature, signing.SignatureExpired,
            login.DoesNotExist, KeyError):
        messages.error(request, 'Password reset link is invalid or expired.')
        return redirect(index)

    if request.method == 'POST':
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password or not confirm_password:
            messages.error(request, 'Please enter both passwords.')
            return redirect(request.path)

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect(request.path)

        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters.')
            return redirect(request.path)

        user.Password = make_password(password)
        user.save(update_fields=['Password'])

        messages.success(request, 'Password reset successfully. Please login.')
        return redirect(index)

    return render(request, 'reset_password.html')


def yourorders(request):
    uid = request.session.get('log_id')
    print("CART SESSION USER ID:", uid)
    if not uid:
        messages.error(request, 'Please login to view your orders.')
        return redirect(index)

    try:
        user = login.objects.get(id=uid)

        orderdata = product_order.objects.filter(
            L_id=user
        )

        productview = {
            'logdetail': [user],
            'orderdata': orderdata
        }

        return render(request, 'yourorders.html', productview)

    except login.DoesNotExist:
        request.session.flush()
        messages.error(request, 'Please login again.')
        return redirect(index)



def yourordersingle(request, yoid):
    try:
        uid = request.session['log_id']
        logdetail = login.objects.all()
        statedetail = state.objects.all()
        citydetail = city.objects.all()
        areadetail = area.objects.all()
        cartdetail = product_cart.objects.filter(Order_id=yoid)

        try:
            profiledata = customer_detail.objects.get(L_id=uid)
        except customer_detail.DoesNotExist:
            profiledata = None

        details = {
            'logdetail': logdetail,
            'statedetail': statedetail,
            'citydetail': citydetail,
            'areadetail': areadetail,
            'profiledata': profiledata,
            'cartdetail': cartdetail,

        }
        return render(request, 'yourordersingle.html', details)
    except:
        pass

    return render(request, 'yourordersingle.html')
