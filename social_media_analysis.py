
import yt_dlp
import pandas as pd
import matplotlib.pyplot as plt

search_query = "python programming"

ydl_opts = {
    "quiet": True,
    "extract_flat": True,
    "playlistend": 10
}

print("\nCollecting YouTube data...\n")

videos = []

with yt_dlp.YoutubeDL(ydl_opts) as ydl:

    result = ydl.extract_info(
        f"ytsearch10:{search_query}",
        download=False
    )

for video in result.get("entries", []):

    if video is None:
        continue

    video_id = video.get("id")

    if not video_id:
        continue

    try:

        video_url = f"https://www.youtube.com/watch?v={video_id}"

        detail_opts = {
            "quiet": True,
            "skip_download": True
        }

        with yt_dlp.YoutubeDL(detail_opts) as detail_ydl:

            info = detail_ydl.extract_info(
                video_url,
                download=False
            )

        videos.append({
            "title": info.get("title", "Unknown"),
            "channel": info.get("channel", "Unknown"),
            "description": info.get("description", ""),
            "views": info.get("view_count", 0),
            "likes": info.get("like_count", 0),
            "comments": info.get("comment_count", 0),
            "url": video_url,
            "video_id": video_id
        })

    except Exception as e:

        print("Error collecting video:", e)



df = pd.DataFrame(videos)

if df.empty:

    print("No data collected.")

    exit()


# Convert numeric columns

df["views"] = pd.to_numeric(
    df["views"],
    errors="coerce"
).fillna(0)

df["likes"] = pd.to_numeric(
    df["likes"],
    errors="coerce"
).fillna(0)

df["comments"] = pd.to_numeric(
    df["comments"],
    errors="coerce"
).fillna(0)



df["engagement"] = (
    df["likes"] +
    df["comments"]
)



positive_words = [
    "best",
    "learn",
    "easy",
    "great",
    "good",
    "success",
    "free",
    "complete",
    "amazing",
    "tutorial",
    "introduction"
]

negative_words = [
    "bad",
    "difficult",
    "hard",
    "problem",
    "error",
    "fail",
    "worst",
    "wrong"
]


def get_sentiment(text):

    text = str(text).lower()

    positive_count = 0
    negative_count = 0

    for word in positive_words:

        if word in text:
            positive_count += 1

    for word in negative_words:

        if word in text:
            negative_count += 1

    if positive_count > negative_count:

        return "Positive"

    elif negative_count > positive_count:

        return "Negative"

    else:

        return "Neutral"


df["sentiment"] = df["title"].apply(
    get_sentiment
)
df.to_csv(
    "scraped_social_media_data.csv",
    index=False
)

print("\n======================================")
print("DATA COLLECTION COMPLETED")
print("======================================")

print(
    "Total Videos Collected:",
    len(df)
)

print(
    "Total Views:",
    int(df["views"].sum())
)

print(
    "Total Likes:",
    int(df["likes"].sum())
)

print(
    "Total Comments:",
    int(df["comments"].sum())
)

print(
    "Total Engagement:",
    int(df["engagement"].sum())
)



print("\n======================================")
print("SENTIMENT DISTRIBUTION")
print("======================================")

print(
    df["sentiment"].value_counts()
)
print("\n======================================")
print("TOP 5 VIDEOS BY VIEWS")
print("======================================")

top_5 = df.nlargest(
    5,
    "views"
)

for index, row in top_5.iterrows():

    print("\nTitle:", row["title"])

    print(
        "Views:",
        int(row["views"])
    )

    print(
        "Likes:",
        int(row["likes"])
    )

    print(
        "Comments:",
        int(row["comments"])
    )

    print(
        "Sentiment:",
        row["sentiment"]
    )
plt.figure(figsize=(10, 6))

metrics = [
    "Views",
    "Likes",
    "Comments"
]

values = [
    df["views"].sum(),
    df["likes"].sum(),
    df["comments"].sum()
]

plt.bar(
    metrics,
    values
)

plt.title(
    "Engagement Analysis"
)

plt.xlabel(
    "Metrics"
)

plt.ylabel(
    "Count"
)

plt.tight_layout()
plt.figure(figsize=(8, 6))

sentiment_counts = (
    df["sentiment"].value_counts()
)

plt.pie(
    sentiment_counts.values,
    labels=sentiment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title(
    "Sentiment Distribution"
)

plt.tight_layout()
plt.figure(figsize=(8, 6))

average_engagement = (
    df.groupby("sentiment")["engagement"]
    .mean()
)

plt.bar(
    average_engagement.index,
    average_engagement.values
)

plt.title(
    "Sentiment vs Average Engagement"
)

plt.xlabel(
    "Sentiment"
)

plt.ylabel(
    "Average Engagement"
)

plt.tight_layout()
plt.figure(figsize=(12, 7))

top_10 = df.nlargest(
    10,
    "views"
).copy()


# Remove emojis/special characters ONLY
# from graph labels

top_10["graph_title"] = (
    top_10["title"]
    .str.replace(
        r"[^\x00-\x7F]+",
        "",
        regex=True
    )
)


plt.barh(
    top_10["graph_title"],
    top_10["views"]
)

plt.title(
    "Top 10 Videos by Views"
)

plt.xlabel(
    "Views"
)

plt.ylabel(
    "Video Title"
)

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()
print("\n======================================")
print("ALL 4 GRAPHS ARE OPEN")
print("======================================")

print(
    "\nProject completed successfully!"
)
