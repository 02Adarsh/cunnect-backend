import random

from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    is_verified = models.BooleanField(default=False)
    otp = models.CharField(max_length=6, blank=True, null=True)
    otp_created_at = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True
    )

    phone = models.CharField(max_length=15, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    branch = models.CharField(max_length=100, blank=True, null=True)
    year = models.CharField(max_length=20, blank=True, null=True)
    stay_type = models.CharField(max_length=20, blank=True, null=True)
    profile_photo = models.ImageField(
        upload_to="profile_photos/",
        blank=True,
        null=True
    )
    consent = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

    @staticmethod
    def generate_otp():
        return str(random.randint(100000, 999999))


class VendorProfile(models.Model):
    VENDOR_TYPE_CHOICES = [
        ("food", "Food Vendor"),
        ("printout", "Printout Vendor"),
        ("hostel", "Hostel Essentials Vendor"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="vendor_profile"
    )

    business_name = models.CharField(max_length=150)

    # ⭐ Free-form: built-in types (food/printout/hostel) OR the key of a
    # custom StoreSection created from the admin portal.
    vendor_type = models.CharField(
        max_length=30,
        default="food"
    )

    # ⭐ kitchen on/off — persisted in the DB (no reset on restart)
    kitchen_open = models.BooleanField(default=True)

    phone = models.CharField(
        max_length=15,
        unique=True,
        null=True,
        blank=True
    )

    # Printout vendor price settings.
    # Student automatic total = pages × copies × selected price.
    bw_price_per_page = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=1.00
    )

    color_price_per_page = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=5.00
    )

    is_approved = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    # ⭐ Hostel Essentials vendor's UPI ID (shown to students for payment)
    upi_id = models.CharField(max_length=120, blank=True, default="")
    upi_qr_image = models.ImageField(
        upload_to="vendor_qr/", blank=True, null=True)
    logo = models.ImageField(
        upload_to="vendor_logo/", blank=True, null=True)

    # ⭐ v61: vendor-controlled storefront content — the description shown
    # on the store card / store page is set from the vendor portal.
    store_description = models.TextField(blank=True, default="")

    def __str__(self):
        return f"{self.business_name} - {self.vendor_type}"


class DeliveryProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="delivery_profile"
    )

    phone = models.CharField(
        max_length=15,
        unique=True,
        null=True,
        blank=True
    )

    is_approved = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Delivery - {self.user.username}"


class ChatRoom(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ChatMessage(models.Model):
    room = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE,
        related_name="messages"
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    image = models.ImageField(
        upload_to="chat_images/",
        blank=True,
        null=True
    )
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["timestamp"]

    def __str__(self):
        return f"{self.user.username}: {self.message[:50]}"


class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True, null=True)

    image = models.ImageField(
        upload_to="banners/images/",
        blank=True,
        null=True
    )

    video = models.FileField(
        upload_to="banners/videos/",
        blank=True,
        null=True
    )

    button_text = models.CharField(
        max_length=100,
        default="Explore Now"
    )

    button_link = models.CharField(
        max_length=200,
        default="#"
    )

    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class SupportRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="support_requests"
    )

    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.subject}"


class PrintOrder(models.Model):
    PRINT_TYPE_CHOICES = [
        ("bw", "Black & White"),
        ("color", "Color Print"),
        ("mixed", "Mixed B&W + Color"),
    ]

    PAPER_SIZE_CHOICES = [
        ("a4", "A4"),
        ("a3", "A3"),
    ]

    PRINT_SIDE_CHOICES = [
        ("single", "One Side"),
        ("double", "Double Side"),
    ]

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("printing", "Printing"),
        ("ready", "Ready for Pickup"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    vendor = models.ForeignKey(
        VendorProfile,
        on_delete=models.CASCADE,
        related_name="print_orders"
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="print_orders"
    )

    document = models.FileField(
        upload_to="print_orders/%Y/%m/"
    )

    pages = models.PositiveIntegerField()
    copies = models.PositiveIntegerField(default=1)

    # For mixed print orders, B&W and Color pages are saved separately.
    bw_pages = models.PositiveIntegerField(default=0)
    color_pages = models.PositiveIntegerField(default=0)

    # Examples: "1-4, 8" and "5-7, 9-10"
    bw_page_ranges = models.CharField(max_length=500, blank=True)
    color_page_ranges = models.CharField(max_length=500, blank=True)

    print_type = models.CharField(
        max_length=10,
        choices=PRINT_TYPE_CHOICES,
        default="bw"
    )

    paper_size = models.CharField(
        max_length=5,
        choices=PAPER_SIZE_CHOICES,
        default="a4"
    )

    print_side = models.CharField(
        max_length=10,
        choices=PRINT_SIDE_CHOICES,
        default="single"
    )

    binding = models.BooleanField(default=False)
    lamination = models.BooleanField(default=False)
    notes = models.TextField(blank=True)

    # ⭐ UPI payment proof — full transaction ID (pasted from UPI app)
    txn_id = models.CharField(max_length=64, blank=True, default="")
    txn_last4 = models.CharField(max_length=4, blank=True, default="")

    final_amount = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default="pending"
    )

    # ⭐ v80: hand-over OTP. The student shows it at the counter and the
    # print vendor has to type it in — the job cannot be marked COMPLETED
    # until the OTP matches. Same rule the food section already follows.
    delivery_otp = models.CharField(max_length=4, blank=True, default="")
    otp_verified = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        import random

        if not self.delivery_otp:
            self.delivery_otp = str(random.randint(1000, 9999))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Print #{self.id} - {self.student.username}"

    @property
    def file_name(self):
        return self.document.name.split("/")[-1]


