from django.urls import path
from .views import get_leaderboard, submit_scores

urlpatterns = [
    path('enter-leaderboard/', submit_scores),
    path('get-game-leaderboard/', get_leaderboard,name='leaderboard'),
]