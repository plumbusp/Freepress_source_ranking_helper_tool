import pandas as pd
import re
class InfoObject:
    def __init__(self, sources, biasMean, reportingMean) -> None:
        self.sources = sources
        self.bias_mean = biasMean
        self.factual_reporting_mean = reportingMean

# parsed and merged data
def __clear_source(df: pd.DataFrame)-> pd.DataFrame:
    df["source"] = (df["source"].str.strip()
                    .str.lower()
                    .str.replace(r'\..+', "", regex=True))
    df["bias"] = df["bias"].str.replace("neutral", "center")
    return df

def __get_bias_mean(biases: list)-> float:
    total = 0
    count = 0
    for b in biases:
        print("Bias name ", b)
        if pd.isna(b):
            print("null")
            continue
        if b == "right":
            total+= 1
        elif b == "right-center":
            total+= 0.5
        elif b == "center":
            pass
        elif b == "left-center":
            total+= -0.5
        elif b == "left":
            total+= -1
        elif b == "allsides":
            pass
        else:
            raise ValueError(f"Unknown  bias found. Attention needed. Bias: {b}")
        count+=1
    return total/count

def __get_factual_reporting_mean(record: str) -> float:
    if pd.isna(record) or record == "" or record == "null":
        print("Undefined")
        return 1
    elif record == "high":
        print("High")
        return 1
    elif record == "mixed":
        print("Medium")
        return 0.5
    else:
        print("WHat")
        print(record)
        return 0

# return info on the source. Currently, biases and factual reporting in numerical values
def get_source_info(sources:list) -> InfoObject:
    print("Getting")

    df1 = pd.read_csv("mbfc.csv")
    df2 = pd.read_csv("allsides_data.csv")

    df1 = __clear_source(df1)
    df2 = __clear_source(df2)

    df = df1.merge(df2, on="source", how="outer")

    b_mean_t = 0
    fac_rep_mean_t = 0
    for s in sources:
        print("Inside")
        matches = df[df["source"] == s.strip().lower()]
        if matches.empty:
            print("Empty",s )
            continue
        s_index = matches.index[0]

        bias_entries = df.filter(like="bias").loc[s_index].tolist()
        b_mean_t += __get_bias_mean(bias_entries)

        fac_rep_mean_t += __get_factual_reporting_mean(df.loc[s_index]["factual_reporting"])
    print(b_mean_t,fac_rep_mean_t,len(sources))
    return InfoObject(sources,b_mean_t/len(sources), fac_rep_mean_t/len(sources))

# Analog
#print(df[df['Source'] == "Asia-Pacific Research"])
#print(df.query("Source == 'Banned.News'"))
# filtered_df = df.query("Source == 'Banned.News'")
# print(filtered_df)

