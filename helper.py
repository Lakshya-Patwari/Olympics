import pandas as pd
import numpy as np
def fetch_medal_tally(df,selected_year,selected_country):
    flag=0
    df.drop_duplicates(subset=["NOC","Medal","Games","City","Sport","Event"],inplace=True)
    
    
    if(selected_year == "Overall" and selected_country == "Overall"):
        
        medal_tally=df
    elif(selected_year == "Overall" and selected_country !="Overall"):
        flag=1
        medal_tally= df[df["region"]==selected_country]
    elif(selected_year != "Overall" and selected_country =="Overall"):
        medal_tally=df[df["Year"]==int(selected_year)]
    else:
        medal_tally=df[(df["Year"]==int(selected_year)) & (df["region"]==selected_country)]
    if flag ==1:
        medal_tally=medal_tally.groupby("Year").sum()[["Gold","Silver","Bronze"]].sort_values("Year").reset_index()
    else:
        medal_tally=medal_tally.groupby("region").sum()[["Gold","Silver","Bronze"]].sort_values("Gold",ascending=False).reset_index()
    
    medal_tally["Total"]=medal_tally["Gold"]+medal_tally["Silver"]+medal_tally["Bronze"]
    medal_tally["Gold"]=medal_tally["Gold"].astype("int")
    medal_tally["Silver"]=medal_tally["Silver"].astype("int")
    medal_tally["Bronze"]=medal_tally["Bronze"].astype("int")
    return medal_tally

def country_year_list(df):
    years = df["Year"].unique().tolist()
    years.sort()
    years.insert(0,"Overall")
    country = np.unique(df["region"].dropna()).tolist()
    country.sort()
    country.insert(0,"Overall")
    return years,country

def data_over_time(df,col):
    countries=df.drop_duplicates(subset=["Year",col]).groupby("Year")[col].count().reset_index()
    return countries
def most_successful_players(df,sport):
    temp_df=df.copy()
    if sport!="Overall":
        temp_df=df[df["Sport"]==sport]
    temp_df.dropna(subset=["Medal"],inplace =True)
    x=temp_df["Name"].value_counts().reset_index().merge(df,on="Name",how="left")[["Name","count","Sport","region"]].drop_duplicates(subset=["Name"]) 
    x.rename(columns={"count":"Medals"},inplace=True)  
    return x
def countrywise_medals_years(df,country):
    tem=df.copy()
    tem.drop_duplicates(subset=["NOC","Medal","Games","City","Sport","Event"],inplace=True)
    tem.dropna(subset=["Medal"],inplace =True)
    tem=tem[tem["region"]==country].groupby("Year").count()["Medal"]
    all_years = df["Year"].sort_values().unique()

    # reindex → fill missing years with 0
    tem = tem.reindex(all_years, fill_value=0).reset_index()

    return tem
def country_event_heatmap(df,country):
    x=df.dropna(subset=["Medal"])
    x=x.drop_duplicates(subset=["NOC","Medal","Games","City","Sport","Event"])
    x=x[x["region"]==country]
    
    table=x.pivot_table(index="Sport",columns="Year",values="Medal",aggfunc="count").fillna(0).astype("int")
    return table
def most_successful_players_for_country(df,country):
    temp_df=df[df["region"]==country]
   
    temp_df.dropna(subset=["Medal"],inplace =True)
    x=temp_df["Name"].value_counts().reset_index().merge(df,on="Name",how="left")[["Name","count","Sport"]].drop_duplicates(subset=["Name"]) 
    x.rename(columns={"count":"Medals"},inplace=True)  
    return x
def avg_age_for_sports(df):
    total=[]
    sports=[]
    temp_df=df.dropna(subset=["Medal","Age"])
    for sport in np.sort(temp_df["Sport"].unique()):
        x=temp_df[temp_df["Sport"]==sport]["Age"].tolist()
        if len(x) > 1 and len(set(x)) > 1:  #  safety check
            total.append(x)
            sports.append(sport)
    return total,sports
def weight_height_athletes(df,sport):
    temp_df=df.drop_duplicates(subset=["Name","Height","Weight"])
    temp_df=temp_df.dropna(subset=["Height","Weight"])
    temp_df = temp_df[temp_df["Sport"] == sport]
    temp_df["Medal"].fillna("No Medal", inplace=True)
    return temp_df    
def gender_participation_over_time(df):
    temp_df=df.drop_duplicates(subset=["Name","region"])
    
    males=temp_df[temp_df["Sex"]=="M"].groupby("Year").count()["Sex"].reset_index()
    females=temp_df[temp_df["Sex"]=="F"].groupby("Year").count()["Sex"].reset_index()
    combined=males.merge(females,on="Year",how="left")
    combined.rename(columns={"Sex_x":"Male","Sex_y":"Female"}, inplace=True)
    combined.fillna(0,inplace=True)
    combined=combined.astype("int")
    return combined