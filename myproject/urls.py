"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve as static_serve
from django.contrib.auth import views as auth_views
from django.http import HttpResponse
from network import views as network_views
from myapp import views


# ⭐ v93 security audit (L-04): basic well-known metadata files.
_ROBOTS_TXT = """User-agent: *
Disallow: /admin/
Disallow: /ws/

Sitemap: https://cunnect.online/
"""

_SECURITY_TXT = """Contact: mailto:security@culkomail.in
Expires: 2027-12-31T23:59:59IST
Preferred-Languages: en, hi
Canonical: https://cunnect.online/.well-known/security.txt
"""


def robots_txt(request):
    return HttpResponse(_ROBOTS_TXT, content_type="text/plain")


def security_txt(request):
    return HttpResponse(_SECURITY_TXT, content_type="text/plain")


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api_app.urls')),
    path('robots.txt', robots_txt),
    path('.well-known/security.txt', security_txt),
    path('', include('myapp.urls')),
    path('food/', include('food.urls')),
    #path('network/', include('network.urls')),
    path("chat/", include("network.urls")),
    path("vendor/login/", views.vendor_login, name="vendor_login"),
    path("vendor/dashboard/", views.vendor_dashboard, name="vendor_dashboard"),
     # Password Reset URLs
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(template_name='password_reset.html'), 
         name='password_reset'),

    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), 
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), 
         name='password_reset_confirm'),

    path('reset/done/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), 
         name='password_reset_complete'),

    path("vendor/menu/", views.vendor_menu, name="vendor_menu"),

    path(
        "vendor/menu/add/",
        views.vendor_add_item,
        name="vendor_add_item"
    ),

    path(
        "vendor/menu/<int:item_id>/edit/",
        views.vendor_edit_item,
        name="vendor_edit_item"
    ),

    path(
        "vendor/menu/<int:item_id>/toggle/",
        views.vendor_toggle_item,
        name="vendor_toggle_item"
    ),
    path(
        "vendor/orders/<int:order_id>/<str:action>/",
        views.vendor_update_order_status,
        name="vendor_update_order_status"
    ),

    path(
        "delivery/login/",
        views.delivery_login,
        name="delivery_login"
    ),

    path(
        "delivery/dashboard/",
        views.delivery_dashboard,
        name="delivery_dashboard"
    ),

    path(
        "delivery/claim/<int:order_id>/",
        views.delivery_claim_order,
        name="delivery_claim_order"
    ),

    path(
        "delivery/verify-otp/<int:order_id>/",
        views.delivery_verify_otp,
        name="delivery_verify_otp"
    ),
    
    path(
        "vendor/delivery/",
        views.vendor_delivery_panel,
        name="vendor_delivery_panel"
    ),

    path(
        "vendor/delivery/start/<int:order_id>/",
        views.vendor_start_delivery,
        name="vendor_start_delivery"
    ),

    path(
        "vendor/delivery/verify-otp/<int:order_id>/",
        views.vendor_verify_delivery_otp,
        name="vendor_verify_delivery_otp"
    ),

    path(
        "vendor/earnings/",
        views.vendor_earnings,
        name="vendor_earnings"
    ),
    path(
        "vendor/profile/",
        views.vendor_profile_page,
        name="vendor_profile"
    ),

    path(
        "printout/",
        views.printout_home,
        name="printout_home"
    ),

    path(
        "print-vendor/dashboard/",
        views.print_vendor_dashboard,
        name="print_vendor_dashboard"
    ),

    path("printout/vendor/<int:vendor_id>/", views.print_vendor_shop, name="print_vendor_shop"),
    path("printout/my-orders/", views.my_print_orders, name="my_print_orders"),
    path("print-vendor/order/<int:order_id>/<str:action>/", views.print_update_order, name="print_update_order"),

    path(
        "vendor/orders/realtime/",
        views.vendor_orders_realtime_api,
        name="vendor_orders_realtime_api"
    ),

    path("store/", views.store_home, name="store_home"),
    path('collegia/', include('scraper_app.urls')),
    path(
        "printout/realtime/",
        views.print_realtime_api,
        name="print_realtime_api"
    ),
    path(
        "print-vendor/prices/",
        views.print_update_prices,
        name="print_update_prices"
    ),

    path(
        "vendor/kitchen-off/",
        views.vendor_kitchen_off,
        name="vendor_kitchen_off"
    ),
    path(
        "vendor/kitchen-off/",
        views.vendor_kitchen_off,
        name="vendor_kitchen_off"
    ),

    path(
        "vendor/kitchen-on/",
        views.vendor_kitchen_on,
        name="vendor_kitchen_on"
    ),
    path(
        "chat-under-construction/",
        views.chat_under_construction,
        name="chat_under_construction"
    ),
    

]