class UmsSaved(models.Model):
    """⭐ UMS saved password+cookies — stored in the DB so a Render restart
    does not force another captcha."""

    uid = models.CharField(max_length=60, unique=True)
    payload = models.JSONField(default=dict)
    updated_at = models.DateTimeField(auto_now=True)


class HostelOrder(models.Model):
    """⭐ Hostel Essentials 8-in-1 pack order (₹1799)."""

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        # ⭐ v84: the vendor starts the delivery -> the student gets the OTP
        ("out_for_delivery", "Out for delivery"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
    ]

    order_no = models.CharField(max_length=24, unique=True)

    # jis app-id se order hua (auto)
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="hostel_orders")
    orderer_uid = models.CharField(max_length=60, blank=True, default="")
    orderer_name = models.CharField(max_length=120, blank=True, default="")
    orderer_mobile = models.CharField(max_length=20, blank=True, default="")

    # who the order was placed for (manual)
    recipient_name = models.CharField(max_length=120)
    recipient_mobile = models.CharField(max_length=20)

    address = models.TextField(blank=True, default="Chandigarh University")

    payment_ref = models.CharField(max_length=120, blank=True, default="")
    customer_upi = models.CharField(max_length=120, blank=True, default="")
    txn_id = models.CharField(max_length=64, blank=True, default="")
    txn_last4 = models.CharField(max_length=4, blank=True, default="")
    paid = models.BooleanField(default=False)

    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default="pending")
    total = models.DecimalField(max_digits=8, decimal_places=2, default=1799)
    # ⭐ v60: ordered products — list of {"name": str, "mrp": float, "qty": int}
    items = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # ⭐ v80: delivery OTP — the student reads it out at the door and the
    # hostel vendor types it in. The order cannot be marked DELIVERED
    # without it.
    delivery_otp = models.CharField(max_length=4, blank=True, default="")
    otp_verified = models.BooleanField(default=False)
    delivered_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        import random

        if not self.delivery_otp:
            self.delivery_otp = str(random.randint(1000, 9999))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order_no} ({self.recipient_name})"


class DeviceToken(models.Model):
    """⭐ FCM push token per user (screen-off notifications)."""

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="device_tokens")
    token = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)


