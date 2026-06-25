import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import Database
from strategies import MarketStrategy, InnovationStrategy, ScalabilityStrategy, FeasibilityStrategy, RevenueStrategy, CompetitionStrategy

st.set_page_config(page_title="Startup AI Validator", layout="wide")
db = Database()

class AdvancedAI:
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
            return "⚠️ Suspicious: Perfect 120/120 detected"
        if max(scores) - min(scores) > 15:
            return "⚠️ Score gap too large. Validation seems biased"
        if scores_dict["Competition"] == 20 and scores_dict["Market Demand"] <= 5:
            return "⚠️ No market but no competition? Unrealistic"
        return "✅ Score pattern realistic"

    @staticmethod
    def analyze_description(description):
        desc_lower = description.lower()
        keywords = {
            "AI/Tech": ["ai", "ml", "algorithm", "automation", "data"],
            "E-commerce": ["shop", "buy", "sell", "marketplace"],
            "Education": ["learn", "course", "student", "teach"],
            "Health": ["health", "fitness", "doctor", "medical"]
        }
        detected = []
        for cat, words in keywords.items():
            if any(w in desc_lower for w in words):
                detected.append(cat)
        if detected:
            return f"🧠 NLP AI: Detected {', '.join(detected)} domain"
        return "🧠 NLP AI: Add domain keywords for better analysis"

# Sidebar
st.sidebar.title("🚀 Validate New Idea")
username = st.sidebar.text_input("Username")
email = st.sidebar.text_input("Email")
title = st.sidebar.text_input("Startup Name")
description = st.sidebar.text_area("Description")
category = st.sidebar.selectbox("Category", ["AI/Tech", "E-commerce", "Education", "Health", "Fintech", "Other"])

st.sidebar.markdown("### Answer Y/N Questions")
answers = {}
answers["problem"] = st.sidebar.radio("Solves real problem?", ["Y","N"])
answers["audience"] = st.sidebar.radio("Target audience?", ["Y","N"])
answers["unique"] = st.sidebar.radio("Is it unique?", ["Y","N"])
answers["features"] = st.sidebar.radio("Better features?", ["Y","N"])
answers["national"] = st.sidebar.radio("Scale nationally?", ["Y","N"])
answers["global"] = st.sidebar.radio("Scale globally?", ["Y","N"])
answers["technology"] = st.sidebar.radio("Tech feasible?", ["Y","N"])
answers["budget"] = st.sidebar.radio("Within budget?", ["Y","N"])
answers["revenue"] = st.sidebar.radio("Revenue model?", ["Y","N"])
answers["customers"] = st.sidebar.radio("Customers will pay?", ["Y","N"])
answers["competition"] = st.sidebar.selectbox("Competition Level", ["1-Very Few","2-Moderate","3-Many"])[0]

if st.sidebar.button("Validate & Save"):
    if username and title:
        strategies = [MarketStrategy(), InnovationStrategy(), ScalabilityStrategy(), FeasibilityStrategy(), RevenueStrategy(), CompetitionStrategy()]
        total = 0
        scores_dict = {}
        for s in strategies:
            sc = s.calculate(answers)
            scores_dict[s.get_name()] = sc
            total += sc

        percentage = round((total / 120) * 100, 2)
        status = "Excellent" if percentage >= 80 else "Good" if percentage >= 60 else "Average" if percentage >= 40 else "Needs Improvement"

        db.save_report(username, title, description, category, scores_dict, total, percentage, status)
        st.sidebar.success(f"✅ {title} saved!")
        st.rerun()
    else:
        st.sidebar.error("Enter username + startup name")

# Main Dashboard
st.title("📊 Startup AI Validation Dashboard")

df = pd.read_sql_query("SELECT * FROM reports ORDER BY id ASC", db.conn)

# User filter
if len(df) > 0:
    all_users = ['All Users'] + sorted(df['username'].unique().tolist())
    selected_user = st.selectbox("👤 View Analytics For:", all_users)

    if selected_user == 'All Users':
        df_filtered = df
    else:
        df_filtered = df[df['username'] == selected_user]
else:
    df_filtered = df
    selected_user = 'All Users'

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Validations", len(df_filtered))
col2.metric("Avg Score", f"{df_filtered['total_score'].mean():.1f}/120" if len(df_filtered) > 0 else "0")
col3.metric("Excellent Ideas", len(df_filtered[df_filtered['status'] == 'Excellent']))
col4.metric("AI Model", "Active")

tab1, tab2, tab3, tab4 = st.tabs(["📈 Analytics", "📋 All Reports", "🤖 AI Prediction", "🗑️ Admin Delete"])

