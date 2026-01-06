from rest_framework import serializers
from .models import *

# -------------------- BASIC --------------------

class ItemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Items
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = order
        fields = '__all__'


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'


# -------------------- INVENTORY / SHIPPING --------------------

class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = '__all__'


class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = '__all__'


class ShipmentTrackingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShipmentTracking
        fields = '__all__'


class ShippingMethodSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingMethod
        fields = '__all__'


class ItemShippingMethodSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemShippingMethod
        fields = '__all__'


# -------------------- USER INTERACTION --------------------

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class WishlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wishlist
        fields = '__all__'


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'


class CustomerSupportTicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerSupportTicket
        fields = '__all__'


# -------------------- CATEGORY / TAX / DISCOUNT --------------------

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ItemCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemCategory
        fields = '__all__'


class DiscountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discount
        fields = '__all__'


class TaxRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxRate
        fields = '__all__'


class ItemTaxRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemTaxRate
        fields = '__all__'


# -------------------- PAYMENT / RETURNS --------------------

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'


class ReturnRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReturnRequest
        fields = '__all__'


class LoyaltyProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoyaltyProgram
        fields = '__all__'


class GiftCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = GiftCard
        fields = '__all__'


# -------------------- SALES / MARKETING --------------------

class FlashSaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlashSale
        fields = '__all__'


class SeasonalPromotionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SeasonalPromotion
        fields = '__all__'


class AffiliateProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = AffiliateProgram
        fields = '__all__'


# -------------------- ANALYTICS / MEDIA --------------------

class AnalyticsRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalyticsRecord
        fields = '__all__'


class ItemImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemImage
        fields = '__all__'


class ItemSpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemSpecification
        fields = '__all__'


# -------------------- ADVANCED FEATURES --------------------

class BundleDealSerializer(serializers.ModelSerializer):
    class Meta:
        model = BundleDeal
        fields = '__all__'


class ItemBundleSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemBundle
        fields = '__all__'


class SubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subscription
        fields = '__all__'


class PreOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreOrder
        fields = '__all__'


class BackOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = BackOrder
        fields = '__all__'


class GiftWrapOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GiftWrapOption
        fields = '__all__'


class SocialMediaShareSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialMediaShare
        fields = '__all__'


class EnvironmentalImpactRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnvironmentalImpactRecord
        fields = '__all__'


class CustomizationOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomizationOption
        fields = '__all__'


class DeliveryInstructionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryInstruction
        fields = '__all__'


class ItemWarrantySerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemWarranty
        fields = '__all__'
