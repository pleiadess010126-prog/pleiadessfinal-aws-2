import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { toast } from 'react-hot-toast';
import api from '../services/api';
import FileUpload from '../components/FileUpload';
import './InfluencerProfileWizard.css';

// Step types
interface BasicInfo {
    bio: string;
    specialization: string;
    location: string;
    niches: string[];
    portfolio_url: string;
}

interface SocialInfo {
    instagram_handle: string;
    instagram_followers: number;
    youtube_handle: string;
    youtube_subscribers: number;
    tiktok_handle: string;
    tiktok_followers: number;
}

interface PricingInfo {
    price_per_post_instagram: number;
    price_per_video_youtube: number;
    price_per_video_tiktok: number;
}

const CATEGORIES = [
    'Fashion & Beauty',
    'Tech & Gaming',
    'Food & Cooking',
    'Fitness & Health',
    'Travel & Adventure',
    'Lifestyle',
    'Education',
    'Entertainment',
    'Business & Finance',
    'Art & Photography',
    'Music',
    'Parenting',
    'Sports',
    'Other'
];

const NICHES = [
    'Fashion', 'Beauty', 'Skincare', 'Makeup', 'Tech', 'Gaming', 'Food',
    'Cooking', 'Fitness', 'Health', 'Wellness', 'Travel', 'Adventure',
    'Lifestyle', 'Education', 'Entertainment', 'Comedy', 'Finance',
    'Art', 'Photography', 'Music', 'Dance', 'Parenting', 'Sports', 'DIY'
];

const STEPS = ['Basic Info', 'Social Media', 'Pricing', 'Review'];

