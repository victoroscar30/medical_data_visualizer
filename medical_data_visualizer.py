import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')

def is_overweight(df_calc):
    height_meters = df_calc['height'] / 100
    bmi = (df_calc['weight'])/(height_meters ** 2)

    if bmi> 25:
        return 1
    else:
        return 0
# 2
df['overweight'] = df.apply(is_overweight,axis = 1)

# 3
df['cholesterol'] = df['cholesterol'].apply(lambda x: 0 if x == 1 else 1)
df['gluc'] = df['gluc'].apply(lambda x: 0 if x == 1 else 1)

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df, id_vars=["id","cardio"],
                 value_vars=["cholesterol","gluc","smoke","alco","active","overweight"],
                 var_name="condition",
                 value_name="value")

    # 6
    df_cat = df_cat.groupby(['cardio', 'condition', 'value']).size().reset_index(name='total')
    

    # 7
    g = sns.catplot(y = "total",
                x = "condition",
                col = "cardio",
                hue="value",
                data = df_cat,
                kind= "bar")
    g.set(xlabel="variable")
    # 8
    fig = g.figure


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    filt = (df['ap_lo'] <= df['ap_hi'])
    filt = filt & (df['height'] >= df['height'].quantile(0.025))
    filt = filt & (df['height'] <= df['height'].quantile(0.975))
    filt = filt & (df['weight'] >= df['weight'].quantile(0.025))
    filt = filt & (df['weight'] <= df['weight'].quantile(0.975))
    df_heat = df[filt]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14
    fig, ax = plt.subplots(figsize=(8, 6))

    # 15
    sns.heatmap(corr, mask=mask, annot=True, fmt=".1f",ax=ax)
    plt.show()

    # 16
    fig.savefig('heatmap.png')
    return fig