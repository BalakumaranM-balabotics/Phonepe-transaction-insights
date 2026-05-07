import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px

st.set_page_config(page_title="PhonePe Dashboard", layout="wide")

# ---------------- DB ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bala2003",
    database="phonepe"
)

# ---------------- Title ----------------
st.title("📱 PhonePe Analytics Dashboard")
import time

placeholder = st.empty()

with placeholder.container():
    st.image("C:\\Users\\LENOVO\\Documents\\streamlite\\env\\Scripts\\phonepe image.jpg", width=250)
    st.markdown("## Loading Dashboard...")
    st.spinner("Please wait")
    time.sleep(1)

placeholder.empty()

#  Sidebar 
st.sidebar.header("Insights navigator")

page = st.sidebar.selectbox(
    "Choose Section",
    ["Aggregate Transactions", "Aggregate Insurance", "Map transaction","Map Insurance", "Top Transactions"]
)

# KPI Cards
st.subheader("Key Performance Indicators")
col1,col2,col3 = st.columns(3)

q1 = "SELECT ROUND(SUM(Transaction_amount)/10000000,2) AS amt FROM agg_trans"
q2 = "SELECT SUM(Transaction_count) AS cnt FROM agg_trans"
q3 = "SELECT COUNT(DISTINCT State) AS states FROM agg_trans"

df1 = pd.read_sql(q1, conn)
df2 = pd.read_sql(q2, conn)
df3 = pd.read_sql(q3, conn)

col1.metric("Total Amount Cr", df1["amt"][0])
col2.metric("Transactions", int(df2["cnt"][0]))
col3.metric("States", df3["states"][0])

# Transactions
if page == "Aggregate Transactions":
    st.markdown("---")

    st.subheader("Quarterly Transaction Growth")

    query = '''
    SELECT CONCAT(Year,"-Q",Quarter) AS Period,
    SUM(Transaction_amount) AS Total_Amount
    FROM agg_trans
    GROUP BY Year, Quarter
    ORDER BY Year, Quarter
    '''
    with st.spinner("Loading data..."):
        df = pd.read_sql(query, conn)

        fig = px.line(df, x="Period", y="Total_Amount", markers=True)

        st.plotly_chart(fig, use_container_width=True, key="t1")

        st.subheader("Top States")

        query2 = '''
        SELECT State,
        SUM(Transaction_amount) AS Total_Amount
        FROM agg_trans
        GROUP BY State
        ORDER BY Total_Amount DESC
        LIMIT 10
        '''

        df2 = pd.read_sql(query2, conn)

        fig2 = px.bar(df2, x="State", y="Total_Amount", color="State")

        st.plotly_chart(fig2, use_container_width=True, key="t2")
        st.subheader("Lowest Transaction States")

        query3 = '''
        SELECT State,
        SUM(Transaction_amount) AS Total_Amount
        FROM agg_trans
        GROUP BY State
        ORDER BY Total_Amount ASC
        LIMIT 10
        '''

        df3 = pd.read_sql(query3, conn)

        fig3 = px.bar(
            df3,
            x="State",
            y="Total_Amount",
            color="State",
            title="Lowest Transaction States"
        )

        st.plotly_chart(fig3, use_container_width=True, key="t3")
        st.subheader("Transaction Type Trend")

        query4 = '''
        SELECT Transaction_type, Year,
        SUM(Transaction_amount) AS Total_Amount
        FROM agg_trans
        GROUP BY Transaction_type, Year
        ORDER BY Year
        '''

        df4 = pd.read_sql(query4, conn)

        fig4 = px.line(
            df4,
            x="Year",
            y="Total_Amount",
            color="Transaction_type",
            markers=True
        )

        st.plotly_chart(fig4, use_container_width=True, key="t4")
        st.subheader("State and Quarter Combined Transactions")

        query5 = '''
        SELECT State,
        Quarter,
        SUM(Transaction_amount) AS Total_Amount
        FROM agg_trans
        GROUP BY State, Quarter
        ORDER BY Total_Amount DESC
        LIMIT 20
        '''

        df5 = pd.read_sql(query5, conn)

        fig5 = px.bar(
        df5,
        x="State",
        y="Total_Amount",
        color="Quarter",
        barmode="group"
        )

        st.plotly_chart(fig5, use_container_width=True, key="at5")
