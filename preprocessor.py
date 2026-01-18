
import re
import pandas as pd

def preprocess(data):
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4}),\s(\d{1,2}:\d{2})\s-\s([^:]+):\s(.*)'
    
    # Split the data into lines since the input might be a string blob
    lines = data.split('\n')
    
    messages = []
    for line in lines:
        match = re.match(pattern, line)
        if match:
            messages.append(match.groups())
            
    df = pd.DataFrame(messages, columns=['Date', 'Time', 'User', 'Message'])

    if df.empty:
        return df

    # Convert Date column
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
    
    # Extract extra features
    df['Year'] = df['Date'].dt.year
    df['Month_Num'] = df['Date'].dt.month
    df['Month'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day
    df['Day_Name'] = df['Date'].dt.day_name()
    df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M').dt.hour
    df['Minute'] = pd.to_datetime(df['Time'], format='%H:%M').dt.minute

    # Remove system messages (Media omitted, etc)
    df = df[~df['Message'].str.contains('<Media omitted>|joined|left', na=False)]
    
    return df
