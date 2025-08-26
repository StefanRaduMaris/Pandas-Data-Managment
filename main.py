

import pandas as pd

def extract_user_data(file_name):
    return pd.read_csv(file_name,encoding='latin')

def create_new_column(data):
    data["box_office"] = pd.to_numeric(data["box_office"],errors="coerce")
    data['bilant']=data['box_office']-data['budget']
    return data

def sorting_data(data):
    return data.sort_values(by='bilant',ascending = False)    

def check_data_types(data):
    print(data.dtypes)

def filter_data(data,country):
    mask=data['country'] == country
    return data[mask]

def remove_data(data):
    data = data.drop(['language','country','duration','budget','box_office'],axis=1)
    return data
# language, country, duration, budget și box_office

def load(data,country):
    data.to_excel(f'{country}.xlsx',index=False)

def top_ten(data):
    return data.head(10)

def automated_df(file_name,country):
    check_data_types(extract_user_data(file_name))
    df=(
        extract_user_data(file_name)
        .pipe(filter_data,country = country)
        .pipe(create_new_column)
        .pipe(remove_data)
        .pipe(sorting_data)
        .pipe(top_ten)
        .pipe(load,country=country)
    )


automated_df('Movies_list.csv','USA')
automated_df('Movies_list.csv','South Korea')
automated_df('Movies_list.csv','Russia')
automated_df('Movies_list.csv','UK')

