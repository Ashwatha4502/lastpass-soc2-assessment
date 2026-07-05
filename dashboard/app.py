import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="LastPass SOC 2 Assessment",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 LastPass — SOC 2 Readiness Gap Assessment")
st.caption("2022 Security Incidents | AICPA Trust Services Criteria | 30M Customers Affected")

# Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Customers Affected", "30M", delta="Globally")
col2.metric("Attack Window", "79 Days", delta="Undetected")
col3.metric("ICO Fine", "£1.2M", delta="November 2025")
col4.metric("Class Action", "$24.5M", delta="December 2025")

st.divider()

# Load risk register
@st.cache_data
def load_risks():
    return pd.read_csv('/home/kali/lastpass-soc2-assessment/data/soc2_risk_register.csv')

df = load_risks()

col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("📊 SOC 2 TSC Maturity Scores")
    tsc_data = pd.DataFrame([
        {'Criteria': 'CC1 Control Env', 'Score': 1.5, 'Rating': 'High'},
        {'Criteria': 'CC2 Communication', 'Score': 1.0, 'Rating': 'Critical'},
        {'Criteria': 'CC3 Risk Assessment', 'Score': 1.0, 'Rating': 'Critical'},
        {'Criteria': 'CC6 Access Controls', 'Score': 1.0, 'Rating': 'Critical'},
        {'Criteria': 'CC7 System Ops', 'Score': 0.5, 'Rating': 'Critical'},
        {'Criteria': 'CC8 Change Mgmt', 'Score': 2.0, 'Rating': 'High'},
        {'Criteria': 'CC9 Risk Mitigation', 'Score': 1.0, 'Rating': 'Critical'},
        {'Criteria': 'A1 Availability', 'Score': 2.0, 'Rating': 'High'},
        {'Criteria': 'C1 Confidentiality', 'Score': 1.0, 'Rating': 'Critical'},
        {'Criteria': 'PI1 Proc Integrity', 'Score': 2.0, 'Rating': 'High'},
    ])
    fig = px.bar(tsc_data, x='Criteria', y='Score',
                 color='Rating',
                 color_discrete_map={'Critical': '#e74c3c', 'High': '#f39c12'},
                 range_y=[0, 5],
                 title='SOC 2 TSC Maturity (out of 5)')
    fig.add_hline(y=3, line_dash="dash", line_color="green",
                  annotation_text="Target Maturity")
    fig.add_hline(y=1.3, line_dash="dot", line_color="red",
                  annotation_text="Current Overall: 1.3")
    fig.update_layout(height=380, paper_bgcolor='rgba(0,0,0,0)',
                      plot_bgcolor='rgba(0,0,0,0)', xaxis_tickangle=-45)
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("🎯 Risk Priority")
    priority_counts = df['Priority'].value_counts().reset_index()
    priority_counts.columns = ['Priority', 'Count']
    fig2 = px.pie(priority_counts, values='Count', names='Priority',
                  color='Priority',
                  color_discrete_map={
                      'Critical': '#e74c3c',
                      'High': '#f39c12',
                      'Medium': '#3498db'
                  }, hole=0.4)
    fig2.update_layout(height=380, paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Breach Timeline
st.subheader("📅 Breach Timeline — 79-Day Attack Window")
timeline = pd.DataFrame([
    {'Date': 'Aug 8', 'Event': 'Developer laptop compromised', 'Severity': 4, 'Phase': 'Incident 1'},
    {'Date': 'Aug 12', 'Event': 'Incident 1 detected', 'Severity': 3, 'Phase': 'Incident 1'},
    {'Date': 'Aug 12', 'Event': 'DevOps PC compromised via Plex CVE', 'Severity': 5, 'Phase': 'Incident 2'},
    {'Date': 'Aug 20', 'Event': 'Vault keys extracted', 'Severity': 5, 'Phase': 'Incident 2'},
    {'Date': 'Aug 25', 'Event': 'LastPass declares Incident 1 contained', 'Severity': 2, 'Phase': 'Response'},
    {'Date': 'Sep 8-22', 'Event': 'AWS S3 backup access', 'Severity': 5, 'Phase': 'Incident 2'},
    {'Date': 'Sep 15', 'Event': 'LastPass says no customer data accessed', 'Severity': 2, 'Phase': 'Response'},
    {'Date': 'Oct 15', 'Event': 'GuardDuty alert fires (missed 18 days)', 'Severity': 5, 'Phase': 'Incident 2'},
    {'Date': 'Oct 26', 'Event': 'Attack window ends', 'Severity': 4, 'Phase': 'Incident 2'},
    {'Date': 'Nov 2', 'Event': 'SOC finally receives GuardDuty alerts', 'Severity': 4, 'Phase': 'Response'},
    {'Date': 'Nov 30', 'Event': 'LastPass discloses Incident 2', 'Severity': 3, 'Phase': 'Disclosure'},
])
fig3 = px.scatter(timeline, x='Date', y='Severity', color='Phase',
                  text='Event', size='Severity', size_max=20,
                  title='79-Day Attack Timeline (August–November 2022)')
fig3.update_traces(textposition='top center')
fig3.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)',
                   plot_bgcolor='rgba(0,0,0,0)')
st.plotly_chart(fig3, use_container_width=True)

st.divider()

# Risk Register
st.subheader("📋 Risk Register — SOC 2 TSC Mapping")
priority_filter = st.multiselect("Filter by Priority",
    options=['Critical', 'High', 'Medium'],
    default=['Critical', 'High'])
filtered = df[df['Priority'].isin(priority_filter)]
st.dataframe(
    filtered[['Risk_ID', 'TSC_Category', 'Threat', 'Likelihood',
              'Impact', 'Risk_Score', 'SOC2_Criteria', 'Priority',
              'Recommended_Control']],
    use_container_width=True, hide_index=True
)

st.divider()

# Financial Impact
st.subheader("💰 Financial Impact")
financial = pd.DataFrame([
    {'Category': 'ICO Fine (UK)', 'Amount_USD': 1600000},
    {'Category': 'Class Action Settlement', 'Amount_USD': 24500000},
    {'Category': 'Estimated Remediation', 'Amount_USD': 15000000},
    {'Category': 'Reputational Loss (est)', 'Amount_USD': 75000000},
])
fig4 = px.bar(financial, x='Category', y='Amount_USD',
              color='Category',
              title='Estimated Financial Impact ($USD)',
              labels={'Amount_USD': 'Amount (USD)'})
fig4.update_layout(height=300, paper_bgcolor='rgba(0,0,0,0)',
                   plot_bgcolor='rgba(0,0,0,0)', showlegend=False)
st.plotly_chart(fig4, use_container_width=True)

st.divider()
st.caption("Assessment by Ashwatha Narayan | AICPA SOC 2 TSC | NIST SP 800-30 | May 2026 | github.com/Ashwatha4502")
# control heatmap
# fix filter
