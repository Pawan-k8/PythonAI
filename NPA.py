"""
#test build
int = input("number: ")
print(f'input_num = {int}')

#test rebuild
inp = input("number: ")
print(f'input_num = {inp}')
"""
#numpy = np.ar([list])
import numpy as np
"""
#1- Create a 1D array of 10 random integers between 1-100, then compute its mean and standard deviation
import numpy as np

integer = np.random.randint(1,100, size=10)
mean_int = np.mean(integer)
std_int = np.std(integer)

print(f'10 random integer = {integer}, \nmean_int = {mean_int}, \nstd_int = {std_int}')

#2- Generate a 3x3 array of zeros, set the diagonal to 5 and flatten it

import numpy as np

zero_mat = np.array([5,5,5])
diag_mat = np.diag(zero_mat)
flatten_mat = zero_mat.flatten()
print(f'array = {zero_mat}, \nDiagMat = {diag_mat}, \nflatMat = {flatten_mat}')

import numpy as np
zero_mat = np.zeros((3,3))
np.fill_diagonal(zero_mat,5)
flatten_mat = zero_mat.flatten()
print(f'mat = {zero_mat}, \nflatMat = {flatten_mat}')

#Make two arrays and, add them element-wise with + and find the max using np.max

x = np.array([2,4,6,8,10])
y = np.array([1,3,5,7,9])

sumOfXY = x + y
maxofXY = np.max(sumOfXY)
print(f'sumofall: {sumOfXY}, max={maxofXY}')


#Create a 4x4 identity matrix with np.eye, multiply by scalar 2 using *, then sum all elements

mat4x4 = np.eye(4,4) * 2
sum4x4 = np.sum(mat4x4)
print(f'mat4x4 = {mat4x4}, \nsum4x4 = {sum4x4}')

#Load np.arange(20).reshape(4,5), slice rows 1:3 with [1:3], then compute column means with np.mean(axis=0)

load_mat = np.arange(20).reshape(4,5)
slice_mat = load_mat[1:3]
mean_mat = np.mean(slice_mat, axis=0)
print(load_mat)
print(slice_mat)
print(mean_mat)

#Generate random 5x3 array with np.random.rand, transpose with T, then compute row sums on original

rand_mat = np.random.rand(5,3)
tra_mat = np.transpose(rand_mat)
sum_mat = np.sum(rand_mat, axis=1)
print(f'rand_mat = {rand_mat}, \ntra_mat = {tra_mat}, \nsum_mat = {sum_mat}')

#Create array, square elements with **2, then filter >500 using boolean indexing

arr = np.random.randint(5,35, size=5)
sq_arr = arr**2
find_arr = sq_arr > 500
print(arr, sq_arr, find_arr)


#Make 1D array of 15 elements with np.linspace(0,10,15), reshape to 3x5, then get diagonal with np.diag

NDarr = np.linspace(0,10,15, dtype=int) 
ReS = NDarr.reshape(3,5)
diag = np.diag(ReS)

print(f'NDarr = {NDarr}, \nReS = {ReS}, \ndiag = {diag}')

#Stack two arrays vertically: np.array([1,2]) and np.array([3,4]) using np.vstack, then flatten

arr1 = np.array([2,4,6,8])
arr2 = np.array([1,3,5,7])

Vstack_arr = np.vstack((arr1 , arr2))
flat_stk = Vstack_arr.flatten()
print(f'arr1 = {arr1}, \narr2 = {arr2}, \nVstack_arr1 = {Vstack_arr}, \nflat_stk1 = {flat_stk}')

#Create 2D array np.random.randint(0,10,(3,4)), find indices of max values per row with np.argmax(axis=1)

_2Darr = np.random.randint(0,10, (3,4))
max_row = np.max(_2Darr, axis=1)
argmax_row = np.argmax(_2Darr, axis=1)
print(f' 2Darr = {_2Darr} \n argmax (index) value in each row: {argmax_row}, \nmax:{max_row}')

#Generate array, split into three parts with np.split([0,1,2,3,4,5],3), then concatenate horizontally

arr_1 = np.array([0,1,2,3,4,5])
split_arr = np.split(arr_1, 3)
concat_arr = np.concatenate(split_arr)
print(arr_1, split_arr, concat_arr)

#Create 5-element array with np.random.normal(0,1,5), sort with np.sort, then compute median

_5elarr = np.random.normal(0,2,5)
sort_arr = np.sort(_5elarr)
median_arr = np.median(sort_arr)

print(_5elarr, sort_arr, median_arr)

def sorted_median(n, std = 1, mean=0):
    arr_1  = np.random.normal(mean, std, n)
    sort_1  = np.sort(arr_1)
    median_1 = np.median(sort_1)
    return arr_1, sort_1, median_1
    
originals, sorted_val, median_val = sorted_median(n=5)
print(originals, sorted_val, median_val)

def squared_value(m,n,t=500):
    if m>=n:
        m, n = n, m
    arr_2 = np.random.randint(m,n, size=6)
    sqr_2 = arr_2**2
    val_2 = sqr_2 > t
    return arr_2, sqr_2, val_2
    
ori, sqr, val = squared_value(m=input('m>: '), n=input('n>: '))
print(ori, sqr, val)

#Make 3x3 matrix with np.ones((3,3)), subtract from identity np.eye(3) using -, then trace with np.trace

def mat_value(m):
    mat_1 = np.ones((m,m))
    mat_2 = np.eye(m)
    mat_sub = mat_1 - mat_2
    trace_mat = np.trace(mat_sub)
    return mat_1, mat_2, mat_sub, trace_mat

mat_1, mat_2, mat_sub, trace_mat = mat_value(int(input('m>: ')))
print(f'mat_1: {mat_1}, \nmat_2: {mat_2}, \nmat_sub: {mat_sub}, \ntrace_mat: {trace_mat}')

#Load np.arange(1,13).reshape(3,4), reverse rows with [::-1], then compute overall mean

def reversing_row(x, b, m, n):
    arr_a = np.arange(x,b).reshape(m,n)
    arr_R = arr_a[::-3]
    arr_mean = np.mean(arr_R)
    return arr_a, arr_R, arr_mean
    
x = 1#int(input('x> ')) 
b = 13#int(input('b> ')) 
m = 3#int(input('m> ')) 
n = 4#int(input('n> ')) 

arr_a, arr_R, arr_mean = reversing_row(x, b, m, n)
print(f'arr_a = {arr_a}, arr_R = {arr_R}, arr_mean = {arr_mean}')

#Create two arrays and, find intersection with np.intersect1d and union with np.union1d

def intersect_union():
    arr_1b = np.random.randint(arr_1a)
    arr_2b = np.random.randint(arr_2a)
    intersect = np.intersect1d(arr_1b , arr_2b)
    union = np.union1d(arr_1b , arr_2b)
    return arr_1b, arr_2b, intersect, union
    
arr_1a = np.random.randint(0, 25, size = 10)
arr_2a = np.random.randint(0, 50, size = 10)
arr_1b, arr_2b, intersect, union = intersect_union()
print(arr_1b, arr_2b, intersect, union)

#Generate 10 random values np.random.rand(10), find values >0.5 using boolean mask, then count them

def bool_mask():
    ran_val = np.random.rand(10)
    upper_val = ran_val > 0.5
    count_val = upper_val.sum()
    return ran_val, upper_val, count_val
    
ran_val, upper_val, count_val = bool_mask()
print(ran_val, upper_val, count_val)

#Make array np.array([[1,2],[3,4]]), compute dot product with itself using np.dot, then eigenvalues with np.linalg.eigvals

def eigenVal():
    array_1 = np.array([[1,2],[3,4]])
    arr_dot = np.dot(array_1, array_1)
    eigVal = np.linalg.eigvals(arr_dot)
    return array_1, arr_dot, eigVal
    
array_1, arr_dot, eigVal = eigenVal()
print(array_1, arr_dot, eigVal)


#Create 1D array of 20 elements np.arange(20), reshape to 4x5, then split into two subarrays vertically

def verS():
    aDarr = np.arange(20).reshape(4,5)
    sDarr = np.split(aDarr, 2, axis = 0)
    return aDarr, sDarr
    
aDarr, sDarr = verS()
print(aDarr, sDarr)

#Load random 3x3 np.random.rand(3,3), invert with np.linalg.inv, then multiply by original to verify.

def randMul(m):
    rand_mat = np.random.rand(m,m)
    rand_inv = np.linalg.inv(rand_mat)
    mul_rand = rand_mat @ rand_inv
    return rand_mat, rand_inv, mul_rand
    
m = int(input('m> '))
rand_mat, rand_inv, mul_rand = randMul(m)
print(f'a= {rand_mat}, \nb= {rand_inv}, \nc= {mul_rand}')


#Generate checkerboard-like 4x4 with np.indices((4,4)) % 2, sum even positions using mask

def checkerboard():
    mat_board = (np.indices((4,4)).sum(axis = 0)) % 2
    mask_board = mat_board == 0
    sum_board = mat_board[mask_board].sum()
    return mat_board, mask_board, sum_board

mat_board, mask_board, sum_board = checkerboard()
print(f'a= {mat_board}, \nb= {mask_board}, \nc= {sum_board}')

"""
# pandas = pd.df({key:value}) or pd.df((np.val), columns = [''])
import pandas as pd
"""
#Create DataFrame pd.DataFrame({'A': [1,2,3], 'B': [4,5,6]}), add column C = A+B using +, then mean of C

def dataframe1():
    X = pd.DataFrame({'A':[1,2,3], 'B':[4,5,6]})
    X['C'] = X['A'] + X['B']
    meanC = np.mean(X['C'] )
    return X, X['C'], meanC
    
X, X['C'], meanC = dataframe1()
print(f'x = {X}, c = {X['C']}, m = {meanC}')

#Load sample df pd.DataFrame(np.random.rand(5,3), columns=['X','Y','Z']), sort by X descending with sort_values('X', ascending=False), take top 3

def sampleDF(m,n):
    DF_1 = pd.DataFrame(np.random.rand(m,n), columns=['X','Y','Z'])
    ST_1 = DF_1.sort_values('X', ascending=False)
    top_val = ST_1.head(3)['X']
    sum_val = top_val.sum()
    return DF_1, ST_1, top_val, sum_val

m = int(input('m> '))
n = int(input('n> '))
DF_1, ST_1, top_val, sum_val = sampleDF(m,n)
print(f'DF_1 = {DF_1}, \nST_1 = {ST_1}, \ntop_val = {top_val}, \nsum = {sum_val}')

#Create df with dates pd.date_range('2026-01-01', periods=5), add random sales, resample monthly mean using resample('M').mean()

def dates_1():
    date_df = pd.date_range('2026-01-01', periods=5)
    sale_df = np.random.randint(0, 100, size=5)
    val_df = pd.DataFrame({'Date':date_df,'sales':sale_df})
    val_ind = val_df.set_index('Date')
    mean_val = val_ind.resample('ME').mean()
    return val_df, mean_val
val_df, mean_val = dates_1()
print(val_df, mean_val)

#Make df pd.DataFrame({'col1': [1,2,3,4], 'col2': ['a','b','a','c']}), group by col2 and sum col1 using groupby('col2')['col1'].sum()

def df_i ():
    dfi = pd.DataFrame({'col1':[1,2,3,4],'col2':['a','b','a','c']})
    gr = dfi.groupby('col2')
    sm = gr['col1'].sum()
    ms = gr['col1'].describe()
    return dfi, gr,sm, ms

dfi, gr,sm,ms = df_i()
print(f'dfi=\n{dfi}, \ngr= \n {gr} ,\nsm= \n{sm},\nms=\n{ms}')

#Create df pd.DataFrame(np.random.randint(0,10,(4,3)), columns=['A','B','C']), drop rows where A>5 using query('A <=5')

def df_ii():
    dfii = pd.DataFrame(np.random.randint(0,10,(4,3)), columns=['A','B','C'])
    qu = dfii.query('A<=5')
    
    return dfii, qu
dfii, qu = df_ii()
print(f'dfii = \n{dfii}, qu= \n{qu}')

#Load df with strings pd.DataFrame({'text': ['hello world', 'python pandas']}), split into words using str.split(), explode to rows.

def df_3():
    df3 = pd.DataFrame({'text':['hello world','python pandas']})
    df3['spl'] = df3['text'].str.split()
    df_explode = df3.explode('spl')
    return df3, df3['spl'], df_explode
df3, df3['spl'], df_explode = df_3()
print(f'{df3} ,\n, \n {df_explode}')

#Create df pd.DataFrame({'scores': [85,92,78,95]}), apply lambda to categorize '>90' using apply(lambda x: x>90)

def df_4 ():
    df4 = pd.DataFrame({'scores':[85,92,78,95]})
    lam_df = df4['scores'].apply(lambda x: x>90)
    return df4, lam_df
df4, lam_df = df_4()
print(df4, lam_df)

#Make two dfs: df1 pd.DataFrame({'key':['K0','K1'],'A':[1,2]}), df2 similar with B, merge on key using pd.merge

def df_5():
    df_1 = pd.DataFrame({'key':['K0','K1'], 'A':[1,2]})
    df_2 = pd.DataFrame({'key':['K0','K1'], 'B':[1,2]})
    df_m = pd.merge (df_1, df_2, on='key')
    return df_1, df_2, df_m
df_1, df_2, df_m = df_5()
print(f'{df_1}, \n{df_2}, \n{df_m}')

#Create df pd.DataFrame(np.random.rand(6,4), columns=['A','B','C','D']), pivot with pivot_table(values='A', index='B', columns='C') but use melt first

def df_6():
    df6 = pd.DataFrame(np.random.randint(1, 10, (6,4)), columns=['A','B','C','D'])
    df_melt = df6.melt(id_vars=['B','C'], value_vars = 'A')
    df_piv = df6.pivot_table(values=['A'], index=['B'], columns='C', aggfunc='mean')
    return df6, df_melt, df_piv
df6, df_melt, df_piv = df_6()
print(f' {df6}, \\\n{df_melt},\\\n{df_piv}')

#Load df pd.DataFrame({'city': ['Bangalore','Delhi'], 'temp': [28,32]}), set index to city set_index('city'), then filter temp>30.

def df_7():
    df7 = pd.DataFrame({'city':['bangalore','delhi'],'temp':[28,32]})
    df7_ind = df7.set_index('city')
    df7_ld = df7_ind[df7_ind['temp']>30]
    return df7, df7_ind, df7_ld
df7, df7_ind, df7_ld = df_7()
print(f'A=\n{df7}, \nB=\n{df7_ind}, \nC=\n{df7_ld}')

#Create df with duplicates pd.DataFrame({'ID':[1,1,2], 'val':[10,20,30]}), drop duplicates keeping first using drop_duplicates(subset='ID')

def df_8():
    df8 = pd.DataFrame({'ID':[1,1,2],'val':[10,20,30]})
    df8_drp = df8.drop_duplicates(subset='ID')
    return df8, df8_drp
df8, df8_drp = df_8()
print(f'df8 = {df8}, \ndf8_drp = {df8_drp}')

#Make df pd.DataFrame(np.random.randn(5,2), columns=['X','Y']), compute correlation matrix with corr()

def df_8():
    df8 = pd.DataFrame(np.random.randn(5,2), columns=['X','Y'])
    df8_cor = df8.corr()
    return df8, df8_cor
df8, df8_cor = df_8()
print(f'df8 = {df8}, \ndf8_cor = {df8_cor}')

#Create df pd.DataFrame({'A': range(5), 'B': range(5,0,-1)}) , replace B>3 with NaN using mask(B>3), then fillna with mean.

def df_9():
    df9 = pd.DataFrame({'A': range(5),'B': range(5,0,-1)})
    df9_N = df9.mask(df9['B']>3)
    df9_m = df9_N.fillna(df9.mean())
    return df9, df9_N, df9_m
df9, df9_N, df9_m = df_9()
print(f'a={df9}, \nb={df9_N}, \nc={df9_m}')

#Load df pd.DataFrame({'sales': [100,200,150,300]}), cumulative sum with cumsum(), then rank with rank()

def df_10():
    df10 = pd.DataFrame({'sales':[100,200,150,300]})
    dfcs = df10.cumsum()
    dfrk = dfcs.rank()
    return df10, dfcs, dfrk
df10, dfcs, dfrk = df_10()
print(f'a={df10}, \nb={dfcs}, \nc={dfrk}')

#Create multi-index df pd.MultiIndex.from_product([['X','Y'],[1,2]]), df from it with random vals, unstack to wide form

def df_11():
    df11 = pd.MultiIndex.from_product([['X','Y'],[1,2]], names=['level_0','level_1'])
    dfL1= pd.Series([10,20,30,40], index=df11) 
    dfus = dfL1.unstack(level=1)
    return df11, dfL1,dfus
df11, dfL1 ,dfus = df_11()
print(f'a={df11},b=\n{ dfL1} ,c=\n{dfus}')
"""
import matplotlib.pyplot as plt

