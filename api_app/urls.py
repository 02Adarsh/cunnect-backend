from django.urls import path

from . import views

urlpatterns = [
    # ---- student auth / dashboard ----
    path("health/", views.health),
    path("app/version/", views.app_version),
    # ⭐ SECURITY 2026-10-25: debug/fcm + debug/gh routes REMOVED — they were
    # public (no @admin_required) and leaked FCM/GitHub state + let anyone
    # trigger test push notifications (?test=1). Do NOT re-add without auth.
    path("food/upi-qr/", views.upi_qr),
    path("vendor/upi/", views.vendor_upi),
    path("vendor/profile/", views.vendor_profile_update),
    path("vendor/upi-qr-upload/", views.vendor_upi_qr_upload),
    path("vendor/logo-upload/", views.vendor_logo_upload),
    path("auth/student-login/", views.student_login),
    path("student/dashboard/", views.student_dashboard),
    path("student/support/", views.student_support),
    path("student/profile/", views.student_profile),

    # ---- CUnnect Feed: notices + polls + reactions + comments ----
    path("notices/", views.notices_list),
    path("store/sections/", views.store_sections),
    path("polls/", views.polls_list),
    path("polls/<int:poll_id>/vote/", views.poll_vote),
    path("feed/<str:kind>/<int:object_id>/react/", views.feed_react),
    path("feed/<str:kind>/<int:object_id>/comments/", views.feed_comments),
    path("feed/<str:kind>/<int:object_id>/comments/add/", views.feed_comment_add),
    path("feed/<str:kind>/<int:object_id>/comments/<int:comment_id>/delete/",
         views.feed_comment_delete),
    path("feed/<str:kind>/<int:object_id>/comments/<int:comment_id>/react/",
         views.feed_comment_react),

    # ---- food ----
    path("food/home/", views.food_home),
    path("food/coupon/validate/", views.food_coupon_validate),
    path("food/orders/", views.food_place_order),
    path("food/my-orders/", views.food_my_orders),
    path("food/orders/status/", views.food_orders_status),
    path("device/token/", views.device_token),
    path("vendor/device/token/", views.vendor_device_token),
    path("vendor/silence/", views.vendor_silence),
    path("food/notifications/", views.food_notifications),
    path("food/notifications/read/", views.food_notifications_read),

    # ---- vendor portal ----
    path("vendor/login/", views.vendor_login),
    path("vendor/dashboard/", views.vendor_dashboard),
    path("vendor/orders/<int:order_id>/start-delivery/", views.vendor_start_delivery),
    path("vendor/orders/<int:order_id>/verify-otp/", views.vendor_verify_otp),
    path("vendor/orders/<int:order_id>/<str:action>/", views.vendor_order_action),
    path("vendor/menu/", views.vendor_menu),
    path("vendor/menu/add/", views.vendor_menu_add),
    path("vendor/menu/<int:item_id>/edit/", views.vendor_menu_edit),
    path("vendor/menu/<int:item_id>/photo/", views.vendor_menu_photo),
    path("vendor/menu/<int:item_id>/toggle/", views.vendor_menu_toggle),    path("vendor/menu/<int:item_id>/delete/", views.vendor_menu_delete),

    path("vendor/kitchen/<str:state>/", views.vendor_kitchen),
    path("vendor/earnings/", views.vendor_earnings),

    # ---- delivery portal ----
    path("delivery/login/", views.delivery_login),
    path("delivery/dashboard/", views.delivery_dashboard),
    path("delivery/claim/<int:order_id>/", views.delivery_claim),
    path("delivery/verify-otp/<int:order_id>/", views.delivery_verify_otp),

    # ---- printout ----
    path("print/pages/", views.print_page_count),
    path("print/vendors/", views.print_vendors),
    path("print/orders/", views.print_place_order),
    path("print/my-orders/", views.print_my_orders),
    path("print/vendor/dashboard/", views.print_vendor_dashboard),
    path("print/vendor/prices/", views.print_vendor_prices),
    path("print/orders/<int:order_id>/file/", views.print_order_file),
    # ⭐ v80: OTP verify — a print job can only be completed with it
    path("print/orders/<int:order_id>/verify-otp/",
         views.print_order_verify_otp),
    path("print/orders/<int:order_id>/<str:action>/", views.print_order_action),

    # ---- chat (network app) ----
    path("chat/rooms/", views.chat_rooms),
    path("chat/rooms/create/", views.chat_rooms_create),
    path("chat/rooms/<str:name>/", views.chat_room_detail),
    path("chat/rooms/<str:name>/join/", views.chat_room_join),
    path("chat/rooms/<str:name>/messages/", views.chat_send_message),
    path("chat/rooms/<str:name>/polls/", views.chat_send_poll),
    path("chat/polls/<int:poll_id>/vote/", views.chat_poll_vote),
    path("chat/messages/<int:message_id>/like/", views.chat_message_like),
    path("chat/messages/<int:message_id>/pin/", views.chat_message_pin),

    # ---- store ----
    path("store/home/", views.store_home),

    # ⭐ v109: CUnnect Mart — Blinkit-style grocery store
    path("mart/home/", views.mart_home),
    path("mart/order/place/", views.mart_order_place),
    path("mart/my-orders/", views.mart_my_orders),
    path("mart/order/<str:order_no>/", views.mart_order_detail),
    path("mart/order/<str:order_no>/upi/", views.mart_order_upi),
    path("mart/order/<str:order_no>/paid/", views.mart_order_paid),
    path("mart/order/<str:order_no>/cancel/", views.mart_order_cancel),
    # ⭐ v109: CUnnect Mart — admin
    path("admin/mart/config/", views.admin_mart_config),
    path("admin/mart/seed/", views.admin_mart_seed),
    path("admin/mart/categories/", views.admin_mart_categories),
    path("admin/mart/categories/<int:category_id>/",
         views.admin_mart_category_detail),
    path("admin/mart/products/", views.admin_mart_products),
    path("admin/mart/products/<int:product_id>/",
         views.admin_mart_product_detail),
    path("admin/mart/products/<int:product_id>/photo/",
         views.admin_mart_product_photo),
    path("admin/mart/orders/", views.admin_mart_orders),
    path("admin/mart/orders/<str:order_no>/<str:action>/",
         views.admin_mart_order_action),
    # ⭐ v109.1: CUnnect Mart — partner portal (vendor) API
    path("vendor/mart/dashboard/", views.vendor_mart_dashboard),
    path("vendor/mart/products/", views.vendor_mart_products),
    path("vendor/mart/products/<int:product_id>/",
         views.vendor_mart_product_detail),
    path("vendor/mart/products/<int:product_id>/photo/",
         views.vendor_mart_product_photo),
    path("vendor/mart/categories/", views.vendor_mart_categories),
    path("vendor/mart/settings/", views.vendor_mart_settings),
    path("vendor/mart/orders/<str:order_no>/<str:action>/",
         views.vendor_mart_order_action),

    # ---- UMS (scraper_app bridge) ----
    path("auth/login1/", views.api_login_step1),    path("auth/login2/", views.api_login_step2),
    path("auth/register/", views.api_register),
    path("auth/otp-verify/", views.api_otp_verify),
    path("auth/resend-otp/", views.api_resend_otp),
    path("auth/forgot/", views.api_forgot_password),
    path("auth/forgot-link/", views.api_forgot_link),
    path("auth/reset/<str:uidb64>/<str:token>/", views.api_reset_page),
    path("auth/reset-link-password/", views.api_reset_link_password),
    # ⭐ v70: logout frees the single-device lock
    path("auth/logout/", views.auth_logout),
    path("auth/reset-password/", views.api_reset_password),
    path("auth/complete-profile/", views.api_complete_profile),
    path("ums/stage1/", views.ums_stage1),
    path("ums/stage2/", views.ums_stage2),
    path("ums/demo/", views.ums_demo),
    path("ums/saved-uids/", views.ums_saved_uids),
    path("ums/dashboard/", views.ums_dashboard),
    path("store/hostel/", views.store_hostel),
    path("store/hostel/order/", views.store_hostel_order),
    path("store/hostel/my-orders/", views.store_hostel_my_orders),
    path("vendor/hostel-orders/", views.vendor_hostel_orders),
    # ⭐ v80: OTP verify — a hostel order can only be delivered with it
    path("vendor/hostel-orders/<int:order_id>/verify-otp/",
         views.vendor_hostel_verify_otp),
    path("vendor/hostel-order-status/", views.vendor_hostel_order_status),
    # ⭐ v61: hostel vendor manages the catalogue from their own portal
    path("vendor/hostel-products/", views.vendor_hostel_products),
    path("vendor/hostel-products/<int:product_id>/",
         views.vendor_hostel_product_detail),
    path("vendor/hostel-products/<int:product_id>/photo/",
         views.vendor_hostel_product_photo),
    # ⭐ v61: any vendor edits their storefront name + description
    path("vendor/store-settings/", views.vendor_store_settings),
    path("ums/captcha/", views.ums_captcha),
    path("ums/verify-captcha/", views.ums_verify_captcha),
    path("ums/pdf/<int:index>/", views.ums_course_pdf),
    path("ums/semester/", views.ums_semester),
    path("ums/receipt/<str:receipt_id>/", views.ums_fee_receipt),
    path("ums/photo/", views.ums_profile_photo),
    path("ums/id-card/", views.ums_id_card),
    path("ums/id-card/remove/", views.ums_id_card_remove),
    path("ums/ping/", views.ums_ping),
    path("ums/logout/", views.ums_logout),
    # ⭐ Admin panel
    path("admin/login/", views.admin_login),
    path("admin/overview/", views.admin_overview),
    path("admin/live-users/", views.admin_live_users),
    path("admin/vendors/", views.admin_vendors),
    path("admin/vendors/<int:vendor_id>/", views.admin_vendor_detail),
    # ⭐ v81: admin reaches the AUTO portal from the panel
    path("admin/auto-partners/", views.admin_auto_partners),
    path("admin/auto-partners/add/", views.admin_auto_partner_create),
    path("admin/auto-partners/<int:vendor_id>/",
         views.admin_auto_partner_detail),
    path("admin/auto-calls/", views.admin_auto_calls),
    path("admin/students/", views.admin_students),
    path("admin/students/<int:user_id>/<str:action>/",
         views.admin_student_action),
    path("admin/orders/", views.admin_orders),
    path("admin/order-kinds/", views.admin_order_kinds),
    path("admin/orders/<str:kind>/<int:order_id>/status/",
         views.admin_order_status),
    path("admin/food-items/", views.admin_food_items),
    path("admin/food-items/<int:item_id>/", views.admin_food_item_detail),
    path("admin/coupons/", views.admin_coupons),
    path("admin/coupons/<int:coupon_id>/", views.admin_coupon_detail),
    path("admin/notices/", views.admin_notices),
    path("admin/notices/<int:notice_id>/", views.admin_notice_detail),
    path("admin/setup-superuser/", views.admin_create_superuser),
    path("admin/stats/", views.admin_stats),
    path("admin/sections/", views.admin_store_sections),
    path("admin/sections/<int:section_id>/", views.admin_store_section_detail),
    # ⭐ v60: hostel products (admin full control)
    path("admin/hostel-products/", views.admin_hostel_products),
    path("admin/hostel-products/<int:product_id>/",
         views.admin_hostel_product_detail),
    path("admin/hostel-products/<int:product_id>/photo/",
         views.admin_hostel_product_photo),
    path("admin/vendors/<int:vendor_id>/portal/", views.admin_vendor_portal),
    path("admin/vendors/<int:vendor_id>/qr/", views.admin_vendor_qr),
    path("admin/support/<int:request_id>/ack/", views.admin_support_ack),
    path("admin/support/<int:request_id>/delete/",
         views.admin_support_delete),
    path("admin/banners/", views.admin_banners),
    path("admin/banners/<int:banner_id>/", views.admin_banner_detail),
    path("admin/feed/", views.admin_feed_list),
    path("admin/feed/post/", views.admin_feed_post),
    path("admin/feed/<str:kind>/<int:object_id>/pin/", views.admin_feed_pin),
    path("admin/feed/<str:kind>/<int:object_id>/delete/",
         views.admin_feed_delete),
    path("admin/support/", views.admin_support),
    path("admin/broadcast/", views.admin_broadcast),

    # ⭐ v66: CUnnect Ride — student booking
    path("ride/estimate/", views.ride_estimate),
    path("ride/book/", views.ride_book),
    path("ride/list/", views.ride_list),
    # ⭐ v74: literal paths must stay ABOVE the ride/<code>/ catch-all
    path("ride/stats/", views.ride_stats),
    path("ride/<str:ride_code>/", views.ride_detail),
    path("ride/<str:ride_code>/cancel/", views.ride_cancel),
    path("ride/<str:ride_code>/pay/", views.ride_pay),
    # ⭐ v75: payment QR with the amount locked (rider UPI / platform fallback)
    path("ride/upi/<str:ride_code>/", views.ride_upi),
    path("ride/<str:ride_code>/pay-balance/", views.ride_pay_balance),
    path("ride/<str:ride_code>/verify-otp/", views.ride_verify_otp),

    # ⭐ v66: CUnnect Ride — ride partner portal
    path("ride/vendor/profile/", views.ride_vendor_profile),
    # ⭐ v73: rider "I am not available" slots (daily + specific dates)
    # ⭐ v77: the partner's garage (several cars, each with a plate)
    path("ride/vendor/vehicles/", views.ride_vendor_vehicles),
    path("ride/vendor/vehicles/<int:vehicle_id>/delete/",
         views.ride_vendor_vehicle_delete),
    path("ride/vendor/blocks/", views.ride_vendor_blocks),
    path("ride/vendor/blocks/<int:block_id>/delete/",
         views.ride_vendor_block_delete),
    # ⭐ v79/v81: one tap -> every auto partner is alerted at once
    path("ride/auto/call/", views.ride_auto_call),
    # ⭐ v81: the AUTO partner's own portal
    path("ride/auto/incoming/", views.ride_auto_incoming),
    path("ride/auto/respond/", views.ride_auto_respond),
    path("ride/auto/history/", views.ride_auto_history),
    # ⭐ v83: the student’s own AUTO calls (My Orders → RIDE tab)
    path("ride/auto/my-calls/", views.ride_auto_my_calls),
    path("ride/auto/status/", views.ride_auto_status),
    path("ride/vendor/requests/", views.ride_vendor_requests),
    path("ride/vendor/rides/", views.ride_vendor_rides),
    path("ride/vendor/accept/<str:ride_code>/", views.ride_vendor_accept),
    path("ride/vendor/reject/<str:ride_code>/", views.ride_vendor_reject),
    # ⭐ v75: rider confirms the payment himself — nothing is automatic
    path("ride/vendor/confirm/<str:ride_code>/", views.ride_vendor_confirm),
    path("ride/vendor/arrived/<str:ride_code>/", views.ride_vendor_arrived),
    # ⭐ v68: rider types the student's OTP here to start the ride
    path("ride/vendor/start/<str:ride_code>/", views.ride_vendor_start),
    # ⭐ v68: rider app pushes GPS while the ride is live
    path("ride/vendor/location/<str:ride_code>/", views.ride_vendor_location),
    # v72: student shares their live position with the rider
    path("ride/student/location/<str:ride_code>/",
         views.ride_student_location),
    path("ride/vendor/complete/<str:ride_code>/", views.ride_vendor_complete),
    # ⭐ v74: safety, cash collection, fare split, statistics
    path("ride/<str:ride_code>/sos/", views.ride_sos),
    path("ride/vendor/collect-balance/<str:ride_code>/",
         views.ride_vendor_collect_balance),
    path("ride/<str:ride_code>/pax/", views.ride_pax),
    path("ride/<str:ride_code>/pax/<int:pax_id>/", views.ride_pax_action),
]