#  Insurance
elif page == "Aggregate Insurance":
    st.markdown("---")

    st.subheader("Insurance Growth")

    query = '''
    SELECT CONCAT(Year,"-Q",Quarter) AS Period,
    SUM(insurance_amount) AS Total_Amount
    FROM agg_insurance
    GROUP BY Year, Quarter
    ORDER BY Year, Quarter
    '''
    with st.spinner("Loading data..."):
        df = pd.read_sql(query, conn)

        fig = px.line(df, x="Period", y="Total_Amount", markers=True)

        st.plotly_chart(fig, use_container_width=True, key="i1")
        st.subheader("Highest Insurance Count States")

        query2 = '''
        SELECT State,
        SUM(insurance_count) AS Total_Count
        FROM agg_insurance
        GROUP BY State
        ORDER BY Total_Count DESC
        LIMIT 10
        '''

        df2 = pd.read_sql(query2, conn)

        fig2 = px.bar(
            df2,
            x="State",
            y="Total_Count",
            color="State"
        )

        st.plotly_chart(fig2, use_container_width=True, key="i2")


        st.subheader("Lowest Insurance Count States")

        query3 = '''
        SELECT State,
        SUM(insurance_count) AS Total_Count
        FROM agg_insurance
        GROUP BY State
        ORDER BY Total_Count ASC
        LIMIT 10
        '''

        df3 = pd.read_sql(query3, conn)

        fig3 = px.bar(
            df3,
            x="State",
            y="Total_Count",
            color="State"
        )

        st.plotly_chart(fig3, use_container_width=True, key="i3")


        st.subheader("Top States by Insurance Amount")

        query4 = '''
        SELECT State,
        SUM(insurance_amount) AS Total_Amount
        FROM agg_insurance
        GROUP BY State
        ORDER BY Total_Amount DESC
        LIMIT 10
        '''

        df4 = pd.read_sql(query4, conn)

        fig4 = px.bar(
            df4,
            x="State",
            y="Total_Amount",
            color="State"
        )

        st.plotly_chart(fig4, use_container_width=True, key="i4")
        st.subheader("State and Quarter Insurance Amount")

        query5 = '''
        SELECT State, Quarter,
        SUM(insurance_amount) AS Total_Amount
        FROM agg_insurance
        GROUP BY State, Quarter
        ORDER BY Total_Amount DESC
        LIMIT 20
        '''

        df5 = pd.read_sql(query5, conn)

        fig5 = px.bar(
        df5,
        x="State",
        y="Total_Amount",
        color="Quarter",
        barmode="group"
        )

        st.plotly_chart(fig5, use_container_width=True, key="ai5")
# Regional
elif page == "Map transaction":
    st.markdown("---")

    st.subheader("Top Regions by Transaction")

    query = '''
    SELECT Region,
    SUM(Transaction_amount) AS Total_Amount
    FROM map_trans
    GROUP BY Region
    ORDER BY Total_Amount DESC
    LIMIT 10
    '''
    with st.spinner("Loading data..."):
        df = pd.read_sql(query, conn)

        fig = px.bar(df, x="Region", y="Total_Amount", color="Region")

        st.plotly_chart(fig, use_container_width=True, key="r1")
        st.subheader("Lowest Regions by Transaction")

        query2 = '''
        SELECT Region,
        SUM(Transaction_amount) AS Total_Amount
        FROM map_trans
        GROUP BY Region
        ORDER BY Total_Amount ASC
        LIMIT 10
        '''

        df2 = pd.read_sql(query2, conn)

        fig2 = px.bar(
            df2,
            x="Region",
            y="Total_Amount",
            color="Region"
        )

        st.plotly_chart(fig2, use_container_width=True, key="r2")


        st.subheader("Top State + Region Activity")

        query3 = '''
        SELECT State, Region,
        SUM(Transaction_amount) AS Total_Amount
        FROM map_trans
        GROUP BY State, Region
        ORDER BY Total_Amount DESC
        LIMIT 10
        '''

        df3 = pd.read_sql(query3, conn)

        fig3 = px.bar(
            df3,
            x="Region",
            y="Total_Amount",
            color="State",
            hover_data=["State"]
        )

        st.plotly_chart(fig3, use_container_width=True, key="r3")


        st.subheader("Regional Growth Over Time")

        query4 = '''
        SELECT CONCAT(Year,"-Q",Quarter) AS Period,
        Region,
        SUM(Transaction_amount) AS Total_Amount
        FROM map_trans
        GROUP BY Year, Quarter, Region
        ORDER BY Year, Quarter
        '''

        df4 = pd.read_sql(query4, conn)

        fig4 = px.line(
            df4,
            x="Period",
            y="Total_Amount",
            color="Region"
        )

        st.plotly_chart(fig4, use_container_width=True, key="r4")
        st.subheader("States with Low Region Activity")

        query5 = '''
        SELECT State, Region,
        SUM(Transaction_amount) AS Total_Amount
        FROM map_trans
        GROUP BY State, Region
        ORDER BY Total_Amount ASC
        LIMIT 15
        '''

        df5 = pd.read_sql(query5, conn)

        fig5 = px.bar(
        df5,
        x="Region",
        y="Total_Amount",
        color="State"
        )

        st.plotly_chart(fig5, use_container_width=True, key="mt5")

