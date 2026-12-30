from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Artist
from .serializers import ArtistSerializer


# CREATE ARTIST API

@api_view(['POST'])
def create_artist(request):

    serializer = ArtistSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response({
            "success": True,
            "message": "Artist created successfully",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response({
        "success": False,
        "message": "Validation failed",
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# GET ARTIST API

@api_view(['GET'])
def artist_list(request):

    artists = Artist.objects.all()

    serializer = ArtistSerializer(artists, many=True)

    return Response({
        "success": True,
        "message": "Artist list fetched successfully",
        "data": serializer.data
    }, status=status.HTTP_200_OK)


# EDIT ARTIST API

@api_view(['PUT'])
def edit_artist(request, id):

    try:
        artist = Artist.objects.get(id=id)

    except Artist.DoesNotExist:

        return Response({
            "success": False,
            "message": "Artist not found",
            "data": None
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = ArtistSerializer(
        artist,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            "success": True,
            "message": "Artist updated successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    return Response({
        "success": False,
        "message": "Validation failed",
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# DELETE ARTIST API

@api_view(['DELETE'])
def delete_artist(request, id):

    try:
        artist = Artist.objects.get(id=id)

        artist.delete()

        return Response({
            "success": True,
            "message": "Artist deleted successfully",
            "data": None
        }, status=status.HTTP_200_OK)

    except Artist.DoesNotExist:

        return Response({
            "success": False,
            "message": "Artist not found",
            "data": None
        }, status=status.HTTP_404_NOT_FOUND)