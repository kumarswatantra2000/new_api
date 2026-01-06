from django.db import models

# Create your models here.

class Items(models.Model):
    name=models.CharField(max_length=100)
    quality=models.CharField(max_length=100)
    price = models.IntegerField()
    def __str__(self):
        return self.name
    
class order(models.Model):
    item=models.ForeignKey(Items,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    def __str__(self):
        return f"{self.quantity} of {self.item.name}"

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    def __str__(self):
        return self.name

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    contact_info = models.TextField()
    def __str__(self):
        return self.name

class Shipment(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    shipment_date = models.DateField()
    def __str__(self):
        return f"{self.quantity} of {self.item.name} shipped to {self.customer.name}"
    
class Inventory(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    stock_level = models.IntegerField()
    def __str__(self):
        return f"{self.item.name}: {self.stock_level} in stock"
    
class Review(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    def __str__(self):
        return f"Review of {self.item.name} by {self.customer.name}"
    
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    def __str__(self):
        return self.name
    
class ItemCategory(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.item.name} in {self.category.name}"
    
class Discount(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    percentage = models.FloatField()
    start_date = models.DateField()
    end_date = models.DateField()
    def __str__(self):
        return f"{self.percentage}% off on {self.item.name}"
    
class Wishlist(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.item.name} in {self.customer.name}'s wishlist"
    
class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    def __str__(self):
        return f"{self.quantity} of {self.item.name} in {self.customer.name}'s cart"
    
class Payment(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    amount = models.FloatField()
    payment_date = models.DateField()
    def __str__(self):
        return f"Payment of {self.amount} by {self.customer.name}"
    
class ShipmentTracking(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE)
    status = models.CharField(max_length=100)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"Shipment {self.shipment.id} is {self.status}"
    
class SupplierRating(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    def __str__(self):
        return f"Rating of {self.supplier.name}"
    
class CustomerSupportTicket(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=100)
    def __str__(self):
        return f"Ticket for {self.customer.name}: {self.subject}"

class ReturnRequest(models.Model):
    order = models.ForeignKey(order, on_delete=models.CASCADE)
    reason = models.TextField()
    status = models.CharField(max_length=100)
    def __str__(self):
        return f"Return request for order {self.order.id}"

class LoyaltyProgram(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    points = models.IntegerField()
    def __str__(self):
        return f"{self.customer.name} has {self.points} points"
    
class GiftCard(models.Model):
    code = models.CharField(max_length=100)
    balance = models.FloatField()
    def __str__(self):
        return f"Gift Card {self.code} with balance {self.balance}"
    
class Subscription(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    def __str__(self):
        return f"{self.customer.name} subscribed to {self.item.name}"

class Notification(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Notification for {self.customer.name}"

class AnalyticsRecord(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    views = models.IntegerField()
    purchases = models.IntegerField()
    def __str__(self):
        return f"Analytics for {self.item.name}"

class SupplierContact(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    contact_name = models.CharField(max_length=100)
    contact_email = models.EmailField()
    def __str__(self):
        return f"Contact {self.contact_name} for {self.supplier.name}"
    
class ItemImage(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    image_url = models.URLField()
    def __str__(self):
        return f"Image for {self.item.name}"
    
class ItemSpecification(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    specification = models.TextField()
    def __str__(self):
        return f"Specification for {self.item.name}"

class ShippingMethod(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    def __str__(self):
        return self.name

class ItemShippingMethod(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    shipping_method = models.ForeignKey(ShippingMethod, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.item.name} via {self.shipping_method.name}"

class TaxRate(models.Model):
    region = models.CharField(max_length=100)
    rate = models.FloatField()
    def __str__(self):
        return f"Tax rate for {self.region}: {self.rate}%"
    
class ItemTaxRate(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    tax_rate = models.ForeignKey(TaxRate, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.item.name} with tax rate {self.tax_rate.rate}%"


class FlashSale(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    discount_percentage = models.FloatField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    def __str__(self):
        return f"Flash Sale: {self.discount_percentage}% off on {self.item.name}"

class BundleDeal(models.Model):
    items = models.ManyToManyField(Items)
    bundle_price = models.FloatField()
    def __str__(self):
        item_names = ", ".join([item.name for item in self.items.all()])
        return f"Bundle Deal: {item_names} for {self.bundle_price}"

class PreOrder(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    expected_release_date = models.DateField()
    def __str__(self):
        return f"Pre-Order: {self.item.name} releasing on {self.expected_release_date}"

class BackOrder(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    def __str__(self):
        return f"Back Order: {self.quantity} of {self.item.name}"

class GiftWrapOption(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    wrap_type = models.CharField(max_length=100)
    additional_cost = models.FloatField()
    def __str__(self):
        return f"Gift Wrap: {self.wrap_type} for {self.item.name}"

class SocialMediaShare(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    platform = models.CharField(max_length=100)
    share_count = models.IntegerField()
    def __str__(self):
        return f"{self.share_count} shares of {self.item.name} on {self.platform}"

class AffiliateProgram(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    affiliate_name = models.CharField(max_length=100)
    commission_rate = models.FloatField()
    def __str__(self):
        return f"Affiliate: {self.affiliate_name} for {self.item.name}"

class EnvironmentalImpactRecord(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    carbon_footprint = models.FloatField()
    sustainability_rating = models.CharField(max_length=100)
    def __str__(self):
        return f"Environmental Impact for {self.item.name}"

class CustomizationOption(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    option_name = models.CharField(max_length=100)
    additional_cost = models.FloatField()
    def __str__(self):
        return f"Customization: {self.option_name} for {self.item.name}"

class DeliveryInstruction(models.Model):
    order = models.ForeignKey(order, on_delete=models.CASCADE)
    instruction = models.TextField()
    def __str__(self):
        return f"Delivery Instruction for order {self.order.id}"

class ItemBundle(models.Model):
    items = models.ManyToManyField(Items)
    bundle_name = models.CharField(max_length=100)
    def __str__(self):
        return f"Item Bundle: {self.bundle_name}"

class SeasonalPromotion(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    promotion_name = models.CharField(max_length=100)
    discount_percentage = models.FloatField()
    start_date = models.DateField()
    end_date = models.DateField()
    def __str__(self):
        return f"Seasonal Promotion: {self.promotion_name} for {self.item.name}"

class ItemWarranty(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    warranty_period_months = models.IntegerField()
    def __str__(self):
        return f"Warranty for {self.item.name}: {self.warranty_period_months} months"