# ---------------- Map Insurance ----------------
elif page == "Map Insurance":

    st.subheader("Highest Insurance Regions")

    query = '''
    SELECT Region,
    SUM(Insurance_Count) AS Total_Count
    FROM map_insurance
    GROUP BY Region
    ORDER BY Total_Count DESC
    LIMIT 10
    '''
    with st.spinner("Loading data..."):
        df = pd.read_sql(query, conn)

        fig = px.bar(
            df,
            x="Region",
            y="Total_Count",
            color="Region"
            )

        st.plotly_chart(fig, use_container_width=True, key="mi1")


        st.subheader("Lowest Insurance Regions")

        query2 = '''
        SELECT Region,
        SUM(Insurance_Count) AS Total_Count
        FROM map_insurance
        GROUP BY Region
        ORDER BY Total_Count ASC
        LIMIT 10
        '''

        df2 = pd.read_sql(query2, conn)

        fig2 = px.bar(
            df2,
            x="Region",
            y="Total_Count",
            color="Region"
            )

        st.plotly_chart(fig2, use_container_width=True, key="mi2")


        st.subheader("State vs Region Insurance Count")

        query3 = '''
        SELECT State, Region,
        SUM(Insurance_Count) AS Total_Count
        FROM map_insurance
        GROUP BY State, Region
        ORDER BY Total_Count DESC
        LIMIT 15
        '''

        df3 = pd.read_sql(query3, conn)

        fig3 = px.bar(
            df3,
            x="Region",
            y="Total_Count",
            color="State",
            hover_data=["State"]
            )

        st.plotly_chart(fig3, use_container_width=True, key="mi3")


        st.subheader("Insurance Count Over Time")

        query4 = '''
        SELECT Year,
        SUM(Insurance_Count) AS Total_Count
        FROM map_insurance
        GROUP BY Year
        ORDER BY Year
        '''

        df4 = pd.read_sql(query4, conn)

        fig4 = px.line(
            df4,
            x="Year",
            y="Total_Count",
            markers=True
            )

        st.plotly_chart(fig4, use_container_width=True, key="mi4")


        st.subheader("Quarter-wise Insurance Variation")

        query5 = '''
        SELECT CONCAT(Year,"-Q",Quarter) AS Period,
        Region,
        SUM(Insurance_Count) AS Total_Count
        FROM map_insurance
        GROUP BY Year, Quarter, Region
        ORDER BY Year, Quarter
        '''

        df5 = pd.read_sql(query5, conn)

        fig5 = px.line(
            df5,
            x="Period",
            y="Total_Count",
            color="Region"
            )

        st.plotly_chart(fig5, use_container_width=True, key="mi5")

# Top Rankings
elif page == "Top Transactions":
    st.markdown("---")

    st.subheader("Top Districts")

    query = '''
    SELECT Region,
    SUM(Amount) AS Total_Amount
    FROM top_trans
    WHERE Level='District'
    GROUP BY Region
    ORDER BY Total_Amount DESC
    LIMIT 10
    '''
    with st.spinner("Loading data..."):
        df = pd.read_sql(query, conn)

        fig = px.bar(df, x="Region", y="Total_Amount", color="Region")

        st.plotly_chart(fig, use_container_width=True, key="top1")
        st.subheader("Top Pincodes by Transaction Amount")

        query2 = '''
        SELECT Region,
        SUM(Amount) AS Total_Amount
        FROM top_trans
        WHERE Level='Pincode'
        GROUP BY Region
        ORDER BY Total_Amount DESC
        LIMIT 10
        '''

        df2 = pd.read_sql(query2, conn)

        fig2 = px.bar(
            df2,
            x="Region",
            y="Total_Amount",
            color="Region"
        )

        st.plotly_chart(fig2, use_container_width=True, key="top2")


        st.subheader("Top Transaction Years")

        query3 = '''
        SELECT Year,
        SUM(Amount) AS Total_Amount
        FROM top_trans
        GROUP BY Year
        ORDER BY Total_Amount DESC
        '''

        df3 = pd.read_sql(query3, conn)

        fig3 = px.bar(
            df3,
            x="Year",
            y="Total_Amount",
            color="Year"
        )

        st.plotly_chart(fig3, use_container_width=True, key="top3")


        st.subheader("District + Quarter Top Counts")

        query4 = '''
        SELECT Region,
        CONCAT(Year,"-Q",Quarter) AS Period,
        SUM(Count) AS Total_Count
        FROM top_trans
        WHERE Level='District'
        GROUP BY Region, Year, Quarter
        ORDER BY Total_Count DESC
        LIMIT 20
        '''

        df4 = pd.read_sql(query4, conn)

        fig4 = px.bar(
            df4,
            x="Period",
            y="Total_Count",
            color="Region"
        )

        st.plotly_chart(fig4, use_container_width=True, key="top4")


        st.subheader("Top Ranking Data Table")
        st.dataframe(df4, use_container_width=True)
        st.subheader("Top Regions by Quarter")

        query5 = '''
        SELECT Region,
        Quarter,
        SUM(Amount) AS Total_Amount
        FROM top_trans
        GROUP BY Region, Quarter
        ORDER BY Total_Amount DESC
        LIMIT 20
        '''

        df5 = pd.read_sql(query5, conn)

        fig5 = px.bar(
        df5,
        x="Region",
        y="Total_Amount",
        color="Quarter",
        barmode="group"
        )

        st.plotly_chart(fig5, use_container_width=True, key="tt5")