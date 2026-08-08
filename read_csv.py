import pandas as pd
FileName = r"C:\Users\24927\Desktop\新建文件夹\OpenHarmony_Project\yolov8\ultralytics-main\runs\detect\train\result.csv"

try:
    df = pd.read_csv(FileName)
except FileNotFoundError:
    print(f"File not found: {FileName}")


print(len(df))
print(len(df.columns))
list = df.columns.tolist()
print(list)

print("Mean values of numeric columns:")
means = df.mean(numeric_only=True);
for name, value in means.items():
    print(f"{name}: {value:.4f}")

print("Count of null values in each column:")
null_counts = df.isnull().sum()
for name, value in null_counts.items():
    print(f"{name}: {value}")
    
new_list = [i*i for i in range(1,5)]
print(new_list)