import pandas as pd
def read_data(file_path):
   """
    Function to read data from a CSV file and return a DataFrame.
    """
   df1 = pd.read_csv(file_path)  # قراءة الملف=
   return df1

def summary_statistics_data(file_path):

   """
    Function to calculate summary statistics from a CSV file.
    """
   df1 = read_data(file_path)  # قراءة الملفr
   df2=df1.describe() 
   return df2

def filter_passengers(df, passenger_class, gender):
    """
    Function to filter passengers based on class and gender.
    Parameters:
    - df: pandas DataFrame containing the Titanic dataset
    - passenger_class: int (1, 2, or 3)
    - gender: str ('male' or 'female')
    
    Returns:
    - filtered DataFrame
    """
    # التأكد من صحة المدخلات
    if passenger_class not in [1, 2, 3]:
        print("Invalid passenger class! Must be 1, 2, or 3.")
        return None
    if gender.lower() not in ['male', 'female']:
        print("Invalid gender! Must be 'male' or 'female'.")
        return None
    
    # فلترة البيانات باستخدام شرطين
    filtered_df = df[(df['Pclass'] == passenger_class) & (df['Sex'].str.lower() == gender.lower())]

    return filtered_df