class LoginSession(models.Model):
    """⭐ v70: ONE phone per account.

    While a row exists for a user, no other device can log in with
    that UID — the second phone is told "This UID is logged in on some
    other device". The row is removed when the user taps Logout (or
    automatically after a long inactivity window, so nobody is locked
    out forever by a lost phone).
    """

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="login_session")
    device_id = models.CharField(max_length=64, blank=True, default="")
    token_key = models.CharField(max_length=64, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Login session"
        verbose_name_plural = "Login sessions"

    def __str__(self):
        return f"{self.user.username} @ {(self.device_id or 'unknown')[:12]}"

    def is_stale(self, hours=24 * 7):
        """Auto-release after a week of no activity (safety valve)."""
        from django.utils import timezone

        return (timezone.now() - self.last_seen).total_seconds() > hours * 3600


class OrderCounter(models.Model):
    """⭐ Sequential order-number counter (single row)."""
    value = models.IntegerField(default=0)


class Notice(models.Model):
    """⭐ Notice board — send from the admin panel, visible to everyone in the app."""
    title = models.CharField(max_length=200, blank=True, default="")
    message = models.TextField(blank=True, default="")
    image = models.ImageField(upload_to="notices/", blank=True, null=True)
    video = models.FileField(upload_to="notices/videos/", blank=True, null=True)
    # ⭐ Pinned posts (WhatsApp-style) — up to 15 across the whole feed.
    pinned_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class AppPoll(models.Model):
    """⭐ App-wide poll — created by the admin, students vote."""
    question = models.CharField(max_length=240)
    image = models.ImageField(upload_to="polls/", blank=True, null=True)
    video = models.FileField(upload_to="polls/videos/", blank=True, null=True)
    # ⭐ Pinned posts (WhatsApp-style) — up to 15 across the whole feed.
    pinned_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.question


class AppPollOption(models.Model):
    poll = models.ForeignKey(
        AppPoll, on_delete=models.CASCADE, related_name="options")
    text = models.CharField(max_length=160)
    image = models.ImageField(upload_to="polls/options/", blank=True, null=True)

    def __str__(self):
        return f"{self.poll_id}: {self.text}"


class AppPollVote(models.Model):
    poll = models.ForeignKey(
        AppPoll, on_delete=models.CASCADE, related_name="votes")
    option = models.ForeignKey(
        AppPollOption, on_delete=models.CASCADE, related_name="votes")
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="app_poll_votes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("poll", "user")

    def __str__(self):
        return f"{self.user.username} -> {self.option_id}"


class FeedReaction(models.Model):
    """⭐ Feed reaction — with any emoji (WhatsApp style). 1 user = 1 reaction
    per feed item; reacting again switches the emoji."""
    KIND_CHOICES = (("notice", "Notice"), ("poll", "Poll"))
    kind = models.CharField(max_length=10, choices=KIND_CHOICES)
    object_id = models.IntegerField()
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="feed_reactions")
    emoji = models.CharField(max_length=16)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("kind", "object_id", "user")
        indexes = [models.Index(fields=["kind", "object_id"])]

    def __str__(self):
        return f"{self.user.username} {self.emoji} {self.kind}#{self.object_id}"


class FeedComment(models.Model):
    """⭐ Feed comment — shown in the bottom sheet. Supports one level of
    replies (comment on a comment) via `parent`."""
    KIND_CHOICES = (("notice", "Notice"), ("poll", "Poll"))
    kind = models.CharField(max_length=10, choices=KIND_CHOICES)
    object_id = models.IntegerField()
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="feed_comments")
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, blank=True, null=True,
        related_name="replies")
    text = models.CharField(max_length=600)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
        indexes = [models.Index(fields=["kind", "object_id"])]

    def __str__(self):
        return f"{self.user.username}: {self.text[:40]}"


class FeedCommentReaction(models.Model):
    """⭐ Emoji reaction on a feed comment — 1 user = 1 reaction per comment;
    reacting again with the same emoji removes it (toggle)."""
    comment = models.ForeignKey(
        FeedComment, on_delete=models.CASCADE, related_name="reactions")
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="feed_comment_reactions")
    emoji = models.CharField(max_length=16)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("comment", "user")

    def __str__(self):
        return f"{self.user.username} {self.emoji} comment#{self.comment_id}"

class StoreSection(models.Model):
    """⭐ Custom store category created from the admin portal — shows on the
    CUnnect Store page alongside the built-in sections."""
    key = models.SlugField(max_length=30, unique=True)
    title = models.CharField(max_length=80)
    subtitle = models.CharField(max_length=200, blank=True, default="")
    icon = models.CharField(max_length=8, default="🛍")
    is_active = models.BooleanField(default=True)
    coming_soon = models.BooleanField(default=False)
    # ⭐ v85: when locked the hub tile / store card shows a lock and
    # does nothing on tap (no toast, no open). Admin toggles this.
    is_locked = models.BooleanField(default=False)
    order = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class HostelProduct(models.Model):
    """⭐ v60: individual Hostel Essentials product — fully managed from the
    admin portal (name, MRP, description, photos, on/off, ordering)."""
    name = models.CharField(max_length=120)
    mrp = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    description = models.TextField(blank=True, default="")
    emoji = models.CharField(max_length=8, blank=True, default="🛒")
    is_active = models.BooleanField(default=True)
    # ⭐ v61: 0 = unlimited (tracking off); >0 = live stock,
    # auto-unavailable at 0 — exactly like FoodItem.stock.
    stock = models.IntegerField(default=0)
    order = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


