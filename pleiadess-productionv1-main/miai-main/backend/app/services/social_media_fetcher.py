"""
Social Media Profile Fetcher Service
Fetches follower counts and public profile data from various social platforms.

Supported Platforms:
- YouTube (via official API)
- Facebook Pages (via Graph API)
- Instagram (via web scraping/RapidAPI)
- TikTok (via web scraping/RapidAPI)
- Twitter/X (basic info)
"""

import os
import re
import httpx
from typing import Optional, Dict, Any
from dataclasses import dataclass
from urllib.parse import urlparse
import json


@dataclass
class SocialMediaProfile:
    """Standardized social media profile data"""
    platform: str
    username: str
    profile_url: str
    display_name: Optional[str] = None
    bio: Optional[str] = None
    profile_image: Optional[str] = None
    followers: int = 0
    following: int = 0
    posts_count: int = 0
    is_verified: bool = False
    engagement_rate: float = 0.0
    extra_data: Dict[str, Any] = None
    error: Optional[str] = None
    success: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "platform": self.platform,
            "username": self.username,
            "profile_url": self.profile_url,
            "display_name": self.display_name,
            "bio": self.bio,
            "profile_image": self.profile_image,
            "followers": self.followers,
            "following": self.following,
            "posts_count": self.posts_count,
            "is_verified": self.is_verified,
            "engagement_rate": self.engagement_rate,
            "extra_data": self.extra_data or {},
            "error": self.error,
            "success": self.success
        }


