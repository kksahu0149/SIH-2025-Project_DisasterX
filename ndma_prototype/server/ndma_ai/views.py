from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from ndma_trainings.models import Training
from django.db.models import Count
import pandas as pd

# Simple heuristic: score = w1*risk_index + w2*(1 - normalized_coverage)
# We'll use a sample built-in risk dictionary. In real project replace with real index.

RISK_INDEX = {
    # example risk index 0-1 for some states (you must extend for all)
    "assam": 0.9,
    "bihar": 0.8,
    "uttar pradesh": 0.7,
    "kerala": 0.4,
    "maharashtra": 0.6,
}

@api_view(["GET"])
@permission_classes([IsAuthenticatedOrReadOnly])
def priority_scores(request):
    # count trainings per state
    counts = Training.objects.values("state").annotate(cnt=Count("id"))
    df = pd.DataFrame(list(counts))
    if df.empty:
        return Response({"scores": []})
    # normalize coverage (higher trainings -> lower priority)
    df["state_norm"] = df["cnt"] / df["cnt"].max()
    def get_risk(s):
        key = s.lower().strip()
        return RISK_INDEX.get(key, 0.5)
    df["risk"] = df["state"].apply(get_risk)
    w1, w2 = 0.7, 0.3
    df["priority_score"] = (w1 * df["risk"]) + (w2 * (1 - df["state_norm"]))
    df = df.sort_values("priority_score", ascending=False)
    out = df[["state", "cnt", "risk", "priority_score"]].to_dict(orient="records")
    return Response({"scores": out})
