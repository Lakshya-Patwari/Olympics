import pandas as pd
def preprocess(df,region_df):
    df=df[df["Season"]=="Summer"]
    df=df[df["Year"]!=1906]
    df=df.merge(region_df,left_on="NOC",right_on="NOC",how="left")
    df.drop_duplicates(inplace=True)
    a=pd.get_dummies(df["Medal"])
    df=pd.concat([df,a],axis=1)
    return df