with tab1:
    if len(df_filtered) > 0:
        col1, col2 = st.columns(2)

        # 1. BAR GRAPH - Score by Category for latest idea OR avg across ideas
        if len(df_filtered) == 1:
            # Single idea: show category scores as bar
            last = df_filtered.iloc[-1]
            categories = ['Market Demand','Innovation','Competition','Scalability','Feasibility','Revenue Potential']
            values = [last['market_demand'], last['innovation'], last['competition'], last['scalability'], last['feasibility'], last['revenue_potential']]
            bar_df = pd.DataFrame({'Category': categories, 'Score': values})
            fig_bar = px.bar(bar_df, x='Category', y='Score', title=f"Category Scores: {last['startup_name']}",
                           color='Score', color_continuous_scale='Blues', text='Score')
            fig_bar.update_layout(yaxis_range=[0,20])
            fig_bar.update_traces(textposition='outside')
        else:
            # Multiple ideas: show avg score per category
            avg_scores = df_filtered[['market_demand','innovation','competition','scalability','feasibility','revenue_potential']].mean()
            bar_df = pd.DataFrame({'Category': ['Market Demand','Innovation','Competition','Scalability','Feasibility','Revenue Potential'], 'Avg Score': avg_scores.values})
            fig_bar = px.bar(bar_df, x='Category', y='Avg Score', title=f"Avg Category Scores - {selected_user}",
                           color='Avg Score', color_continuous_scale='Viridis', text='Avg Score')
            fig_bar.update_layout(yaxis_range=[0,20])
            fig_bar.update_traces(textposition='outside')
        col1.plotly_chart(fig_bar, use_container_width=True)

        # 2. PIE CHART - Status breakdown
        status_counts = df_filtered['status'].value_counts().reset_index()
        status_counts.columns = ['Status', 'Count']
        fig_pie = px.pie(status_counts, names='Status', values='Count', title=f"Status Distribution - {selected_user}",
                        color_discrete_sequence=px.colors.qualitative.Set3)
        fig_pie.update_traces(textinfo='percent+label')
        col2.plotly_chart(fig_pie, use_container_width=True)

        # 3. Line chart - Score trend over time
        if len(df_filtered) > 1:
            fig_line = px.line(df_filtered, x='timestamp', y='percentage', markers=True,
                             title=f"Score Trend Over Time - {selected_user}")
            st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.info(f"No reports yet for {selected_user}")

with tab2:
    if len(df) > 0:
        user_filter = st.selectbox("Filter Reports:", ['All'] + sorted(df['username'].unique().tolist()), key='report_filter')
        if user_filter == 'All':
            st.dataframe(df, use_container_width=True)
        else:
            st.dataframe(df[df['username'] == user_filter], use_container_width=True)
    else:
        st.info("No reports yet")

    if st.button("📊 Export to Excel"):
        db.export_to_excel()
        st.success("Excel file created: startup_reports.xlsx")

with tab3:
    if len(df) > 0:
        if selected_user!= 'All Users':
            user_df = df[df['username'] == selected_user]
        else:
            user_df = df

        if len(user_df) > 0:
            options = [f"{row['id']}: {row['startup_name']} - {row['percentage']:.1f}%" for _, row in user_df.iterrows()]
            selected = st.selectbox("Select Startup:", options, index=len(options)-1, key='ai_select')

            selected_id = int(selected.split(":")[0])
            row = df[df['id'] == selected_id].iloc[0]

            st.subheader(f"AI Analysis: {row['startup_name']}")

            last_scores = {
                "Market Demand": row['market_demand'],
                "Innovation": row['innovation'],
                "Competition": row['competition'],
                "Scalability": row['scalability'],
                "Feasibility": row['feasibility'],
                "Revenue Potential": row['revenue_potential']
            }

            col1, col2 = st.columns(2)
            prob, risk = AdvancedAI.predict_risk(last_scores)
            col1.metric("AI Success Probability", f"{prob}%")
            col2.metric("Risk Level", risk)

            st.info(AdvancedAI.detect_anomaly(last_scores))
            st.success(AdvancedAI.analyze_description(row['description']))

            categories = ['Market Demand','Innovation','Competition','Scalability','Feasibility','Revenue Potential']
            values = [row['market_demand'], row['innovation'], row['competition'], row['scalability'], row['feasibility'], row['revenue_potential']]

            fig3 = go.Figure(data=go.Scatterpolar(r=values, theta=categories, fill='toself'))
            fig3.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,20])), title=f"Radar: {row['startup_name']}")
            st.plotly_chart(fig3, use_container_width=True)
    else:
        st.info("Validate 1 idea to activate AI")

with tab4:
    st.warning("⚠️ Admin Only: Delete reports permanently")
    if len(df) > 0:
        del_options = [f"ID {row['id']}: {row['startup_name']} by {row['username']}" for _, row in df.iterrows()]
        to_delete = st.selectbox("Select report to delete:", del_options)

        confirm = st.checkbox("I confirm I want to delete this report permanently")

        if st.button("🗑️ Delete This Report", type="primary", disabled=not confirm):
            del_id = int(to_delete.split(":")[0].replace("ID ", ""))
            startup_name = to_delete.split(": ")[1].split(" by ")[0]

            db.delete_report(del_id)
            st.toast(f"✅ Deleted: {startup_name}", icon="🗑️")
            st.success(f"Report ID {del_id} - '{startup_name}' deleted successfully!")
            st.balloons()
            st.rerun()
    else:
        st.info("No reports to delete")