class SocialMediaFetcher:
    """
    Service to fetch public profile data from social media platforms.
    """
    
    # API Keys from environment
    YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY', '')
    FACEBOOK_CLIENT_ID = os.getenv('FACEBOOK_CLIENT_ID', '')
    FACEBOOK_CLIENT_SECRET = os.getenv('FACEBOOK_CLIENT_SECRET', '')
    RAPIDAPI_KEY = os.getenv('RAPIDAPI_KEY', '')  # For Instagram/TikTok scraping
    
    @staticmethod
    def detect_platform(url: str) -> Optional[str]:
        """Detect which social media platform a URL belongs to"""
        url_lower = url.lower()
        
        if 'youtube.com' in url_lower or 'youtu.be' in url_lower:
            return 'youtube'
        elif 'instagram.com' in url_lower:
            return 'instagram'
        elif 'facebook.com' in url_lower or 'fb.com' in url_lower:
            return 'facebook'
        elif 'tiktok.com' in url_lower:
            return 'tiktok'
        elif 'twitter.com' in url_lower or 'x.com' in url_lower:
            return 'twitter'
        elif 'linkedin.com' in url_lower:
            return 'linkedin'
        
        return None
    
    @staticmethod
    def extract_username(url: str, platform: str) -> Optional[str]:
        """Extract username/handle from social media URL"""
        try:
            parsed = urlparse(url if url.startswith('http') else f'https://{url}')
            path = parsed.path.strip('/')
            
            if platform == 'youtube':
                # Handle various YouTube URL formats
                if '@' in path:
                    return path.split('@')[1].split('/')[0]
                elif 'channel/' in path:
                    return path.split('channel/')[1].split('/')[0]
                elif 'c/' in path:
                    return path.split('c/')[1].split('/')[0]
                elif 'user/' in path:
                    return path.split('user/')[1].split('/')[0]
                return path.split('/')[0] if path else None
                
            elif platform == 'instagram':
                # instagram.com/username or instagram.com/username/
                parts = path.split('/')
                return parts[0] if parts[0] and parts[0] not in ['p', 'reel', 'stories'] else None
                
            elif platform == 'facebook':
                # facebook.com/pagename or facebook.com/profile.php?id=xxx
                if 'profile.php' in path:
                    return parsed.query.split('id=')[1].split('&')[0] if 'id=' in parsed.query else None
                parts = path.split('/')
                return parts[0] if parts[0] and parts[0] not in ['pages', 'groups'] else (parts[1] if len(parts) > 1 else None)
                
            elif platform == 'tiktok':
                # tiktok.com/@username
                if '@' in path:
                    return path.split('@')[1].split('/')[0].split('?')[0]
                return path.split('/')[0] if path else None
                
            elif platform == 'twitter':
                # twitter.com/username or x.com/username
                parts = path.split('/')
                return parts[0] if parts[0] and parts[0] not in ['i', 'home', 'search'] else None
                
            return path.split('/')[0] if path else None
            
        except Exception as e:
            print(f"Error extracting username: {e}")
            return None
    
    @classmethod
    async def fetch_profile(cls, url: str) -> SocialMediaProfile:
        """
        Main entry point - fetch profile data from any supported social media URL.
        """
        platform = cls.detect_platform(url)
        
        if not platform:
            return SocialMediaProfile(
                platform='unknown',
                username='',
                profile_url=url,
                error='Unsupported platform or invalid URL',
                success=False
            )
        
        username = cls.extract_username(url, platform)
        
        if not username:
            return SocialMediaProfile(
                platform=platform,
                username='',
                profile_url=url,
                error='Could not extract username from URL',
                success=False
            )
        
        # Route to platform-specific fetcher
        if platform == 'youtube':
            return await cls.fetch_youtube(username, url)
        elif platform == 'instagram':
            return await cls.fetch_instagram(username, url)
        elif platform == 'facebook':
            return await cls.fetch_facebook(username, url)
        elif platform == 'tiktok':
            return await cls.fetch_tiktok(username, url)
        elif platform == 'twitter':
            return await cls.fetch_twitter(username, url)
        else:
            return SocialMediaProfile(
                platform=platform,
                username=username,
                profile_url=url,
                error='Platform fetcher not implemented',
                success=False
            )
    
    @classmethod
    async def fetch_youtube(cls, username_or_id: str, original_url: str) -> SocialMediaProfile:
        """
        Fetch YouTube channel data using official YouTube Data API.
        FREE API with generous quota.
        """
        api_key = cls.YOUTUBE_API_KEY
        
        if not api_key:
            # Try without API key using public data endpoint
            return await cls._fetch_youtube_public(username_or_id, original_url)
        
        try:
            async with httpx.AsyncClient() as client:
                # First, try to find channel by username or handle
                search_url = f"https://www.googleapis.com/youtube/v3/search"
                
                # Check if it's a channel ID (starts with UC)
                if username_or_id.startswith('UC') and len(username_or_id) == 24:
                    channel_id = username_or_id
                else:
                    # Search for channel
                    search_params = {
                        'part': 'snippet',
                        'q': username_or_id,
                        'type': 'channel',
                        'maxResults': 1,
                        'key': api_key
                    }
                    search_resp = await client.get(search_url, params=search_params)
                    
                    if search_resp.status_code != 200:
                        return await cls._fetch_youtube_public(username_or_id, original_url)
                    
                    search_data = search_resp.json()
                    if not search_data.get('items'):
                        return await cls._fetch_youtube_public(username_or_id, original_url)
                    
                    channel_id = search_data['items'][0]['snippet']['channelId']
                
                # Get channel details
                channel_url = f"https://www.googleapis.com/youtube/v3/channels"
                channel_params = {
                    'part': 'snippet,statistics,brandingSettings',
                    'id': channel_id,
                    'key': api_key
                }
                
                channel_resp = await client.get(channel_url, params=channel_params)
                
                if channel_resp.status_code != 200:
                    return await cls._fetch_youtube_public(username_or_id, original_url)
                
                channel_data = channel_resp.json()
                
                if not channel_data.get('items'):
                    return SocialMediaProfile(
                        platform='youtube',
                        username=username_or_id,
                        profile_url=original_url,
                        error='Channel not found',
                        success=False
                    )
                
                item = channel_data['items'][0]
                snippet = item.get('snippet', {})
                stats = item.get('statistics', {})
                
                return SocialMediaProfile(
                    platform='youtube',
                    username=snippet.get('customUrl', username_or_id).replace('@', ''),
                    profile_url=f"https://youtube.com/@{snippet.get('customUrl', username_or_id).replace('@', '')}",
                    display_name=snippet.get('title', ''),
                    bio=snippet.get('description', '')[:500],
                    profile_image=snippet.get('thumbnails', {}).get('high', {}).get('url'),
                    followers=int(stats.get('subscriberCount', 0)),
                    posts_count=int(stats.get('videoCount', 0)),
                    is_verified=False,  # YouTube API doesn't expose this directly
                    extra_data={
                        'total_views': int(stats.get('viewCount', 0)),
                        'country': snippet.get('country', ''),
                        'published_at': snippet.get('publishedAt', ''),
                        'channel_id': item.get('id', '')
                    },
                    success=True
                )
                
        except Exception as e:
            print(f"YouTube API error: {e}")
            return await cls._fetch_youtube_public(username_or_id, original_url)
    
    @classmethod
    async def _fetch_youtube_public(cls, username: str, original_url: str) -> SocialMediaProfile:
        """Fallback: Fetch YouTube data without API key (limited data)"""
        try:
            async with httpx.AsyncClient() as client:
                # Use noembed.com for basic data
                noembed_url = f"https://noembed.com/embed?url=https://youtube.com/@{username}"
                resp = await client.get(noembed_url, timeout=10)
                
                if resp.status_code == 200:
                    data = resp.json()
                    if data.get('author_name'):
                        return SocialMediaProfile(
                            platform='youtube',
                            username=username,
                            profile_url=original_url,
                            display_name=data.get('author_name', username),
                            profile_image=data.get('thumbnail_url'),
                            success=True,
                            extra_data={'source': 'noembed'}
                        )
        except:
            pass
        
        return SocialMediaProfile(
            platform='youtube',
            username=username,
            profile_url=original_url,
            display_name=username,
            error='Could not fetch YouTube data. Add YOUTUBE_API_KEY to .env for full data.',
            success=False
        )
    
    @classmethod
    async def fetch_instagram(cls, username: str, original_url: str) -> SocialMediaProfile:
        """
        Fetch Instagram profile data.
        Uses RapidAPI if available, otherwise attempts basic scraping.
        """
        rapidapi_key = cls.RAPIDAPI_KEY
        
        if rapidapi_key:
            return await cls._fetch_instagram_rapidapi(username, original_url, rapidapi_key)
        
        # Fallback: Try basic approach (often blocked)
        return await cls._fetch_instagram_basic(username, original_url)
    
    @classmethod
    async def _fetch_instagram_rapidapi(cls, username: str, original_url: str, api_key: str) -> SocialMediaProfile:
        """Fetch Instagram data via RapidAPI"""
        try:
            async with httpx.AsyncClient() as client:
                # Using Instagram Scraper API on RapidAPI
                url = "https://instagram-scraper-api2.p.rapidapi.com/v1/info"
                headers = {
                    "X-RapidAPI-Key": api_key,
                    "X-RapidAPI-Host": "instagram-scraper-api2.p.rapidapi.com"
                }
                params = {"username_or_id_or_url": username}
                
                resp = await client.get(url, headers=headers, params=params, timeout=15)
                
                if resp.status_code == 200:
                    data = resp.json().get('data', {})
                    
                    return SocialMediaProfile(
                        platform='instagram',
                        username=data.get('username', username),
                        profile_url=f"https://instagram.com/{username}",
                        display_name=data.get('full_name', ''),
                        bio=data.get('biography', ''),
                        profile_image=data.get('profile_pic_url_hd') or data.get('profile_pic_url'),
                        followers=data.get('follower_count', 0),
                        following=data.get('following_count', 0),
                        posts_count=data.get('media_count', 0),
                        is_verified=data.get('is_verified', False),
                        extra_data={
                            'is_private': data.get('is_private', False),
                            'is_business': data.get('is_business_account', False),
                            'category': data.get('category_name', ''),
                            'external_url': data.get('external_url', '')
                        },
                        success=True
                    )
                else:
                    return await cls._fetch_instagram_basic(username, original_url)
                    
        except Exception as e:
            print(f"Instagram RapidAPI error: {e}")
            return await cls._fetch_instagram_basic(username, original_url)
    
    @classmethod
    async def _fetch_instagram_basic(cls, username: str, original_url: str) -> SocialMediaProfile:
        """Basic fallback for Instagram (limited functionality)"""
        return SocialMediaProfile(
            platform='instagram',
            username=username,
            profile_url=f"https://instagram.com/{username}",
            display_name=username,
            error='Instagram requires RapidAPI key for data fetching. Add RAPIDAPI_KEY to .env',
            success=False
        )
    
    @classmethod
    async def fetch_facebook(cls, page_name: str, original_url: str) -> SocialMediaProfile:
        """
        Fetch Facebook Page data using Graph API.
        Only works for public Pages, not personal profiles.
        """
        client_id = cls.FACEBOOK_CLIENT_ID
        client_secret = cls.FACEBOOK_CLIENT_SECRET
        
        if not client_id or not client_secret:
            return SocialMediaProfile(
                platform='facebook',
                username=page_name,
                profile_url=original_url,
                error='Facebook credentials not configured',
                success=False
            )
        
        try:
            async with httpx.AsyncClient() as client:
                # Get app access token
                token_url = "https://graph.facebook.com/oauth/access_token"
                token_params = {
                    "client_id": client_id,
                    "client_secret": client_secret,
                    "grant_type": "client_credentials"
                }
                
                token_resp = await client.get(token_url, params=token_params)
                
                if token_resp.status_code != 200:
                    return SocialMediaProfile(
                        platform='facebook',
                        username=page_name,
                        profile_url=original_url,
                        error='Failed to authenticate with Facebook',
                        success=False
                    )
                
                access_token = token_resp.json().get('access_token')
                
                # Fetch page data
                # Note: App access tokens can only access public page info
                page_url = f"https://graph.facebook.com/v18.0/{page_name}"
                page_params = {
                    "fields": "id,name,about,category,fan_count,followers_count,picture.type(large),verification_status,website",
                    "access_token": access_token
                }
                
                page_resp = await client.get(page_url, params=page_params)
                
                if page_resp.status_code == 200:
                    data = page_resp.json()
                    
                    return SocialMediaProfile(
                        platform='facebook',
                        username=page_name,
                        profile_url=f"https://facebook.com/{page_name}",
                        display_name=data.get('name', page_name),
                        bio=data.get('about', ''),
                        profile_image=data.get('picture', {}).get('data', {}).get('url'),
                        followers=data.get('followers_count', 0) or data.get('fan_count', 0),
                        is_verified=data.get('verification_status') == 'blue_verified',
                        extra_data={
                            'page_id': data.get('id'),
                            'category': data.get('category', ''),
                            'fan_count': data.get('fan_count', 0),
                            'website': data.get('website', '')
                        },
                        success=True
                    )
                else:
                    error_data = page_resp.json()
                    error_msg = error_data.get('error', {}).get('message', 'Page not found or not accessible')
                    
                    return SocialMediaProfile(
                        platform='facebook',
                        username=page_name,
                        profile_url=original_url,
                        error=f'Facebook: {error_msg}',
                        success=False
                    )
                    
        except Exception as e:
            print(f"Facebook API error: {e}")
            return SocialMediaProfile(
                platform='facebook',
                username=page_name,
                profile_url=original_url,
                error=f'Failed to fetch Facebook data: {str(e)}',
                success=False
            )
    
    @classmethod
    async def fetch_tiktok(cls, username: str, original_url: str) -> SocialMediaProfile:
        """
        Fetch TikTok profile data.
        Uses RapidAPI if available.
        """
        rapidapi_key = cls.RAPIDAPI_KEY
        
        if rapidapi_key:
            return await cls._fetch_tiktok_rapidapi(username, original_url, rapidapi_key)
        
        return SocialMediaProfile(
            platform='tiktok',
            username=username,
            profile_url=f"https://tiktok.com/@{username}",
            display_name=username,
            error='TikTok requires RapidAPI key for data fetching. Add RAPIDAPI_KEY to .env',
            success=False
        )
    
    @classmethod
    async def _fetch_tiktok_rapidapi(cls, username: str, original_url: str, api_key: str) -> SocialMediaProfile:
        """Fetch TikTok data via RapidAPI"""
        try:
            async with httpx.AsyncClient() as client:
                url = "https://tiktok-scraper7.p.rapidapi.com/user/info"
                headers = {
                    "X-RapidAPI-Key": api_key,
                    "X-RapidAPI-Host": "tiktok-scraper7.p.rapidapi.com"
                }
                params = {"unique_id": username}
                
                resp = await client.get(url, headers=headers, params=params, timeout=15)
                
                if resp.status_code == 200:
                    result = resp.json()
                    data = result.get('data', {}).get('user', {})
                    stats = result.get('data', {}).get('stats', {})
                    
                    return SocialMediaProfile(
                        platform='tiktok',
                        username=data.get('uniqueId', username),
                        profile_url=f"https://tiktok.com/@{username}",
                        display_name=data.get('nickname', ''),
                        bio=data.get('signature', ''),
                        profile_image=data.get('avatarLarger') or data.get('avatarMedium'),
                        followers=stats.get('followerCount', 0),
                        following=stats.get('followingCount', 0),
                        posts_count=stats.get('videoCount', 0),
                        is_verified=data.get('verified', False),
                        extra_data={
                            'likes': stats.get('heartCount', 0),
                            'is_private': data.get('privateAccount', False),
                            'region': data.get('region', '')
                        },
                        success=True
                    )
                    
        except Exception as e:
            print(f"TikTok RapidAPI error: {e}")
        
        return SocialMediaProfile(
            platform='tiktok',
            username=username,
            profile_url=f"https://tiktok.com/@{username}",
            error='Failed to fetch TikTok data',
            success=False
        )
    
    @classmethod
    async def fetch_twitter(cls, username: str, original_url: str) -> SocialMediaProfile:
        """
        Fetch Twitter/X profile data.
        Twitter API v2 requires paid access, so returns basic info only.
        """
        return SocialMediaProfile(
            platform='twitter',
            username=username,
            profile_url=f"https://twitter.com/{username}",
            display_name=username,
            error='Twitter/X API requires paid access ($100/month). Data not available.',
            success=False
        )
    
    @classmethod
    async def fetch_multiple(cls, urls: list[str]) -> list[SocialMediaProfile]:
        """Fetch profiles from multiple URLs"""
        import asyncio
        tasks = [cls.fetch_profile(url) for url in urls]
        return await asyncio.gather(*tasks)


# Convenience function for direct use
async def get_social_profile(url: str) -> Dict[str, Any]:
    """
    Get social media profile data from a URL.
    
    Usage:
        data = await get_social_profile("https://instagram.com/username")
        print(data['followers'])
    """
    profile = await SocialMediaFetcher.fetch_profile(url)
    return profile.to_dict()
