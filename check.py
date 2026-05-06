from bloom import BloomFilter as BF
import numpy as np
import pandas as pd

bf = BF(10000,7)

url_data = pd.read_csv(r"D:\VScode-Project\bloom过滤器\random_100_urls_40_duplicates_corrected.csv")

url_arry = url_data["url"].to_list()

url_True = 0

for i in range(len(url_arry)):
    if(bf.check(url_arry[i])):
        url_True+=1
print(url_True / 100)