class HostelProductPhoto(models.Model):
    """⭐ v60: photo attached to a hostel product (multiple per product)."""
    product = models.ForeignKey(
        HostelProduct, on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField(upload_to="hostel_products/")
    created_at = models.DateTimeField(auto_now_add=True)


class DisabledAccount(models.Model):
    """⭐ Marks a student account disabled by the CUnnect team.
    The user's token is deleted on disable (forces logout) and login is
    blocked with a clear message."""
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="disabled_flag")
    reason = models.CharField(max_length=200, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"disabled: {self.user.username}"

class TrafficStat(models.Model):
    """⭐ Daily impressions counter (authenticated API hits)."""
    date = models.DateField(unique=True)
    impressions = models.BigIntegerField(default=0)

    def __str__(self):
        return f"{self.date}: {self.impressions}"


class DailyVisit(models.Model):
    """⭐ One row per user per day — powers unique-traffic stats."""
    date = models.DateField()
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="daily_visits")

    class Meta:
        unique_together = ("date", "user")
        indexes = [models.Index(fields=["date"])]

    def __str__(self):
        return f"{self.date}: {self.user.username}"


# =====================================================================
# ⭐ v109: CUNNECT MART — Blinkit-style grocery store (snacks, drinks,
# daily essentials) with Cash on Delivery + UPI (amount-locked QR).
# =====================================================================
class MartCategory(models.Model):
    """Mart aisle — Chips, Beverages, Instant Food, Stationery..."""
    name = models.CharField(max_length=60)
    emoji = models.CharField(max_length=8, default="🛒")
    order = models.IntegerField(default=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "Mart categories"

    def __str__(self):
        return f"{self.emoji} {self.name}"


class MartProduct(models.Model):
    """One grocery SKU. stock: -1 = UNLIMITED (tracking off),
    0 = SOLD OUT, >0 = live units left (auto-decremented on order)."""
    name = models.CharField(max_length=120)
    brand = models.CharField(max_length=60, blank=True, default="")
    category = models.ForeignKey(
        MartCategory, on_delete=models.CASCADE, related_name="products")
    unit = models.CharField(max_length=40, blank=True, default="")  # "90 g"
    price = models.DecimalField(max_digits=8, decimal_places=2)     # selling
    mrp = models.DecimalField(max_digits=8, decimal_places=2)       # struck-through
    emoji = models.CharField(max_length=8, blank=True, default="🛍")
    image = models.ImageField(upload_to="mart/", blank=True, null=True)
    stock = models.IntegerField(default=-1)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name} ({self.unit})" if self.unit else self.name


class MartConfig(models.Model):
    """Singleton (id=1) — store settings, editable from the admin panel."""
    upi_id = models.CharField(max_length=120, blank=True, default="")
    payee_name = models.CharField(max_length=60, default="CUnnect Mart")
    promise_text = models.CharField(
        max_length=60, default="Delivery in 10 minutes")
    delivery_fee = models.DecimalField(
        max_digits=6, decimal_places=2, default=10)
    free_above = models.DecimalField(
        max_digits=8, decimal_places=2, default=199)
    min_order = models.DecimalField(
        max_digits=8, decimal_places=2, default=49)
    is_open = models.BooleanField(default=True)
    closed_note = models.CharField(max_length=200, blank=True, default="")
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.id = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return "Mart settings"


class MartOrder(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("packing", "Packing"),
        ("out_for_delivery", "Out for delivery"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
    ]
    PAYMENT_CHOICES = [("cod", "Cash on Delivery"), ("upi", "UPI")]

    order_no = models.CharField(max_length=24, unique=True)
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="mart_orders")

    items = models.JSONField(default=list, blank=True)
    subtotal = models.DecimalField(max_digits=9, decimal_places=2, default=0)
    delivery_fee = models.DecimalField(
        max_digits=6, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=9, decimal_places=2, default=0)

    payment_mode = models.CharField(
        max_length=8, choices=PAYMENT_CHOICES, default="cod")
    # ⭐ UTR / transaction id pasted by the student after paying
    payment_ref = models.CharField(max_length=64, blank=True, default="")
    # ⭐ UPI: admin verifies the ref; COD: set on delivery
    paid = models.BooleanField(default=False)

    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="pending")
    address = models.TextField(blank=True, default="")
    phone = models.CharField(max_length=20, blank=True, default="")

    # ⭐ v80 pattern: the student reads this OTP out at the door — the
    # order cannot be marked DELIVERED without it (dedicated endpoint).
    delivery_otp = models.CharField(max_length=4, blank=True, default="")
    otp_verified = models.BooleanField(default=False)
    delivered_at = models.DateTimeField(null=True, blank=True)
    cancel_reason = models.CharField(max_length=200, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        import random as _random
        if not self.delivery_otp:
            self.delivery_otp = str(_random.randint(1000, 9999))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order_no} ({self.student.username})"
