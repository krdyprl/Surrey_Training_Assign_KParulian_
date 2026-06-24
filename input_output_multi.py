# Python programme input_output_multi.py reads an input file Data_IN.csv
# Splits the content of the file into 3 newly created files:
# training_data.csv, validation_data.csv and test_data.csv

#1 open input file and read content
import pandas as pd
myData = pd.read_csv('Data_IN.csv')

#2 Load data into a data frame (df)
df = pd.DataFrame(myData)

# find out the number of rows and columns
row_count = len(myData)
col_count = len(myData.columns)

# determine the row numbers where the data should be split
# in Machine Learning we usually have training, validation and test data
# the split is often 80% training with 10% each for validation and testing

trn_rows = int(0.8 * row_count)
val_rows = int(0.9 * row_count)
tst_rows = int(row_count)

# create separate data frames for the training, validation and testing data
df_trn_data = df.iloc[0:trn_rows, 0:col_count]
df_val_data = df.iloc[trn_rows:val_rows, 0:col_count]
df_tst_data = df.iloc[val_rows:tst_rows, 0:col_count]

# set up the file names for the training, validation and testing data
trn = "training_data"
val = "validation_data"
tst = "test_data"
fextension = ".csv"

trn_fname = trn + fextension
val_fname = val + fextension
tst_fname = tst + fextension

# output the separate data frames to the corresponding csv files
# the row labels (index) and column headers do not need to be output
df_trn_data.to_csv(trn_fname, header = False, index = False, index_label = False)
df_val_data.to_csv(val_fname, header = False, index = False, index_label = False)
df_tst_data.to_csv(tst_fname, header = False, index = False, index_label = False)