# ⭐ v109.1 FIX: production (DEBUG=False) me bhi media serve ho.
# django.conf.urls.static.static() DEBUG=False par khali list return
# karta hai — isliye VPS ke baad Render pe /media/apk/*.apk 404 de
# raha tha (update download fail). Explicit serve pattern hamesha
# chalta hai; document_root MEDIA_ROOT hi hai (repo media: APK +
# purani profile photos sab ab live URL pe).
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
if not settings.DEBUG:

    def _media_serve(request, path):
        """⭐ v109.1: media files with HTTP Range (resume) support.

        Django ka built-in serve Range requests support NAHI karta —
        har retry poori file 0 se bhejta tha. Phone ke flaky network
        pe 72 MB APK kabhi complete nahi hota tha (HTTP_DATA_ERROR →
        WAITING_TO_RETRY → 0 se restart). Ab:
        - 206 Partial Content + Accept-Ranges → resume works
        - ETag → unchanged files 304 (koi dobara transfer nahi)
        - .apk ka sahi MIME → installer turant khulta hai
        """
        import mimetypes
        import os as _os
        import re as _re
        from django.http import (StreamingHttpResponse, HttpResponse,
                                 HttpResponseNotModified, Http404)

        root = str(settings.MEDIA_ROOT)
        full = _os.path.normpath(_os.path.join(root, str(path)))
        if (not full.startswith(root + _os.sep)) or (not _os.path.isfile(full)):
            raise Http404("No such file.")

        size = _os.path.getsize(full)
        etag = '"{:x}-{:x}"'.format(size, int(_os.path.getmtime(full)))
        if etag in (request.META.get("HTTP_IF_NONE_MATCH") or ""):
            return HttpResponseNotModified()

        ctype, _ = mimetypes.guess_type(full)
        if full.lower().endswith(".apk"):
            ctype = "application/vnd.android.package-archive"
        if not ctype:
            ctype = "application/octet-stream"

        def _chunks(f, remaining):
            try:
                while remaining > 0:
                    data = f.read(min(64 * 1024, remaining))
                    if not data:
                        break
                    remaining -= len(data)
                    yield data
            finally:
                f.close()

        rng = (request.META.get("HTTP_RANGE") or "").strip()
        m = _re.match(r"^bytes=(\d*)-(\d*)$", rng)
        if m and (m.group(1) or m.group(2)):
            s, e = m.group(1), m.group(2)
            if s:
                start = int(s)
                end = int(e) if e else size - 1
            else:
                start = max(0, size - int(e))
                end = size - 1
            if start >= size or end >= size or start > end:
                resp = HttpResponse(status=416)
                resp["Content-Range"] = "bytes */%d" % size
                return resp
            f = open(full, "rb")
            f.seek(start)
            length = end - start + 1
            resp = StreamingHttpResponse(_chunks(f, length), status=206,
                                         content_type=ctype)
            resp["Content-Range"] = "bytes %d-%d/%d" % (start, end, size)
            resp["Content-Length"] = str(length)
        else:
            f = open(full, "rb")
            resp = StreamingHttpResponse(_chunks(f, size),
                                         content_type=ctype)
            resp["Content-Length"] = str(size)
            resp["ETag"] = etag
        resp["Accept-Ranges"] = "bytes"
        return resp

    urlpatterns += [
        re_path(
            r"^media/(?P<path>.*)$",
            _media_serve,
        ),
    ]