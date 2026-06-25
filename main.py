from models import User, Startup_idea
from strategies import (
    MarketStrategy, InnovationStrategy, ScalabilityStrategy,
    FeasibilityStrategy, RevenueStrategy, CompetitionStrategy
)
from database import Database

class Validator:
    def __init__(self):
        self.strategies = [
            MarketStrategy(), InnovationStrategy(), ScalabilityStrategy(),
            FeasibilityStrategy(), RevenueStrategy(), CompetitionStrategy()
        ]

    def validate(self, answers):
        total = 0
        scores = {}
        for strategy in self.strategies:
            s = strategy.calculate(answers)
            scores[strategy.get_name()] = s
            total += s
        return total, scores

class FeedbackGenerator:
    @staticmethod
    def generate(score):
        if score >= 100:
            return ["Excellent startup potential.", "Ready for MVP development."]
        elif score >= 80:
            return ["Good startup idea.", "Improve market research."]
        elif score >= 60:
            return ["Average startup.", "Increase uniqueness."]
        else:
            return ["Needs improvement.", "Refine business model."]

class AdvancedAI:
    # Weighted scoring based on startup research data
    WEIGHTS = {
        "Market Demand": 0.25,
        "Revenue Potential": 0.20,
        "Feasibility": 0.15,
        "Innovation": 0.15,
        "Scalability": 0.15,
        "Competition": 0.10
    }

    @staticmethod
    def predict_risk(scores_dict):
        max_score = 20
        weighted_sum = 0
        for category, weight in AdvancedAI.WEIGHTS.items():
            score = scores_dict[category]
            normalized = score / max_score
            weighted_sum += normalized * weight
        prob = round(weighted_sum * 100, 1)

        if prob >= 75:
            risk = "Low Risk - High Success Chance"
        elif prob >= 55:
            risk = "Medium Risk - Needs Work"
        else:
            risk = "High Risk - Revalidate Idea"
        return prob, risk

    @staticmethod
    def detect_anomaly(scores_dict):
        scores = list(scores_dict.values())
        if all(s == 20 for s in scores):
            return "⚠️ AI Alert: Perfect 120/120 detected. Real startups never score 100% on all factors."
        if max(scores) - min(scores) > 15:
            return "⚠️ AI Alert: Score gap too large. Validation seems biased."
        if scores_dict["Competition"] == 20 and scores_dict["Market Demand"] <= 5:
            return "⚠️ AI Alert: No market demand but no competition? This combo is rare."
        return "✅ AI Check: Score pattern realistic"

    @staticmethod
    def analyze_description(description):
        desc_lower = description.lower()
        keywords = {
            "AI/Tech": ["ai", "ml", "algorithm", "automation", "data", "app", "software"],
            "E-commerce": ["shop", "buy", "sell", "marketplace", "product", "order"],
            "Education": ["learn", "course", "student", "teach", "skill", "training"],
            "Health": ["health", "fitness", "doctor", "medical", "wellness", "diet"],
            "Fintech": ["payment", "wallet", "bank", "loan", "finance"]
        }
        detected = []
        for cat, words in keywords.items():
            if any(w in desc_lower for w in words):
                detected.append(cat)
        if detected:
            return f"🧠 NLP AI: Detected domain - {', '.join(detected)}. Focus validation on {detected[0]} risks."
        return "🧠 NLP AI: Domain unclear. Add keywords like 'AI', 'E-commerce' for better analysis."

def ask(question):
    while True:
        ans = input(question + " (Y/N): ").upper()
        if ans in ["Y", "N"]:
            return ans
        print("Invalid Input")

def ask_competition():
    while True:
        print("\nCompetition Level\n1. Very Few\n2. Moderate\n3. Many")
        ans = input("Choose option 1/2/3: ")
        if ans in ["1", "2", "3"]:
            return ans
        print("Invalid Input")

print("\n🚀 ADVANCED STARTUP AI VALIDATOR\n")
username = input("Username: ")
email = input("Email: ")
user = User(username, email)

title = input("Startup Name: ")
description = input("Description: ")
category = input("Category: ")
idea = Startup_idea(title, description, category)

answers = {}
answers["problem"] = ask("Does it solve a real-world problem?")
answers["audience"] = ask("Is there a target audience?")
answers["unique"] = ask("Is it unique?")
answers["features"] = ask("Does it offer better features?")
answers["national"] = ask("Can it scale nationally?")
answers["global"] = ask("Can it scale globally?")
answers["technology"] = ask("Technology feasible?")
answers["budget"] = ask("Can it be built within budget?")
answers["revenue"] = ask("Has a revenue model?")
answers["customers"] = ask("Will customers pay?")
answers["competition"] = ask_competition()

validator = Validator()
score, scores_dict = validator.validate(answers)
percentage = round((score / 120) * 100, 2)

status = "Excellent" if percentage >= 80 else "Good" if percentage >= 60 else "Average" if percentage >= 40 else "Needs Improvement"
feedback = FeedbackGenerator.generate(score)

print("\n========== AI VALIDATION REPORT ==========")
print(f"Startup: {title}")
print(f"Score: {score}/120 | Percentage: {percentage}% | Status: {status}")

print("\nScore Breakdown:")
for name, s in scores_dict.items():
    print(f"{name}: {s}/20")

print("\nFeedback:")
for item in feedback:
    print("-", item)

db = Database()
db.save_report(username, title, description, category, scores_dict, score, percentage, status)
print("\nReport saved to DB.")

# Advanced AI Section - works from 1st idea
print("\n" + "="*50)
print(AdvancedAI.analyze_description(description))
prob, risk = AdvancedAI.predict_risk(scores_dict)
print(f"🤖 AI Success Probability: {prob}%")
print(f"Risk Level: {risk}")
print(AdvancedAI.detect_anomaly(scores_dict))
print("="*50)

print("\nAll Your Previous Reports:")
db.view_reports(username)

export = input("\nExport all reports to Excel? (Y/N): ").upper()
if export == "Y":
    db.export_to_excel()