"""
AI Around Me
Assignment Date: 09-02-2026
Description: List 10 real-life AI applications you use daily
and explain how ML might work behind each in 1-2 lines.
"""


def main():
    ai_applications = [
        {
            "name": "Google Search",
            "category": "Search Engine",
            "description": "Google uses Natural Language Processing (NLP) and ranking algorithms to understand search queries and deliver the most relevant results from billions of web pages.",
            "ml_behind": "Uses deep learning models like BERT and RankBrain to understand query intent and rank pages based on relevance signals, user behavior, and content quality."
        },
        {
            "name": "YouTube Recommendations",
            "category": "Video Streaming",
            "description": "YouTube suggests videos based on your watch history, likes, and what similar users enjoy watching.",
            "ml_behind": "Collaborative filtering and deep neural networks analyze viewing patterns, engagement metrics (watch time, likes, skips), and content features to predict what you'll want to watch next."
        },
        {
            "name": "Instagram / Social Media Feed",
            "category": "Social Media",
            "description": "Instagram curates your feed to show posts you're most likely to engage with, rather than a chronological order.",
            "ml_behind": "Uses engagement prediction models that analyze your past interactions (likes, comments, shares, time spent) to rank and order posts in your feed."
        },
        {
            "name": "Google Maps / Navigation",
            "category": "Navigation",
            "description": "Google Maps predicts travel time, suggests fastest routes, and provides real-time traffic updates.",
            "ml_behind": "Combines historical traffic data, real-time GPS data from millions of users, and recurrent neural networks to predict traffic patterns and estimate arrival times."
        },
        {
            "name": "Spam Email Filter (Gmail)",
            "category": "Email",
            "description": "Gmail automatically detects and filters spam emails, keeping your inbox clean without manual effort.",
            "ml_behind": "Uses text classification models (Naive Bayes, neural networks) trained on millions of labeled emails to identify spam based on content patterns, sender reputation, and link analysis."
        },
        {
            "name": "Voice Assistants (Siri / Google Assistant)",
            "category": "Virtual Assistant",
            "description": "Voice assistants understand spoken commands and respond with relevant actions or information.",
            "ml_behind": "Speech-to-text uses deep learning (RNNs/Transformers) for audio recognition, then NLP models process the text to understand intent and generate appropriate responses."
        },
        {
            "name": "Netflix Recommendations",
            "category": "Entertainment",
            "description": "Netflix suggests movies and shows tailored to your taste based on viewing history and ratings.",
            "ml_behind": "Uses matrix factorization and deep learning models that analyze viewing habits, genre preferences, and similar user profiles to generate personalized recommendations."
        },
        {
            "name": "Face Unlock (Smartphone)",
            "category": "Security",
            "description": "Smartphones use facial recognition to unlock the device securely by identifying the owner's face.",
            "ml_behind": "Convolutional Neural Networks (CNNs) map facial features into a mathematical representation (embedding), then compare it against the stored face data using similarity metrics."
        },
        {
            "name": "Autocorrect / Predictive Text (Keyboard)",
            "category": "Productivity",
            "description": "Mobile keyboards predict what word you're typing next and auto-correct spelling mistakes in real-time.",
            "ml_behind": "Language models (n-gram or transformer-based) trained on large text corpora predict the next word based on context, and spell-checking algorithms suggest corrections using edit distance."
        },
        {
            "name": "Online Shopping Recommendations (Amazon/Flipkart)",
            "category": "E-Commerce",
            "description": "E-commerce platforms show personalized product suggestions based on your browsing and purchase history.",
            "ml_behind": "Recommendation engines use collaborative filtering (users who bought X also bought Y) and content-based filtering (product features) combined with deep learning to personalize the shopping experience."
        }
    ]

    print("=" * 70)
    print("       🤖  AI AROUND ME - 10 Real-Life AI Applications  🤖")
    print("=" * 70)

    for i, app in enumerate(ai_applications, 1):
        print(f"\n{'─' * 70}")
        print(f"  {i}. {app['name']}  [{app['category']}]")
        print(f"{'─' * 70}")
        print(f"  📱 What it does:")
        print(f"     {app['description']}")
        print(f"\n  🧠 How ML works behind it:")
        print(f"     {app['ml_behind']}")

    print(f"\n{'=' * 70}")
    print("  Summary: AI/ML is deeply integrated into our daily digital life,")
    print("  from search engines to security systems, using techniques like")
    print("  NLP, CNNs, collaborative filtering, and deep neural networks.")
    print(f"{'=' * 70}")


if __name__ == "__main__":
    main()
