from models import ScoringStrategy

class MarketStrategy(ScoringStrategy):
    def calculate(self, answers):
        score = 0
        if answers["problem"] == "Y":
            score += 10
        if answers["audience"] == "Y":
            score += 10
        return score

    def get_name(self):
        return "Market Demand"

class InnovationStrategy(ScoringStrategy):
    def calculate(self, answers):
        score = 0
        if answers["unique"] == "Y":
            score += 10
        if answers["features"] == "Y":
            score += 10
        return score

    def get_name(self):
        return "Innovation"

class ScalabilityStrategy(ScoringStrategy):
    def calculate(self, answers):
        score = 0
        if answers["national"] == "Y":
            score += 10
        if answers["global"] == "Y":
            score += 10
        return score

    def get_name(self):
        return "Scalability"

class FeasibilityStrategy(ScoringStrategy):
    def calculate(self, answers):
        score = 0
        if answers["technology"] == "Y":
            score += 10
        if answers["budget"] == "Y":
            score += 10
        return score

    def get_name(self):
        return "Feasibility"

class RevenueStrategy(ScoringStrategy):
    def calculate(self, answers):
        score = 0
        if answers["revenue"] == "Y":
            score += 10
        if answers["customers"] == "Y":
            score += 10
        return score

    def get_name(self):
        return "Revenue Potential"

class CompetitionStrategy(ScoringStrategy):
    def calculate(self, answers):
        level = answers["competition"]
        if level == "1":
            return 20
        elif level == "2":
            return 15
        else:
            return 10

    def get_name(self):
        return "Competition"