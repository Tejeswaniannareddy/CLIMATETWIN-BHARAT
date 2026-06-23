class RecommendationEngine:
    def __init__(self):
        pass

    def flood_recommendations(self, score: float) -> list[str]:
        if score >= 75:
            return [
                "Evacuate low-lying areas immediately.",
                "Activate disaster response teams.",
                "Monitor river levels continuously."
            ]

        if score >= 50:
            return [
                "Prepare emergency kits.",
                "Inspect drainage systems.",
                "Monitor weather alerts."
            ]

        return [
            "Maintain routine monitoring.",
            "Review local flood preparedness plans."
        ]

    def drought_recommendations(self, score: float) -> list[str]:
        if score >= 75:
            return [
                "Implement water rationing.",
                "Prioritize drinking water supplies.",
                "Promote drought-resistant crops."
            ]

        if score >= 50:
            return [
                "Reduce non-essential water usage.",
                "Increase groundwater monitoring."
            ]

        return [
            "Continue sustainable water practices."
        ]

    def heatwave_recommendations(self, score: float) -> list[str]:
        if score >= 75:
            return [
                "Issue public heat alerts.",
                "Open cooling centers.",
                "Avoid outdoor activity during peak hours."
            ]

        if score >= 50:
            return [
                "Increase hydration awareness.",
                "Monitor vulnerable populations."
            ]

        return [
            "Maintain normal precautions."
        ]

    def aqi_recommendations(self, score: float) -> list[str]:
        if score >= 75:
            return [
                "Limit outdoor exposure.",
                "Use N95 masks outdoors.",
                "Restrict pollution-generating activities."
            ]

        if score >= 50:
            return [
                "Monitor AQI updates regularly.",
                "Reduce outdoor exercise."
            ]

        return [
            "Air quality is acceptable."
        ]