from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from .models import Post, Comment, Like
from .serializers import PostListSerializer, PostCreateSerializer, CommentSerializer
from .pagination import PostPagination


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    pagination_class = PostPagination

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return PostListSerializer
        return PostCreateSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        username = self.request.headers.get('X-Username') or self.request.query_params.get('username')
        context['username'] = username
        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        created_gt = self.request.query_params.get('created__gt')
        if created_gt:
            queryset = queryset.filter(created_datetime__gt=created_gt)
        return queryset

    def perform_create(self, serializer):
        username = self.request.headers.get('X-Username') or self.request.query_params.get('username')
        if not username:
            raise Exception("Username é obrigatório (header X-Username ou ?username=)")
        serializer.save(author_username=username)

    def perform_update(self, serializer):
        username = self.request.headers.get('X-Username') or self.request.query_params.get('username')
        if username != serializer.instance.author_username:
            raise PermissionDenied("Você só pode editar seu próprio post")
        serializer.save()

    def perform_destroy(self, instance):
        username = self.request.headers.get('X-Username') or self.request.query_params.get('username')
        if username != instance.author_username:
            raise PermissionDenied("Você só pode excluir seu próprio post")
        instance.delete()

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        username = request.headers.get('X-Username') or request.query_params.get('username')
        if not username:
            return Response({"error": "Username é obrigatório"}, status=status.HTTP_400_BAD_REQUEST)
        
        post = self.get_object()
        like, created = Like.objects.get_or_create(post=post, user_username=username)
        
        if not created:
            like.delete()
            post.likes_count = post.likes.count()
            post.save(update_fields=['likes_count'])
            return Response({"status": "unliked", "likes_count": post.likes_count})
        
        post.likes_count = post.likes.count()
        post.save(update_fields=['likes_count'])
        return Response({"status": "liked", "likes_count": post.likes_count})

    @action(detail=True, methods=['post'])
    def comment(self, request, pk=None):
        username = request.headers.get('X-Username') or request.query_params.get('username')
        if not username:
            return Response({"error": "Username é obrigatório"}, status=status.HTTP_400_BAD_REQUEST)
        
        post = self.get_object()
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(post=post, author_username=username)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer

    def get_queryset(self):
        post_id = self.kwargs.get('post_pk')
        return Comment.objects.filter(post_id=post_id)

    def perform_create(self, serializer):
        post_id = self.kwargs.get('post_pk')
        post = get_object_or_404(Post, id=post_id)
        username = self.request.headers.get('X-Username') or self.request.query_params.get('username')
        serializer.save(post=post, author_username=username)