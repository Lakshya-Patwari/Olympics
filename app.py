import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.figure_factory as ff



import preprocessor,helper

df=pd.read_csv("C:\\Users\\Lakshya\\Downloads\\olympic\\DATASETS\\athlete_events.csv")
region_df=pd.read_csv("C:\\Users\\Lakshya\\Downloads\\olympic\\DATASETS\\noc_regions.csv")
st.sidebar.title("Olympic Analysis")

user_menu=st.sidebar.radio(
    "navigation", ["MEDAL TALLY", "OVERALL ANALYSIS", "COUNTRY WISE ANALYSIS", "ATHLETE WISE ANALYSIS"]
)
df=preprocessor.preprocess(df,region_df)

if user_menu == "MEDAL TALLY":
    st.sidebar.header("Medal Tally")
    years,country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox("Select Year",years)
    selected_country = st.sidebar.selectbox("Select Country", country)
    medal_tally=helper.fetch_medal_tally(df,selected_year,selected_country)
    if (selected_year == "Overall" and selected_country == "Overall"):
        st.title("Overall Medal Tally")
    elif (selected_year == "Overall" and selected_country != "Overall"):
        st.title(selected_country + "'s Medal Tally in overall olympics")
    elif (selected_year != "Overall" and selected_country == "Overall"):
        st.title("Medal tally of "+ str(selected_year)+ "Olympics")
    else:
        st.title(selected_country + "'s Medal Tally in " + str(selected_year) + " Olympics")
    st.table(medal_tally)
if user_menu == "OVERALL ANALYSIS":
    st.title("Overall Analysis")
    editions=df["Year"].unique().shape[0]
    cities = df["City"].unique().shape[0]
    sports = df["Sport"].unique().shape[0]
    events = df["Event"].unique().shape[0]
    athletes = df["Name"].unique().shape[0]
    nations = df["region"].unique().shape[0]
    st.header("Top Statistics")
    col1,col2,col3= st.columns(3)
    with col1:
        st.header("Editions")
        st.title(str(editions))
        st.header("Cities")
        st.title(str(cities))
    with col2:
        st.header("Sports")
        st.title(str(sports))
        st.header("Events")
        st.title(str(events))
    with col3:
        st.header("Athletes")
        st.title(str(athletes))
        st.header("Nations")
        st.title(str(nations))
    nations_over_time=helper.data_over_time(df,"region")
    fig1, ax1 = plt.subplots(figsize=(15, 15))
    ax1.plot(nations_over_time["Year"],nations_over_time["region"])
    ax1.set_xlabel("Years")
    ax1.set_ylabel("Number of Nations")
    ax1.set_title("Participating Nations over the Years")
    ax1.grid()
    st.pyplot(fig1)
    events_over_time=helper.data_over_time(df,"Event")
    fig2, ax2 = plt.subplots(figsize=(15, 15))
    ax2.plot(events_over_time["Year"],events_over_time["Event"])
    ax2.set_xlabel("Years")
    ax2.set_ylabel("Number of Events")
    ax2.set_title("Events over the Years")
    ax2.grid()
    st.pyplot(fig2)
    fig3, ax3 = plt.subplots(figsize=(15, 15))
    x=df.drop_duplicates(subset=["Sport","Event","Year"])
    table=x.pivot_table(index="Sport",columns="Year",values="Event",aggfunc="count").fillna(0).astype('int')
    sns.heatmap(table,ax=ax3,annot=True)
    ax3.set_title("Sports Events over the Years")
    ax3.set_xlabel("Year")
    ax3.set_ylabel("Sport")
    st.pyplot(fig3)
    sport=df["Sport"].unique().tolist()
    sport.sort()
    sport.insert(0,"Overall")
    selected_sport = st.selectbox("Select Sport", sport)
    st.title("Most Successful Athletes")
    successful_athletes=helper.most_successful_players(df,selected_sport)
    st.table(successful_athletes.head(15))
if user_menu == "COUNTRY WISE ANALYSIS":
    st.sidebar.title("Country Wise Analysis")
    
    countr_list=df["region"].dropna().unique().tolist()
    countr_list.sort()
    selected_country = st.sidebar.selectbox("Select Country", countr_list)
    tem=helper.countrywise_medals_years(df,selected_country)
    fig,ax=plt.subplots(figsize=(15,15))
    ax.plot(tem["Year"],tem["Medal"],marker ="o")
    
    ax.set_xlabel("Years")
    ax.set_ylabel("Number of Medals")
    ax.set_title("Medals won by" + " " + selected_country + " " + "over the years")
    ax.grid()
    st.pyplot(fig)
    table=helper.country_event_heatmap(df,selected_country)
    if table.empty:
        st.title(selected_country + " haven't won any medals in any sports")
    else:
        fig2,ax2=plt.subplots(figsize=(15,15))
        
        sns.heatmap(table,annot=True, ax=ax2)
        ax2.set_title("Medals won by" + " " + selected_country + " " + "over the years in sports")
        ax2.set_xlabel("Year")
        ax2.set_ylabel("Sport")
        st.pyplot(fig2)
    st.title("Most Successful Players for " + selected_country)
    successful_players_for_country=helper.most_successful_players_for_country(df,selected_country)
    st.table(successful_players_for_country.head(15))
if user_menu =="ATHLETE WISE ANALYSIS":
    st.title("Athlete Wise Analysis")
    athlete_df=df.drop_duplicates(subset=["Name","Sport","region"])
    x1=athlete_df[athlete_df["Gold"] == 1]["Age"].dropna()
    x2=athlete_df[athlete_df["Silver"] == 1]["Age"].dropna()
    x3=athlete_df[athlete_df["Bronze"] == 1]["Age"].dropna()
    x4=athlete_df["Age"].dropna()
    gig1=ff.create_distplot([x1,x2,x3,x4],["Gold Medalists","Silver Medalists","Bronze Medalists","Overall"],bin_size=5,show_hist=False,show_rug=False)
    gig1.update_layout(title="Age Distribution of Medalists")
    st.plotly_chart(gig1)
    ages=[]
    sport=[]
    ages,sport=helper.avg_age_for_sports(df)
    
    fig2=ff.create_distplot(ages,sport,bin_size=10,show_hist=False,show_rug=False)
    fig2.update_layout(title="Average Age of Medalists for each Sport")
    st.plotly_chart(fig2)
    selected_sport = st.selectbox("Select Sport", sport)
    temp_df=helper.weight_height_athletes(df,selected_sport)
    fig3=px.scatter(temp_df,x="Weight",y="Height",color="Medal",symbol="Sex",hover_data=["Name"],title="Height vs Weight of Medalists")
    st.plotly_chart(fig3)
    combined=helper.gender_participation_over_time(df)
    fig4=px.line(combined,x="Year",y=["Male","Female"],title="Male v/s FemaleParticipation over the years")
    
    st.plotly_chart(fig4)
    