from rest_framework import serializers
from .models import Post, Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author_username', 'content', 'created_datetime']

class PostListSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    is_owner = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id',
            'title',
            'content',
            'author_username',
            'created_datetime',
            'likes_count',
            'comments',
            'is_owner'
        ]

    def get_is_owner(self, obj):
        request_username = self.context.get('username')
        return request_username == obj.author_username if request_username else False

class PostCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['title', 'content']