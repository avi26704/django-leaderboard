from django.shortcuts import render
from .models import Leaderboard, Game
import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import User

from .models import Game, Leaderboard

def get_leaderboard(request):

    game = None

    leaderboard_entries = []

    game_not_found = False

    game_id = request.GET.get('game_id')

    limit = request.GET.get('limit')

    if game_id:

        try:

            game = Game.objects.get(game_id=game_id)

            leaderboard_entries = Leaderboard.objects.filter(
                game=game
            ).select_related('user').order_by('-highest_score')

            # Apply limit if provided
            if limit and limit.isdigit():

                leaderboard_entries = leaderboard_entries[:int(limit)]

        except Game.DoesNotExist:

            game_not_found = True

    context = {
        "game": game,
        "leaderboard": leaderboard_entries,
        "game_not_found": game_not_found
    }

    return render(
        request,
        "leaderboard.html",
        context
    )

@csrf_exempt
def submit_scores(request):

    if request.method != "POST":

        return JsonResponse({
            "error": "Only POST method allowed"
        }, status=405)

    try:

        data = json.loads(request.body)

        game_id = data.get("game_id")
        scores = data.get("scores")

        if not game_id or not scores:

            return JsonResponse({
                "error": "game_id and scores are required"
            }, status=400)

        try:
            game = Game.objects.get(game_id=game_id)

        except Game.DoesNotExist:

            return JsonResponse({
                "error": "Game not found"
            }, status=404)

        response_data = []

        for entry in scores:

            user_id = entry.get("user_id")
            score = entry.get("score")

            try:
                user = User.objects.get(user_id=user_id)

            except User.DoesNotExist:
                continue

            leaderboard, created = Leaderboard.objects.get_or_create(
                user=user,
                game=game
            )

            leaderboard.latest_score = score

            if score > leaderboard.highest_score:
                leaderboard.highest_score = score

            leaderboard.save()

            response_data.append({
                "username": user.username,
                "latest_score": leaderboard.latest_score,
                "highest_score": leaderboard.highest_score
            })

        return JsonResponse({
            "message": "Scores updated successfully",
            "game": game.game_name,
            "updated_users": response_data
        })

    except Exception as e:

        return JsonResponse({
            "error": str(e)
        }, status=500)