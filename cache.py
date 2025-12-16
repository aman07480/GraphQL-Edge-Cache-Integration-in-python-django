from graphene_django.views import GraphQLView
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

class EdgeCachedGraphQLView(GraphQLView):
    def dispatch(self, request, *args, **kwargs):
        response = super().dispatch(request, *args, **kwargs)

        # Edge cache headers
        response["Cache-Control"] = (
            "public, max-age=60, s-maxage=300, stale-while-revalidate=600"
        )

        return response
