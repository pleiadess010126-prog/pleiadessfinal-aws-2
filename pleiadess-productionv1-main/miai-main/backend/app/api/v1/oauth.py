"""
OAuth 2.0 Authentication Endpoints
Handles social login/signup for Google, Facebook, Twitter, and LinkedIn
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
# from starlette.config import Config
from typing import Optional
import secrets

from app.core.database import get_db
from app.models.user import User
from app.schemas.user import Token
from app.core.security import create_access_token
from app.services.oauth_service import oauth, oauth_service
from app.models.user import UserRole

router = APIRouter()
import os
# ... (imports)

router = APIRouter()
# Remove Config
# config = Config('.env') 

# Store for OAuth state (in production, use Redis)
oauth_states = {}


@router.get("/oauth/{provider}")
async def oauth_login(
    provider: str,
    request: Request,
    role: Optional[str] = None
):
    """
    Initiate OAuth flow for the specified provider
    
    Supported providers: google, facebook, twitter, linkedin
    """
    if provider not in ['google', 'facebook', 'twitter', 'linkedin']:
        raise HTTPException(status_code=400, detail="Unsupported OAuth provider")
    
    try:
        # Generate state for CSRF protection
        state = secrets.token_urlsafe(32)
        oauth_states[state] = {'provider': provider, 'role': role}
        
        # Get the OAuth client
        client = getattr(oauth, provider)
        
        # Check if OAuth credentials are configured
        if not getattr(client, 'client_id', None):
             # Redirect back to registration with error
            frontend_url = os.getenv('FRONTEND_URL', 'http://localhost:5173')
            provider_names = {
                'google': 'Google',
                'facebook': 'Facebook',
                'twitter': 'Twitter',
                'linkedin': 'LinkedIn'
            }
            error_msg = f"{provider_names.get(provider, provider)} OAuth is not configured. Please use email signup or contact the administrator."
            return RedirectResponse(
                url=f"{frontend_url}/register?error=oauth_not_configured&message={error_msg}&provider={provider}"
            )
        
        # Redirect URI
        redirect_uri = os.getenv('OAUTH_REDIRECT_URI', 'http://localhost:8000/api/v1/auth/callback')
        # ...
        redirect_uri = f"{redirect_uri}/{provider}"
        
        # Redirect to provider's authorization page
        return await client.authorize_redirect(request, redirect_uri, state=state)
    
    except Exception as e:
        # Handle any errors during OAuth initiation
        import traceback
        traceback.print_exc()
        print(f"OAuth initiation error for {provider}: {e}")
        frontend_url = os.getenv('FRONTEND_URL', 'http://localhost:5173')
        return RedirectResponse(
            url=f"{frontend_url}/register?error=oauth_error&message=OAuth setup incomplete. Please use email signup."
        )


@router.get("/callback/{provider}")
async def oauth_callback(
    provider: str,
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Handle OAuth callback from provider
    """
    if provider not in ['google', 'facebook', 'twitter', 'linkedin']:
        raise HTTPException(status_code=400, detail="Unsupported OAuth provider")
    
    try:
        # Get the OAuth client
        client = getattr(oauth, provider)
        
        # Get the access token
        token = await client.authorize_access_token(request)
        
        # Get user info from provider
        if provider == 'google':
            user_data = await oauth_service.get_google_user_info(token['access_token'])
        elif provider == 'facebook':
            user_data = await oauth_service.get_facebook_user_info(token['access_token'])
        elif provider == 'twitter':
            user_data = await oauth_service.get_twitter_user_info(token['access_token'])
        elif provider == 'linkedin':
            user_data = await oauth_service.get_linkedin_user_info(token['access_token'])
        else:
            raise HTTPException(status_code=400, detail="Unsupported provider")
        
        if not user_data:
            raise HTTPException(status_code=400, detail="Failed to fetch user data from provider")
        
        # Normalize user data
        normalized_data = oauth_service.normalize_user_data(provider, user_data)
        
        if not normalized_data.get('email'):
            # For Twitter or if email is not provided
            raise HTTPException(
                status_code=400, 
                detail="Email is required. Please use a provider that shares email or sign up with email."
            )
        
        # Check if user exists
        user = db.query(User).filter(User.email == normalized_data['email']).first()
        
        # Get state to retrieve role
        state = request.query_params.get('state')
        role_from_state = oauth_states.get(state, {}).get('role')
        
        if not user:
            # Create new user
            user = User(
                email=normalized_data['email'],
                full_name=normalized_data['full_name'] or 'User',
                hashed_password='',  # No password for OAuth users
                role=UserRole(role_from_state) if role_from_state else UserRole.INFLUENCER,
                is_verified=True,  # Auto-verify OAuth users
                oauth_provider=provider,
                oauth_provider_id=normalized_data['provider_id']
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        else:
            # Update OAuth info if not set
            if not user.oauth_provider:
                user.oauth_provider = provider
                user.oauth_provider_id = normalized_data['provider_id']
                user.is_verified = True
                db.commit()
        
        # Create access token
        access_token = create_access_token(data={"sub": user.id})
        
        # Clean up state
        if state in oauth_states:
            del oauth_states[state]
        
        # Redirect to frontend with token
        frontend_url = os.getenv('FRONTEND_URL', 'http://localhost:5173')
        return RedirectResponse(
            url=f"{frontend_url}/auth/callback?token={access_token}&provider={provider}"
        )
        
    except Exception as e:
        print(f"OAuth callback error: {e}")
        frontend_url = os.getenv('FRONTEND_URL', 'http://localhost:5173')
        return RedirectResponse(
            url=f"{frontend_url}/login?error=oauth_failed&message={str(e)}"
        )
