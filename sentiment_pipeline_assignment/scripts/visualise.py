# Create basic visualizations for the sentiment analysis pipeline
import matplotlib.pyplot as plt
import pandas as pd
def create_visualizations(df):
    print(f"Creating visualizations for {len(df)} messages...") 
    data_size = len(df) #Get the size of the dataframe
    if data_size > 50:
        print("Data size is greater than 50, creating larger figure")
        # Create a custom grid layout
        # The following layout code (lines 10-17) was adapted from AI assistance (Cursor AI)
        # to create a full-width line graph layout for large datasets
        # Prompt: "how to make scatter plot span full width in matplotlib subplot"
        fig = plt.figure(figsize=(20, 12)) #Create a figure with a size of 20x12
        
        #Graph spanning full width
        ax1 = plt.subplot2grid((2, 2), (0, 0), colspan=2) #Line plot spanning full width
        
        #Two graphs side by side
        ax2 = plt.subplot2grid((2, 2), (1, 0))  # Pie chart
        ax3 = plt.subplot2grid((2, 2), (1, 1))  # Histogram
        
        # Sentiment over time
        df['timestamp'] = pd.to_datetime(df['timestamp']) # Convert timestamp to datetime for proper time series plotting
        df_sorted = df.sort_values('timestamp') # Sort by timestamp to ensure chronological order
        ax1.plot(df_sorted['timestamp'], df_sorted['compound'], marker='o', linestyle='-', linewidth=2, color='blue')
        ax1.set_title('Sentiment Over Time', fontsize=16, fontweight='bold')
        ax1.set_xlabel('Time')
        ax1.set_ylabel('Sentiment Score')
        ax1.grid(True, alpha=0.3)
        
        # Sentiment distribution
        sentiment_counts = df['sentiment_label'].value_counts()
        ax2.pie(sentiment_counts.values, labels=sentiment_counts.index, autopct='%1.1f%%')
        ax2.set_title('Sentiment Distribution')
        
        # Histogram
        ax3.hist(df['compound'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
        ax3.set_title('Distribution of Sentiment Scores')
        ax3.set_xlabel('Sentiment Score')
        ax3.set_ylabel('Number of Messages')
        ax3.grid(True, alpha=0.3)
        print(f"Large visualizations created for {len(df)} messages")
    else:
        print("Data size is less than 50, creating smaller figure")
        fig, axes = plt.subplots(1, 3, figsize=(15, 5)) #Create a figure with a size of 15x5


        # Sentiment distribution
        sentiment_counts = df['sentiment_label'].value_counts()
        axes[0].pie(sentiment_counts.values, labels=sentiment_counts.index, autopct='%1.1f%%')
        axes[0].set_title('Sentiment Distribution')
        
        # Sentiment over time
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df_sorted = df.sort_values('timestamp')
        axes[1].plot(df_sorted['timestamp'], df_sorted['compound'], marker='o')
        axes[1].set_title('Sentiment Over Time')
        axes[1].set_xlabel('Time')
        axes[1].set_ylabel('Sentiment Score')
        
        # Sentiment scores histogram
        axes[2].hist(df['compound'], bins=10, alpha=0.7)
        axes[2].set_title('Distribution of Sentiment Scores')
        axes[2].set_xlabel('Sentiment Score')
        axes[2].set_ylabel('Number of Messages')
        print(f"Small visualizations created for {len(df)} messages")

    plt.tight_layout() #Adjust the layout of the figure to prevent overlap
    plt.savefig('output/sentiment_analysis.png', dpi=300, bbox_inches='tight') #Save the figure to the output folder
    plt.show() #Show the figure
        
    print("Visualizations saved to output/sentiment_analysis.png")