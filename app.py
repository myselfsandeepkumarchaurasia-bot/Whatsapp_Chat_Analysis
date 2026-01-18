
from flask import Flask, render_template, request, redirect, url_for
from preprocessor import preprocess
import helper
import pandas as pd
import matplotlib
matplotlib.use('Agg') # Set non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64
import os
import nltk
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

app = Flask(__name__)
# Set a secret key explicitly for session management if needed, but we are using pickle for temp persistence
app.secret_key = 'supersecretkey'

def get_base64_plot():
    img = io.BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight')
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()
    plt.close()
    return plot_url

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        uploaded_file = request.files['file']
        if uploaded_file.filename == '':
            return redirect(request.url)
        
        if uploaded_file:
            bytes_data = uploaded_file.read()
            try:
                data = bytes_data.decode('utf-8')
            except UnicodeDecodeError:
                # Fallback for some windows/other encodings
                data = bytes_data.decode('utf-8', errors='ignore')
            
            df = preprocess(data)
            
            # Save for next step
            df.to_pickle("current_chat.pkl")
            
            user_list = df['User'].unique().tolist()
            if 'group_notification' in user_list:
                user_list.remove('group_notification')
            user_list.sort()
            user_list.insert(0, "Overall")
            
            return render_template('index.html', user_list=user_list, file_uploaded=True)
            
    return render_template('index.html', file_uploaded=False)

@app.route('/analyze', methods=['POST'])
def analyze():
    if not os.path.exists("current_chat.pkl"):
        return redirect(url_for('index'))
    
    df = pd.read_pickle("current_chat.pkl")
    selected_user = request.form.get('selected_user')
    
    # Re-fetch user list for the dropdown in the results page (if we want to switch)
    user_list = df['User'].unique().tolist()
    if 'group_notification' in user_list:
        user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0, "Overall")
    
    # Analysis
    num_messages, words, num_links = helper.fetch_stats(selected_user, df)
    
    # Plots
    # 1. Monthly Timeline
    timeline = helper.monthly_timeline(selected_user, df)
    fig, ax = plt.subplots()
    ax.plot(timeline['Time'], timeline['Message'], color='green')
    plt.xticks(rotation='vertical')
    monthly_timeline = get_base64_plot()
    
    # 2. Daily Timeline
    daily_stats = helper.daily_timeline(selected_user, df)
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(daily_stats['Date'], daily_stats['Message'], color='black')
    plt.xticks(rotation='vertical')
    daily_timeline = get_base64_plot()
    
    # 3. Activity Map
    busy_day = helper.week_activity_map(selected_user, df)
    fig, ax = plt.subplots()
    ax.bar(busy_day.index, busy_day.values, color='purple')
    plt.xticks(rotation='vertical')
    busy_day_plot = get_base64_plot()
    
    busy_month = helper.month_activity_map(selected_user, df)
    fig, ax = plt.subplots()
    ax.bar(busy_month.index, busy_month.values, color='orange')
    plt.xticks(rotation='vertical')
    busy_month_plot = get_base64_plot()
    
    # 4. Heatmap
    heatmap_data = helper.activity_heatmap(selected_user, df)
    heatmap_plot = None
    if not heatmap_data.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(heatmap_data)
        heatmap_plot = get_base64_plot()
        
    # 5. Most Busy Users (Group only)
    most_busy_plot = None
    most_busy_df = None
    if selected_user == 'Overall':
        x, users_df = helper.most_busy_users(df)
        fig, ax = plt.subplots()
        ax.bar(x.index, x.values, color='red')
        plt.xticks(rotation='vertical')
        most_busy_plot = get_base64_plot()
        # Convert df to html or list
        most_busy_df = users_df.to_dict('records') # Pass as list of dicts
        
    # 6. Word Cloud
    wc_img = helper.create_wordcloud(selected_user, df)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.imshow(wc_img)
    plt.axis("off")
    wordcloud_plot = get_base64_plot()
    
    # 7. Most Common Words
    common_words_df = helper.most_common_words(selected_user, df)
    fig, ax = plt.subplots()
    if not common_words_df.empty:
        ax.barh(common_words_df[0], common_words_df[1])
        plt.xticks(rotation='vertical')
        common_words_plot = get_base64_plot()
    else:
        common_words_plot = None
        
    # 8. Emoji Analysis
    emoji_df = helper.emoji_helper(selected_user, df)
    if not emoji_df.empty:
        emoji_df.columns = ['Emoji', 'Count']
        emoji_data = emoji_df.head(10).to_dict('records')
    else:
        emoji_data = []

    return render_template('index.html',
                           file_uploaded=True,
                           analysis_done=True,
                           user_list=user_list,
                           selected_user=selected_user,
                           num_messages=num_messages,
                           words=words,
                           num_links=num_links,
                           monthly_timeline=monthly_timeline,
                           daily_timeline=daily_timeline,
                           busy_day_plot=busy_day_plot,
                           busy_month_plot=busy_month_plot,
                           heatmap_plot=heatmap_plot,
                           most_busy_plot=most_busy_plot,
                           most_busy_df=most_busy_df,
                           wordcloud_plot=wordcloud_plot,
                           common_words_plot=common_words_plot,
                           emoji_data=emoji_data)

if __name__ == '__main__':
    app.run(debug=True)
