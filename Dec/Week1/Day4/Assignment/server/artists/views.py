
from django.shortcuts import render
from django.db.models import Q

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination

from .models import Artist
from .serializers import ArtistSerializer


@api_view(['GET', 'POST'])
def artist_list(request):

   
    if request.method == 'POST':

        serializer = ArtistSerializer(
            data=request.data,
            many=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    artists = Artist.objects.all()

   
    search = request.GET.get('search')

    if search:
        artists = artists.filter(
            Q(artist_name__icontains=search) |
            Q(email__icontains=search) |
            Q(category__icontains=search)
        )

   
    category = request.GET.get('category')

    if category:
        artists = artists.filter(
            category__iexact=category
        )

   
    availability = request.GET.get('is_available')

    if availability is not None:
        if availability.lower() == 'true':
            artists = artists.filter(is_available=True)

        elif availability.lower() == 'false':
            artists = artists.filter(is_available=False)

   
    min_rate = request.GET.get('min_rate')
    max_rate = request.GET.get('max_rate')

    if min_rate:
        artists = artists.filter(
            hourly_rate__gte=min_rate
        )

    if max_rate:
        artists = artists.filter(
            hourly_rate__lte=max_rate
        )

    
    sort_by = request.GET.get('sort_by')
    order = request.GET.get('order', 'asc')

    allowed_fields = [
        'artist_name',
        'hourly_rate',
        'experience',
        'rating'
    ]

    if sort_by in allowed_fields:

        if order.lower() == 'desc':
            sort_by = '-' + sort_by

        artists = artists.order_by(sort_by)

  
    paginator = PageNumberPagination()

    paginator.page_size = 10

    page_size = request.GET.get('page_size')

    if page_size:
        paginator.page_size = int(page_size)

    result_page = paginator.paginate_queryset(
        artists,
        request
    )

    serializer = ArtistSerializer(
        result_page,
        many=True
    )

    return paginator.get_paginated_response(serializer.data)