const InfluencerProfileWizard = () => {
    const { t } = useTranslation();
    const navigate = useNavigate();
    const [currentStep, setCurrentStep] = useState(0);
    const [loading, setLoading] = useState(false);
    const [submitting, setSubmitting] = useState(false);
    const [fetchingSocial, setFetchingSocial] = useState<string | null>(null);

    // Form data - matching backend model
    const [basicInfo, setBasicInfo] = useState<BasicInfo>({
        bio: '',
        specialization: '',
        location: '',
        niches: [],
        portfolio_url: ''
    });

    const [socialInfo, setSocialInfo] = useState<SocialInfo>({
        instagram_handle: '',
        instagram_followers: 0,
        youtube_handle: '',
        youtube_subscribers: 0,
        tiktok_handle: '',
        tiktok_followers: 0
    });

    const [pricing, setPricing] = useState<PricingInfo>({
        price_per_post_instagram: 1000,
        price_per_video_youtube: 5000,
        price_per_video_tiktok: 2000
    });

    const [profileImage, setProfileImage] = useState<File | null>(null);
    const [profileImagePreview, setProfileImagePreview] = useState<string>('');

    // Check auth on mount
    useEffect(() => {
        const token = localStorage.getItem('access_token');
        if (!token) {
            navigate('/login');
            return;
        }
        loadExistingProfile();
    }, [navigate]);

    const loadExistingProfile = async () => {
        try {
            setLoading(true);
            const response = await api.get('/influencers/profile/me');
            if (response) {
                // Pre-fill form with existing data
                setBasicInfo({
                    bio: response.bio || '',
                    specialization: response.specialization || '',
                    location: response.location || '',
                    niches: response.niches || [],
                    portfolio_url: response.portfolio_url || ''
                });
                setSocialInfo({
                    instagram_handle: response.instagram_handle || '',
                    instagram_followers: response.instagram_followers || 0,
                    youtube_handle: response.youtube_handle || '',
                    youtube_subscribers: response.youtube_subscribers || 0,
                    tiktok_handle: response.tiktok_handle || '',
                    tiktok_followers: response.tiktok_followers || 0
                });
                setPricing({
                    price_per_post_instagram: response.price_per_post_instagram || 1000,
                    price_per_video_youtube: response.price_per_video_youtube || 5000,
                    price_per_video_tiktok: response.price_per_video_tiktok || 2000
                });
            }
        } catch (error) {
            // No existing profile - that's fine
            console.log('No existing profile found');
        } finally {
            setLoading(false);
        }
    };

    // Extract handle from social media URL
    const extractHandleFromUrl = (url: string, platform: 'instagram' | 'youtube' | 'tiktok'): string => {
        try {
            const cleanUrl = url.trim();

            if (platform === 'instagram') {
                // Instagram patterns: instagram.com/username, @username
                const match = cleanUrl.match(/(?:instagram\.com\/|@)([^/?#]+)/i);
                return match ? match[1].replace('@', '') : cleanUrl.replace('@', '');
            } else if (platform === 'youtube') {
                // YouTube patterns: youtube.com/@username, youtube.com/channel/xxx, youtube.com/c/xxx
                const handleMatch = cleanUrl.match(/youtube\.com\/@([^/?#]+)/i);
                if (handleMatch) return handleMatch[1];

                const channelMatch = cleanUrl.match(/youtube\.com\/(?:c|channel)\/([^/?#]+)/i);
                if (channelMatch) return channelMatch[1];

                return cleanUrl.replace('@', '');
            } else if (platform === 'tiktok') {
                // TikTok patterns: tiktok.com/@username, @username
                const match = cleanUrl.match(/(?:tiktok\.com\/|)@?([^/?#]+)/i);
                return match ? match[1].replace('@', '') : cleanUrl.replace('@', '');
            }
            return cleanUrl;
        } catch {
            return url;
        }
    };

    // Fetch profile data from social media URL (simulated with estimates)
    const fetchSocialProfile = async (platform: 'instagram' | 'youtube' | 'tiktok', urlOrHandle: string) => {
        if (!urlOrHandle.trim()) return;

        setFetchingSocial(platform);

        try {
            const handle = extractHandleFromUrl(urlOrHandle, platform);

            // Note: Real implementation would call backend API to fetch actual data
            // For now, we extract the handle and show a success message
            // In production, you'd integrate with social media APIs

            if (platform === 'instagram') {
                setSocialInfo(prev => ({
                    ...prev,
                    instagram_handle: handle,
                }));
                toast.success(`Instagram handle set to @${handle}`);
            } else if (platform === 'youtube') {
                setSocialInfo(prev => ({
                    ...prev,
                    youtube_handle: handle,
                }));
                toast.success(`YouTube handle set to @${handle}`);
            } else if (platform === 'tiktok') {
                setSocialInfo(prev => ({
                    ...prev,
                    tiktok_handle: handle,
                }));
                toast.success(`TikTok handle set to @${handle}`);
            }

            // Show hint about manual follower entry
            toast('Enter your follower count manually for accuracy', { icon: '💡' });

        } catch (error) {
            toast.error('Could not extract handle from URL');
        } finally {
            setFetchingSocial(null);
        }
    };

    const handleNext = () => {
        if (validateCurrentStep()) {
            setCurrentStep(prev => Math.min(prev + 1, STEPS.length - 1));
            window.scrollTo(0, 0);
        }
    };

    const handleBack = () => {
        setCurrentStep(prev => Math.max(prev - 1, 0));
        window.scrollTo(0, 0);
    };

    const validateCurrentStep = (): boolean => {
        switch (currentStep) {
            case 0: // Basic Info
                if (!basicInfo.bio.trim() || basicInfo.bio.length < 20) {
                    toast.error('Please write a bio (at least 20 characters)');
                    return false;
                }
                if (!basicInfo.specialization) {
                    toast.error('Please select a category');
                    return false;
                }
                return true;
            case 1: // Social Media
                const hasSocial = socialInfo.instagram_handle || socialInfo.youtube_handle || socialInfo.tiktok_handle;
                if (!hasSocial) {
                    toast.error('Please add at least one social media account');
                    return false;
                }
                return true;
            case 2: // Pricing
                return true;
            default:
                return true;
        }
    };

    const toggleNiche = (niche: string) => {
        if (basicInfo.niches.includes(niche)) {
            setBasicInfo({
                ...basicInfo,
                niches: basicInfo.niches.filter(n => n !== niche)
            });
        } else if (basicInfo.niches.length < 5) {
            setBasicInfo({
                ...basicInfo,
                niches: [...basicInfo.niches, niche]
            });
        } else {
            toast.error('Maximum 5 niches allowed');
        }
    };

    const handleProfileImageUpload = (files: File[]) => {
        if (files.length > 0) {
            setProfileImage(files[0]);
            const reader = new FileReader();
            reader.onloadend = () => {
                setProfileImagePreview(reader.result as string);
            };
            reader.readAsDataURL(files[0]);
        }
    };

    const handleSubmit = async () => {
        try {
            setSubmitting(true);

            // Prepare the profile data matching backend model
            const profileData = {
                bio: basicInfo.bio,
                specialization: basicInfo.specialization,
                niches: basicInfo.niches,
                portfolio_url: basicInfo.portfolio_url,
                instagram_handle: socialInfo.instagram_handle,
                instagram_followers: socialInfo.instagram_followers,
                youtube_handle: socialInfo.youtube_handle,
                youtube_subscribers: socialInfo.youtube_subscribers,
                tiktok_handle: socialInfo.tiktok_handle,
                tiktok_followers: socialInfo.tiktok_followers,
                price_per_post_instagram: pricing.price_per_post_instagram,
                price_per_video_youtube: pricing.price_per_video_youtube,
                price_per_video_tiktok: pricing.price_per_video_tiktok
            };

            // Create or update profile
            await api.post('/influencers/profile', profileData);

            toast.success('Profile created successfully! 🎉');

            // Redirect to dashboard after 2 seconds
            setTimeout(() => {
                navigate('/dashboard');
            }, 2000);

        } catch (error: any) {
            console.error('Profile creation error:', error);
            const errorMessage = error.response?.data?.detail || 'Failed to create profile. Please try again.';
            toast.error(errorMessage);
        } finally {
            setSubmitting(false);
        }
    };

    if (loading) {
        return (
            <div className="wizard-container">
                <div className="wizard-loading">
                    <div className="spinner"></div>
                    <p>Loading profile...</p>
                </div>
            </div>
        );
    }

    return (
        <div className="wizard-container">
            {/* Progress Header */}
            <div className="wizard-header">
                {/* Header with Logo */}
                <div style={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    marginBottom: '1.5rem',
                    paddingBottom: '1rem',
                    borderBottom: '1px solid var(--border-color)'
                }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', cursor: 'pointer' }}
                        onClick={() => navigate('/')}>
                        <img src="/logo.png" alt="Pleiadess" style={{ height: '48px', width: 'auto' }} />
                        <span className="gradient-text" style={{ fontWeight: '700', fontSize: '1.25rem' }}>Pleiadess</span>
                    </div>
                    <button className="btn-back" onClick={() => navigate(-1)}>
                        ← Back
                    </button>
                </div>
                <h1>✨ Create Your Influencer Profile</h1>
                <p className="wizard-subtitle">
                    Complete your profile to start receiving collaboration requests
                </p>
            </div>

            {/* Step Progress */}
            <div className="wizard-progress">
                {STEPS.map((step, index) => (
                    <div
                        key={step}
                        className={`progress-step ${index === currentStep ? 'active' : ''} ${index < currentStep ? 'completed' : ''}`}
                    >
                        <div className="step-number">
                            {index < currentStep ? '✓' : index + 1}
                        </div>
                        <span className="step-label">{step}</span>
                    </div>
                ))}
            </div>

            {/* Step Content */}
            <div className="wizard-content">
                {/* Step 1: Basic Info */}
                {currentStep === 0 && (
                    <div className="step-content animate-fade-in">
                        <h2>📝 Basic Information</h2>
                        <p className="step-description">Tell brands about yourself</p>

                        {/* Profile Image */}
                        <div className="form-section">
                            <label className="form-label">Profile Photo (Optional)</label>
                            <div className="profile-image-upload">
                                {profileImagePreview ? (
                                    <div className="image-preview">
                                        <img src={profileImagePreview} alt="Profile" />
                                        <button
                                            className="btn-remove-image"
                                            onClick={() => {
                                                setProfileImage(null);
                                                setProfileImagePreview('');
                                            }}
                                        >
                                            ✕
                                        </button>
                                    </div>
                                ) : (
                                    <FileUpload
                                        onFileSelect={(file) => {
                                            setProfileImage(file);
                                            const reader = new FileReader();
                                            reader.onloadend = () => {
                                                setProfileImagePreview(reader.result as string);
                                            };
                                            reader.readAsDataURL(file);
                                        }}
                                        acceptedTypes={['image/jpeg', 'image/png', 'image/webp', 'image/gif']}
                                        maxSizeMB={5}
                                        label="Upload Profile Photo"
                                        icon="📷"
                                    />
                                )}
                            </div>
                        </div>

                        <div className="form-group">
                            <label className="form-label">Bio *</label>
                            <textarea
                                className="form-textarea"
                                placeholder="Tell brands about yourself, your content style, and what makes you unique..."
                                rows={4}
                                value={basicInfo.bio}
                                onChange={(e) => setBasicInfo({ ...basicInfo, bio: e.target.value })}
                            />
                            <span className="char-count">{basicInfo.bio.length}/500</span>
                        </div>

                        <div className="form-group">
                            <label className="form-label">Main Category *</label>
                            <select
                                className="form-select"
                                value={basicInfo.specialization}
                                onChange={(e) => setBasicInfo({ ...basicInfo, specialization: e.target.value })}
                            >
                                <option value="">Select your main niche</option>
                                {CATEGORIES.map(cat => (
                                    <option key={cat} value={cat}>{cat}</option>
                                ))}
                            </select>
                        </div>

                        <div className="form-group">
                            <label className="form-label">Content Niches (Select up to 5)</label>
                            <div className="niche-chips">
                                {NICHES.map(niche => (
                                    <button
                                        key={niche}
                                        type="button"
                                        className={`niche-chip ${basicInfo.niches.includes(niche) ? 'selected' : ''}`}
                                        onClick={() => toggleNiche(niche)}
                                    >
                                        {niche}
                                    </button>
                                ))}
                            </div>
                        </div>

                        <div className="form-group">
                            <label className="form-label">Portfolio URL (Optional)</label>
                            <input
                                type="url"
                                className="form-input"
                                placeholder="https://yourportfolio.com"
                                value={basicInfo.portfolio_url}
                                onChange={(e) => setBasicInfo({ ...basicInfo, portfolio_url: e.target.value })}
                            />
                        </div>
                    </div>
                )}

                {/* Step 2: Social Media */}
                {currentStep === 1 && (
                    <div className="step-content animate-fade-in">
                        <h2>📱 Social Media Accounts</h2>
                        <p className="step-description">Paste your profile URL or enter your handle - we'll extract the details!</p>

                        <div className="social-form-grid">
                            {/* Instagram */}
                            <div className="social-input-group instagram">
                                <div className="social-icon">📸</div>
                                <div className="social-input-wrapper">
                                    <label>Instagram</label>
                                    <div className="social-input-row">
                                        <input
                                            type="text"
                                            placeholder="Paste URL or @username"
                                            value={socialInfo.instagram_handle}
                                            onChange={(e) => setSocialInfo({ ...socialInfo, instagram_handle: e.target.value })}
                                            onBlur={(e) => {
                                                if (e.target.value.includes('instagram.com')) {
                                                    fetchSocialProfile('instagram', e.target.value);
                                                }
                                            }}
                                        />
                                        {fetchingSocial === 'instagram' && <div className="mini-spinner"></div>}
                                    </div>
                                    <div className="follower-input">
                                        <label>Followers</label>
                                        <input
                                            type="number"
                                            placeholder="0"
                                            min="0"
                                            value={socialInfo.instagram_followers || ''}
                                            onChange={(e) => setSocialInfo({ ...socialInfo, instagram_followers: parseInt(e.target.value) || 0 })}
                                        />
                                    </div>
                                </div>
                            </div>

                            {/* YouTube */}
                            <div className="social-input-group youtube">
                                <div className="social-icon">🎬</div>
                                <div className="social-input-wrapper">
                                    <label>YouTube</label>
                                    <div className="social-input-row">
                                        <input
                                            type="text"
                                            placeholder="Paste URL or @channel"
                                            value={socialInfo.youtube_handle}
                                            onChange={(e) => setSocialInfo({ ...socialInfo, youtube_handle: e.target.value })}
                                            onBlur={(e) => {
                                                if (e.target.value.includes('youtube.com')) {
                                                    fetchSocialProfile('youtube', e.target.value);
                                                }
                                            }}
                                        />
                                        {fetchingSocial === 'youtube' && <div className="mini-spinner"></div>}
                                    </div>
                                    <div className="follower-input">
                                        <label>Subscribers</label>
                                        <input
                                            type="number"
                                            placeholder="0"
                                            min="0"
                                            value={socialInfo.youtube_subscribers || ''}
                                            onChange={(e) => setSocialInfo({ ...socialInfo, youtube_subscribers: parseInt(e.target.value) || 0 })}
                                        />
                                    </div>
                                </div>
                            </div>

                            {/* TikTok */}
                            <div className="social-input-group tiktok">
                                <div className="social-icon">🎵</div>
                                <div className="social-input-wrapper">
                                    <label>TikTok</label>
                                    <div className="social-input-row">
                                        <input
                                            type="text"
                                            placeholder="Paste URL or @username"
                                            value={socialInfo.tiktok_handle}
                                            onChange={(e) => setSocialInfo({ ...socialInfo, tiktok_handle: e.target.value })}
                                            onBlur={(e) => {
                                                if (e.target.value.includes('tiktok.com')) {
                                                    fetchSocialProfile('tiktok', e.target.value);
                                                }
                                            }}
                                        />
                                        {fetchingSocial === 'tiktok' && <div className="mini-spinner"></div>}
                                    </div>
                                    <div className="follower-input">
                                        <label>Followers</label>
                                        <input
                                            type="number"
                                            placeholder="0"
                                            min="0"
                                            value={socialInfo.tiktok_followers || ''}
                                            onChange={(e) => setSocialInfo({ ...socialInfo, tiktok_followers: parseInt(e.target.value) || 0 })}
                                        />
                                    </div>
                                </div>
                            </div>
                        </div>

                        <div className="social-hint">
                            <span className="hint-icon">💡</span>
                            <p>
                                <strong>Pro tip:</strong> Paste your full profile URL (e.g., https://instagram.com/yourusername)
                                and we'll automatically extract your handle. Enter follower counts manually for accuracy.
                            </p>
                        </div>
                    </div>
                )}

                {/* Step 3: Pricing */}
                {currentStep === 2 && (
                    <div className="step-content animate-fade-in">
                        <h2>💰 Set Your Rates</h2>
                        <p className="step-description">Set your pricing for brand collaborations (in INR)</p>

                        <div className="pricing-form">
                            <div className="rate-cards">
                                <div className="rate-card">
                                    <div className="rate-icon">📸</div>
                                    <div className="rate-info">
                                        <label>Instagram Post</label>
                                        <div className="price-input">
                                            <span className="currency">₹</span>
                                            <input
                                                type="number"
                                                min="0"
                                                value={pricing.price_per_post_instagram}
                                                onChange={(e) => setPricing({ ...pricing, price_per_post_instagram: parseInt(e.target.value) || 0 })}
                                            />
                                        </div>
                                    </div>
                                </div>

                                <div className="rate-card">
                                    <div className="rate-icon">🎬</div>
                                    <div className="rate-info">
                                        <label>YouTube Video</label>
                                        <div className="price-input">
                                            <span className="currency">₹</span>
                                            <input
                                                type="number"
                                                min="0"
                                                value={pricing.price_per_video_youtube}
                                                onChange={(e) => setPricing({ ...pricing, price_per_video_youtube: parseInt(e.target.value) || 0 })}
                                            />
                                        </div>
                                    </div>
                                </div>

                                <div className="rate-card">
                                    <div className="rate-icon">🎵</div>
                                    <div className="rate-info">
                                        <label>TikTok Video</label>
                                        <div className="price-input">
                                            <span className="currency">₹</span>
                                            <input
                                                type="number"
                                                min="0"
                                                value={pricing.price_per_video_tiktok}
                                                onChange={(e) => setPricing({ ...pricing, price_per_video_tiktok: parseInt(e.target.value) || 0 })}
                                            />
                                        </div>
                                    </div>
                                </div>
                            </div>

                            <div className="pricing-tip">
                                <span>💡</span>
                                <p>Set competitive rates based on your follower count and engagement. You can always negotiate with brands!</p>
                            </div>
                        </div>
                    </div>
                )}

                {/* Step 4: Review */}
                {currentStep === 3 && (
                    <div className="step-content animate-fade-in">
                        <h2>✅ Review Your Profile</h2>
                        <p className="step-description">Make sure everything looks good before submitting</p>

                        <div className="review-sections">
                            <div className="review-section">
                                <h3>📝 Basic Info</h3>
                                <div className="review-details">
                                    <p><strong>Category:</strong> {basicInfo.specialization || 'Not specified'}</p>
                                    <p><strong>Niches:</strong> {basicInfo.niches.length > 0 ? basicInfo.niches.join(', ') : 'None selected'}</p>
                                    {basicInfo.portfolio_url && (
                                        <p><strong>Portfolio:</strong> <a href={basicInfo.portfolio_url} target="_blank" rel="noopener noreferrer">{basicInfo.portfolio_url}</a></p>
                                    )}
                                </div>
                                <p className="review-bio">{basicInfo.bio}</p>
                            </div>

                            <div className="review-section">
                                <h3>📱 Social Media</h3>
                                <div className="review-social">
                                    {socialInfo.instagram_handle && (
                                        <span>📸 @{socialInfo.instagram_handle} ({socialInfo.instagram_followers.toLocaleString()} followers)</span>
                                    )}
                                    {socialInfo.youtube_handle && (
                                        <span>🎬 @{socialInfo.youtube_handle} ({socialInfo.youtube_subscribers.toLocaleString()} subs)</span>
                                    )}
                                    {socialInfo.tiktok_handle && (
                                        <span>🎵 @{socialInfo.tiktok_handle} ({socialInfo.tiktok_followers.toLocaleString()} followers)</span>
                                    )}
                                </div>
                            </div>

                            <div className="review-section">
                                <h3>💰 Pricing</h3>
                                <div className="review-pricing">
                                    <span>📸 Instagram: ₹{pricing.price_per_post_instagram.toLocaleString()}/post</span>
                                    <span>🎬 YouTube: ₹{pricing.price_per_video_youtube.toLocaleString()}/video</span>
                                    <span>🎵 TikTok: ₹{pricing.price_per_video_tiktok.toLocaleString()}/video</span>
                                </div>
                            </div>
                        </div>
                    </div>
                )}
            </div>

            {/* Navigation */}
            <div className="wizard-navigation">
                {currentStep > 0 && (
                    <button
                        className="btn btn-secondary"
                        onClick={handleBack}
                        disabled={submitting}
                    >
                        ← Back
                    </button>
                )}

                <div className="nav-spacer"></div>

                {currentStep < STEPS.length - 1 ? (
                    <button
                        className="btn btn-primary"
                        onClick={handleNext}
                    >
                        Next →
                    </button>
                ) : (
                    <button
                        className="btn btn-primary btn-submit"
                        onClick={handleSubmit}
                        disabled={submitting}
                    >
                        {submitting ? (
                            <>
                                <div className="spinner" style={{ width: '16px', height: '16px' }}></div>
                                Creating Profile...
                            </>
                        ) : (
                            '🚀 Create Profile'
                        )}
                    </button>
                )}
            </div>
        </div>
    );
};

export default InfluencerProfileWizard;
