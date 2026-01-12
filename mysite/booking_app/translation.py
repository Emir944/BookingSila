from .models import Hotel, Room, Country,City,Review,Service
from modeltranslation.translator import TranslationOptions,register

@register(Hotel)
class ProductTranslationOptions(TranslationOptions):
    fields = ('hotel_name',)

@register(Room)
class ProductTranslationOptions(TranslationOptions):
    fields = ('description',)

@register(Country)
class ProductTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class ProductTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Review)
class ProductTranslationOptions(TranslationOptions):
    fields = ('comment',)

@register(Service)
class ProductTranslationOptions(TranslationOptions):
    fields = ('service_name',)