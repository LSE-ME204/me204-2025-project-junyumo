# -*- coding: utf-8 -*-
"""
echo_chamber_analyzer.py - 一个完整的Reddit回音室效应分析脚本

本项目旨在通过分析和对比美国与英国的四个政治性社群
(r/Conservative, r/politics, r/unitedkingdom, r/ukpolitics)
的信息来源，来量化“回音室效应”。

它会自动完成以下工作流程：
1.  安全地从.env文件加载凭证并登录Reddit API。
2.  从上述四个社群抓取指定数量的热门帖子。
3.  提取帖子链接中的新闻域名并进行清洗。
4.  加载AllSides的媒体偏见评级数据。
5.  将抓取到的域名与AllSides评级进行匹配。
6.  计算每个社群中不同政治倾向信息源的分布。

作者: Terry MO
创建日期: 2025年7月29日
"""

import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import time
from urllib.parse import urlparse
from dotenv import load_dotenv
from tqdm import tqdm
from typing import List, Dict, Optional, Any


# authenticate_reddit
def authenticate_reddit() -> Dict[str, str]:
    """
    Authenticate with Reddit API using credentials from .env file.
    
    Returns:
        dict: Headers dictionary with authorization token for Reddit API requests.
        
    Raises:
        ValueError: If credentials cannot be loaded from .env file
        requests.RequestException: If authentication fails
    """
    load_dotenv()
    credentials = {
        "reddit_username": os.getenv("REDDIT_USERNAME"),
        "reddit_password": os.getenv("REDDIT_PASSWORD"),
        "app_client_id": os.getenv("REDDIT_CLIENT_ID"),
        "app_client_secret": os.getenv("REDDIT_CLIENT_SECRET"),
    }

    # Validate all credentials are present
    if not all(credentials.values()):
        raise ValueError("Loading Reddit credentials from .env file was failed.")
    
    # Reddit's OAuth2 token endpoint
    ACCESS_TOKEN_ENDPOINT = "https://www.reddit.com/api/v1/access_token"

    client_auth = requests.auth.HTTPBasicAuth(
        credentials["app_client_id"], 
        credentials["app_client_secret"]
    )

    post_data = {
        "grant_type": "password", 
        "username": credentials["reddit_username"], 
        "password": credentials["reddit_password"]
    }

    headers = {
        "User-Agent": f"EchoChamber by u/{credentials['reddit_username']}"
    }
    
    try:
        response = requests.post(
            ACCESS_TOKEN_ENDPOINT, 
            auth=client_auth, 
            data=post_data, 
            headers=headers
        )
        response.raise_for_status()

        # Extract token and add to headers
        token_data = response.json()
        headers['Authorization'] = f"bearer {token_data['access_token']}"
        print(f"Reddit login successful: {credentials['reddit_username']}")
        return headers
    except requests.RequestException as e:
        print(f"Reddit login failed: {e}")
        raise


def _extract_post_data(child_data: Dict[str, Any], endpoint: str, time_period: Optional[str] = None) -> Dict[str, Any]:
    """
    Extract post information from Reddit API response data.
    
    Args:
        child_data: Raw post data from Reddit API
        endpoint: The endpoint type ('hot', 'top', etc.)
        time_period: Time period for 'top' posts
        
    Returns:
        dict: Cleaned post information
    """
    post_data = child_data['data']
    
    return {
        'post_id': post_data['id'],
        'title': post_data['title'],
        'author': post_data['author'],
        'score': post_data['score'],
        'num_comments': post_data['num_comments'],
        'created_utc': post_data['created_utc'],
        'subreddit': post_data['subreddit'],
        'url': f"https://reddit.com{post_data['permalink']}",
        'upvote_ratio': post_data.get('upvote_ratio', None),
        'listing_type': f"{endpoint}" + (f"_{time_period}" if time_period else "")
    }
    
    
def fetch_posts_for_subreddit(subreddit: str, 
                              endpoint: str = "hot", 
                              limit: int = 25, 
                              time_period: Optional[str] = None,
                              headers: Optional[Dict[str, str]] = None) -> pd.DataFrame:
    """
    Extract hot posts from a specified single community(subreddit).
    """
    BASE_URL = "https://oauth.reddit.com"
    url = f"{BASE_URL}/r/{subreddit}/{endpoint}" 
    
    # Set up parameters
    params = {"limit": limit}
    if time_period and endpoint == "top":
        params['t'] = time_period

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        posts = [
            _extract_post_data(child, endpoint, time_period)
            for child in data['data']['children']
        ]

        df = pd.DataFrame(posts).assign(subreddit=subreddit)
        return df
    except requests.RequestException as e:
        print(f"Failed to extract posts of r/{subreddit}: {e}")
        return pd.DataFrame()