from django.urls import path
from .views import EdgeCachedGraphQLView
from .schema import schema

urlpatterns = [
    path("graphql/", EdgeCachedGraphQLView.as_view(schema=schema)),
]
