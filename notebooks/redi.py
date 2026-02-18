# -*- coding: utf-8 -*-
"""
redi.py - A complete data collection script for Reddit

It will automatically complete the following workflow:
1.  Securely load credentials from the .env file and log in to the Reddit API.
2.  Scrape a specified number of top posts from the designed communities.
3.  Extract the news domain names from the post links and clean them.

Author: Terry MO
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
import logging
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configure module logger
logger = logging.getLogger(__name__)
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)


def make_session(retries: int = 3, backoff_factor: float = 0.3, status_forcelist=(500, 502, 504)) -> requests.Session:
    """Create a requests Session with retry strategy."""
    session = requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('https://', adapter)
    session.mount('http://', adapter)
    return session


# authenticate_reddit
def authenticate_reddit(session: Optional[requests.Session] = None) -> Dict[str, str]:
    """
    Authenticate with Reddit API using credentials from .env file.
    Uses a requests.Session that supports retries to improve robustness.
    """
    if session is None:
        session = make_session()

    load_dotenv()
    credentials = {
        "reddit_username": os.getenv("REDDIT_USERNAME"),
        "reddit_password": os.getenv("REDDIT_PASSWORD"),
        "app_client_id": os.getenv("REDDIT_CLIENT_ID"),
        "app_client_secret": os.getenv("REDDIT_CLIENT_SECRET"),
    }

    # Validate all credentials are present
    if not all(credentials.values()):
        logger.error("Loading Reddit credentials from .env file failed.")
        raise ValueError("Loading Reddit credentials from .env file was failed.")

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
        response = session.post(
            ACCESS_TOKEN_ENDPOINT, 
            auth=client_auth, 
            data=post_data, 
            headers=headers,
            timeout=30
        )
        response.raise_for_status()

        # Extract token and add to headers
        token_data = response.json()
        headers['Authorization'] = f"bearer {token_data['access_token']}"
        logger.info(f"Reddit login successful: {credentials['reddit_username']}")
        return headers
    except requests.RequestException as e:
        logger.exception("Reddit login failed")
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
        'post_score': post_data['score'],
        'num_comments': post_data['num_comments'],
        'community': post_data['subreddit'],
        'upvote_ratio': post_data.get('upvote_ratio', None),
        'permalink': f"https://reddit.com{post_data['permalink']}",
        'url':post_data['url']
    }
    
    
# Update fetch_posts_for_subreddit to accept session
def fetch_posts_for_subreddit(subreddit: str, 
                              endpoint: str = "hot", 
                              num_posts: int = 25, 
                              time_period: Optional[str] = None,
                              headers: Optional[Dict[str, str]] = None,
                              session: Optional[requests.Session] = None) -> pd.DataFrame:
    """
    Extract posts from a specified subreddit using a session with retries.
    """
    if session is None:
        session = make_session()

    BASE_URL = "https://oauth.reddit.com"
    url = f"{BASE_URL}/r/{subreddit}/{endpoint}" 
    all_posts = []
    params = {"limit": 100, "after": None}

    if time_period and endpoint == "top":
        params['t'] = time_period

    while len(all_posts) < num_posts:
        try:
            response = session.get(url, headers=headers, params=params, timeout=30)
            response.raise_for_status()
            data = response.json().get('data', {})

            children = data.get('children', [])
            if not children:
                logger.info(f"No posts returned for r/{subreddit} (endpoint={endpoint}).")
                break

            posts_on_page = [
                _extract_post_data(child, endpoint, time_period)
                for child in children
            ]
            all_posts.extend(posts_on_page)

            if data.get('after'):
                params['after'] = data.get('after')
            else:
                logger.info("No more pages to fetch.")
                break

            time.sleep(0.5)

        except requests.RequestException as e:
            logger.exception(f"Failed to extract posts from r/{subreddit}: {e}")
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
        'comment_score': comment_data.get('score', 0)
    }
    

# Update fetch_comments_for_subreddit to accept session
def fetch_comments_for_subreddit(subreddit: str, 
                   post_id: str,
                   headers: Optional[Dict[str, str]] = None,
                   session: Optional[requests.Session] = None) -> pd.DataFrame:
    """
    Fetch comments for a specific Reddit post using a session.
    """
    if session is None:
        session = make_session()

    if headers is None:
        headers = authenticate_reddit(session=session)

    BASE_URL = "https://oauth.reddit.com"
    url = f"{BASE_URL}/r/{subreddit}/comments/{post_id}"

    try:
        response = session.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()

        comments_data = data[1]['data']['children'] if len(data) > 1 else []

        comments = [
            comment_info 
            for comment in comments_data
            if (comment_info := _extract_comment_data(comment, post_id)) is not None
        ]

        df = pd.DataFrame(comments)
        if not df.empty:
            df['body'] = df['body'].apply(lambda x: '\n'.join(x) if isinstance(x, list) else x)
        return df
    except requests.RequestException as e:
        logger.exception(f"Failed to fetch comments for post {post_id} in r/{subreddit}: {e}")
        return pd.DataFrame()


# Update collect_posts_and_comments to pass session around
def collect_posts_and_comments(subreddit: str, 
                               endpoint: str = "hot",
                               time_period: Optional[str] = None,
                               num_posts: int = 10) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Collect both posts and their comments from a subreddit using a shared session.
    """
    session = make_session()
    headers = authenticate_reddit(session=session)

    posts_df = fetch_posts_for_subreddit(subreddit, endpoint, num_posts, time_period, headers, session=session)

    logger.info(f"🔄 Collecting comments for {len(posts_df)} posts...")

    comment_dfs = []
    for post_id in tqdm(posts_df['post_id'], desc="📝 Fetching comments"):
        try:
            df = fetch_comments_for_subreddit(subreddit, post_id, headers=headers, session=session)
            if not df.empty:
                comment_dfs.append(df)
        except Exception as e:
            logger.exception(f"Error fetching comments for post {post_id}: {e}")
            continue

    comments_df = pd.concat(comment_dfs, ignore_index=True) if comment_dfs else pd.DataFrame()
    logger.info(f"✅ Collection complete: {len(posts_df)} posts, {len(comments_df)} comments")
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