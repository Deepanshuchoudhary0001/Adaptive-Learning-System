def recommend(avg_score):
    if avg_score < 40:
        return "🔴 Very Weak: Focus on basic concepts, watch beginner videos"
    elif avg_score < 60:
        return "🟠 Average: Practice more questions and revise notes"
    elif avg_score < 80:
        return "🟢 Good: Solve moderate level problems"
    else:
        return "🔵 Excellent: Try advanced problems and mock tests"