"""
#Create a CSV file sales.csv
def dfplt():
    dfpt = pd.DataFrame({'month':['Jan','Feb','Mar','Apr','May','Jun'],'sales':[100,150,130,180,200,190],'profit':[20,30,25,40,45,42]})
    return dfpt

dfpt = dfplt()
print("execution done")
dfpt.to_csv('sales.csv', index=False)
print ("CSV created")
"""
#Read the file with pd.read_csv("sales.csv").A line plot of month vs sales.A bar plot of month vs profit.A scatter plot of sales vs profit.Add titles and axis labels to each plot.

read_sales = pd.read_csv("sales.csv")
print("CSV read successfully")
"""
pltA = plt.plot(read_sales['month'],read_sales['sales'])
plt.xlabel('month')
plt.ylabel('sales')
plt.show()
print('pltA displayed')

pltB = plt.bar(read_sales['month'],read_sales['profit'])
plt.xlabel('month')
plt.ylabel('profit')
plt.show()
print('pltB displayed')

pltC = plt.scatter(read_sales['sales'],read_sales['profit'])
plt.xlabel('sales')
plt.ylabel('profit')
plt.show()
print('pltC displayed')

#   Top subplot: line plot of month vs sales (green line, grid on).   Bottom subplot: bar plot of month vs profit (orange bars, grid on).

plt4 = plt.subplot(1,1,1)
plt.plot(read_sales['month'],read_sales['sales'],color='green',label='sales')
plt. grid (True)
plt.xlabel('month')
plt.ylabel('sales')
plt.legend()
plt.show()

plt5 = plt.subplot(1,1,1)
plt.bar(read_sales['month'],read_sales['profit'],color='orange',label = 'profit')
plt. grid (True)
plt.xlabel('month')
plt.ylabel('profit')
plt.legend()
plt.show()
"""
import seaborn as sns
#Use pandas to create a DataFrame

def seB():
    np.random.seed(42)
    df12 = pd.DataFrame({'age':np.random.randint(18,65,100),'salary':np.random.randint(30000,120000,100),'experience':np.random.randint(1,20,100),'department':np.random.choice(["IT","Sales","HR"])})
    return df12
df12 = seB()
print(df12)

plot_1 = sns.scatterplot(x='age',y='salary',hue='department',data=df12)
plot_2 = sns.boxplot(x='department', y='salary', data=df12)
plot_3 = sns.heatmap(df12.corr(numeric_only=True), annot=True)

plt.show()