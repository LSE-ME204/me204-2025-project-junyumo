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
        'permalink': f"https://reddit.com{post_data['permalink']}",
        'url':post_data['url'],
        'listing_type': f"{endpoint}" + (f"_{time_period}" if time_period else "")
    }
    
    
def fetch_posts_for_subreddit(subreddit: str, 
                              endpoint: str = "hot", 
                              num_posts: int = 25, 
                              time_period: Optional[str] = None,
                              headers: Optional[Dict[str, str]] = None) -> pd.DataFrame:
    """
    Extract hot posts from a specified single community(subreddit).
    """
    BASE_URL = "https://oauth.reddit.com"
    url = f"{BASE_URL}/r/{subreddit}/{endpoint}" 
    
    all_posts = []
    # Set up parameters
    params = {
        "limit": 100,  # Fetch max allowed per request
        "after": None  # Start with no 'after' page
    }

    if time_period and endpoint == "top":
        params['t'] = time_period

    while len(all_posts) < num_posts:
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()['data']
            
            # Extract posts from the current page
            posts_on_page = [
                _extract_post_data(child, endpoint, time_period)
                for child in data['children']
            ]
            all_posts.extend(posts_on_page)

            # Check if there's a next page
            if data['after']:
                params['after'] = data['after']
            else:
                print("No more pages to fetch.")
                break  # Exit loop if no more pages
            
            # Respect Reddit's rate limits
            time.sleep(1) 

        except requests.RequestException as e:
            print(f"Failed to extract posts from r/{subreddit}: {e}")
            break
    df = pd.DataFrame(all_posts[:num_posts]).assign(subreddit=subreddit)
    return df

def _extract_comment_data(comment: Dict[str, Any], post_id: str) -> Optional[Dict[str, Any]]:
    """
    Extract comment information from Reddit API response data.
    
    Args:
        comment: Raw comment data from Reddit API
        post_id: Post ID this comment belongs to
        
    Returns:
        dict or None: Cleaned comment information, or None if comment should be skipped
    """
    # Skip "more comments" indicators
    if comment['kind'] != 't1':
        return None
        
    comment_data = comment['data']
    
    return {
        'comment_id': comment_data['id'],
        'post_id': post_id,
        'author': comment_data.get('author', '[deleted]'),
        'body': comment_data.get('body', '[deleted]'),
        'score': comment_data.get('score', 0),
        'created_utc': comment_data['created_utc']
    }

def fetch_comments_for_subreddit(subreddit: str, 
                   post_id: str,
                   headers: Optional[Dict[str, str]] = None) -> pd.DataFrame:
    """
    Fetch comments for a specific Reddit post.
    
    Args:
        subreddit: Name of the subreddit (without r/)
        post_id: Reddit post ID
        headers: Authenticated headers (if None, will call authenticate_reddit())
        
    Returns:
        pd.DataFrame: DataFrame containing comment data
    """
    if headers is None:
        headers = authenticate_reddit()
    
    BASE_URL = "https://oauth.reddit.com"
    url = f"{BASE_URL}/r/{subreddit}/comments/{post_id}"
    
    # Make the request
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()
    
    # Comments are in the second element of the response
    comments_data = data[1]['data']['children']
    
    # Extract comment data using list comprehension and filter out None values
    comments = [
        comment_info 
        for comment in comments_data
        if (comment_info := _extract_comment_data(comment, post_id)) is not None
    ]
    
    # Create DataFrame
    df = pd.DataFrame(comments)
    if not df.empty:
        df['created_datetime'] = pd.to_datetime(df['created_utc'], unit='s')
    
    # Column 'body' might be a list of strings.
    # When that is the case, we need to join them together.
    df['body'] = df['body'].apply(lambda x: '\n'.join(x) if isinstance(x, list) else x)

    return df


def collect_posts_and_comments(subreddit: str, 
                               endpoint: str = "hot",
                               time_period: Optional[str] = None,
                               num_posts: int = 10) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Collect both posts and their comments from a subreddit.
    
    Args:
        subreddit: Name of the subreddit (without r/)
        endpoint: Endpoint to fetch from ('hot', 'top', 'new', etc.)
        time_period: Time period for 'top' posts
        num_posts: Number of posts to collect (and their comments)
        
    Returns:
        tuple: (posts_df, comments_df)
    """
    # Authenticate once for all requests
    headers = authenticate_reddit()
    
    # Fetch posts
    posts_df = fetch_posts_for_subreddit(subreddit, endpoint, num_posts, time_period, headers)
    
    # Collect comments for each post
    print(f"🔄 Collecting comments for {len(posts_df)} posts...")
    
    # Use list comprehension to collect all comment DataFrames
    # Fetch comments for each post using list comprehension and tqdm
    comment_dfs = [
        df for df in tqdm(
            (fetch_comments_for_subreddit(subreddit, post_id, headers) for post_id in posts_df['post_id']),
            total=len(posts_df),
            desc="📝 Fetching comments"
        ) if not df.empty
    ]
    
    # Combine all comments into a single DataFrame using pd.concat
    comments_df = pd.concat(comment_dfs, ignore_index=True) if comment_dfs else pd.DataFrame()
    print(f"✅ Collection complete: {len(posts_df)} posts, {len(comments_df)} comments")
    return posts_df, comments_df

def extract_domain(url):
    """
    Extract the primary domain name from a URL (e.g. 'dailywire.com')
    """
    try:
        # Use urlparse to get domain name
        # 'https://www.dailywire.com/news/...' -> 'www.dailywire.com'
        netloc = urlparse(url).netloc
        
        # Remove the 'www.'
        if netloc.startswith('www.'):
            return netloc[4:]
        else:
            return netloc      
    except Exception as e:
        print(f"Failed to extract: {url}, {e}")
        return None