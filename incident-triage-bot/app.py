import streamlit as st
from triage import analyze_ticket

# Page config
st.set_page_config(
    page_title="Incident Triage Bot",
    page_icon="🚨",
    layout="centered"
)

# Header
st.title("🚨 AI Incident Triage Bot")
st.markdown("Paste a support ticket below and let AI classify, prioritize, and recommend resolution steps.")
st.divider()

# Sample tickets for quick testing
with st.expander("💡 Try a sample ticket"):
    samples = {
        "Storage Issue": "Customer reports that their HPE 3PAR storage array is showing degraded volume status. Two drives have failed in the same RAID group within 24 hours. IO performance has dropped by 60% and the production database is at risk.",
        "Network Issue": "Users in the Mumbai office are unable to access internal applications since 9AM. Ping to gateway is timing out. VPN connections are dropping every few minutes. Affects 200+ users.",
        "Cloud Issue": "Our Vertex AI endpoint is returning 503 errors intermittently. Model was deployed yesterday and was working fine. Error rate is around 40% of requests. Production ML pipeline is affected."
    }
    selected = st.selectbox("Pick a sample:", list(samples.keys()))
    if st.button("Load Sample"):
        st.session_state.ticket_input = samples[selected]

# Ticket input
ticket = st.text_area(
    "📋 Paste your incident ticket here:",
    height=200,
    key="ticket_input",
    placeholder="Describe the incident in detail..."
)

# Analyze button
if st.button("🔍 Analyze Ticket", type="primary", use_container_width=True):
    if not ticket.strip():
        st.warning("Please enter a ticket description first.")
    else:
        with st.spinner("AI is analyzing your ticket..."):
            try:
                result = analyze_ticket(ticket)

                st.divider()
                st.subheader("📊 Triage Results")

                # Priority color mapping
                priority_colors = {
                    "P1 - Critical": "🔴",
                    "P2 - High": "🟠",
                    "P3 - Medium": "🟡",
                    "P4 - Low": "🟢"
                }

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Category", result.get("category", "N/A"))
                with col2:
                    priority = result.get("priority", "N/A")
                    emoji = priority_colors.get(priority, "⚪")
                    st.metric("Priority", f"{emoji} {priority}")

                st.divider()

                st.markdown("**🔍 Likely Root Cause**")
                st.info(result.get("root_cause", "N/A"))

                st.markdown("**🛠️ Recommended Resolution Steps**")
                steps = result.get("resolution_steps", [])
                for i, step in enumerate(steps, 1):
                    st.markdown(f"{i}. {step}")

                st.divider()

                escalate = result.get("escalate", "No")
                if escalate == "Yes":
                    st.error(f"⚠️ **Escalation Recommended:** {result.get('escalation_reason', 'N/A')}")
                else:
                    st.success("✅ No escalation required.")

            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")