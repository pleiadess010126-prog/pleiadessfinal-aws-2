import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { toast } from 'react-hot-toast';
import api from '../services/api';
import './SmartMatch.css';

interface DropdownOption {
    value: string;
    label: string;
}

interface AIOptions {
    industries: DropdownOption[];
    budget_options: DropdownOption[];
    audience_options: DropdownOption[];
}

interface MatchedInfluencer {
    id: number;
    user_id: number;
    match_score: number;
    match_reasons: string[];
    bio: string;
    specialization: string;
    niches: string[];
    city: string;
    state: string;
    instagram_handle: string;
    instagram_followers: number;
    youtube_handle: string;
    youtube_subscribers: number;
    tiktok_handle: string;
    tiktok_followers: number;
    instagram_engagement_rate: number;
    youtube_engagement_rate: number;
    tiktok_engagement_rate: number;
    audience_gender: {
        male: number;
        female: number;
    };
    audience_age: {
        [key: string]: number;
    };
    price_per_post_instagram: number;
    price_per_video_youtube: number;
    price_per_video_tiktok: number;
    average_rating: number;
    total_campaigns_completed: number;
    has_verification_badge: boolean;
}

const SmartMatch = () => {
    const { t } = useTranslation();
    const navigate = useNavigate();

    // Options from API
    const [options, setOptions] = useState<AIOptions | null>(null);

    // Form state
    const [industry, setIndustry] = useState('');
    const [description, setDescription] = useState('');
    const [budgetRange, setBudgetRange] = useState('');
    const [audienceSize, setAudienceSize] = useState('');
    const [preferredCity, setPreferredCity] = useState('');

    // Results state
    const [results, setResults] = useState<MatchedInfluencer[]>([]);
    const [loading, setLoading] = useState(false);
    const [hasSearched, setHasSearched] = useState(false);
    const [totalAnalyzed, setTotalAnalyzed] = useState(0);

    // Selection state
    const [selectedInfluencers, setSelectedInfluencers] = useState<Set<number>>(new Set());
    const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid');

    useEffect(() => {
        loadOptions();
    }, []);

    const loadOptions = async () => {
        try {
            const data = await api.get('/influencers/ai/options');
            setOptions(data);
        } catch (err) {
            console.error('Failed to load options:', err);
            toast.error('Failed to load filter options');
        }
    };

    const handleSearch = async (e: React.FormEvent) => {
        e.preventDefault();

        if (!industry) {
            toast.error('Please select your industry');
            return;
        }

        if (!description.trim()) {
            toast.error('Please describe your campaign requirements');
            return;
        }

        try {
            setLoading(true);
            setHasSearched(true);

            const response = await api.post('/influencers/ai/recommend', {
                industry,
                description,
                budget_range: budgetRange || null,
                audience_size: audienceSize || null,
                preferred_city: preferredCity || null,
            });

            setResults(response.recommendations || []);
            setTotalAnalyzed(response.total_analyzed || 0);

            if (response.recommendations?.length > 0) {
                toast.success(`Found ${response.recommendations.length} matching influencers!`);
            } else {
                toast('No perfect matches found. Try adjusting your criteria.', { icon: '🔍' });
            }
        } catch (err: any) {
            console.error('AI search error:', err);
            toast.error('Failed to get recommendations');
        } finally {
            setLoading(false);
        }
    };

    const toggleSelection = (userId: number) => {
        const newSelection = new Set(selectedInfluencers);
        if (newSelection.has(userId)) {
            newSelection.delete(userId);
        } else {
            newSelection.add(userId);
        }
        setSelectedInfluencers(newSelection);
    };

    const handleProceed = () => {
        if (selectedInfluencers.size === 0) {
            toast.error('Please select at least one influencer');
            return;
        }

        // Store selected influencers and navigate to campaign creation
        const selectedIds = Array.from(selectedInfluencers);
        localStorage.setItem('selectedInfluencers', JSON.stringify(selectedIds));
        toast.success(`${selectedIds.length} influencer(s) selected!`);
        navigate('/create-campaign');
    };

    const formatNumber = (num: number) => {
        if (num >= 1000000) return `${(num / 1000000).toFixed(1)}M`;
        if (num >= 1000) return `${(num / 1000).toFixed(1)}K`;
        return num.toString();
    };

    const formatPrice = (price: number) => {
        if (!price) return 'Contact for pricing';
        return `₹${price.toLocaleString('en-IN')}`;
    };

    const getMatchScoreColor = (score: number) => {
        if (score >= 80) return 'excellent';
        if (score >= 60) return 'good';
        if (score >= 40) return 'fair';
        return 'low';
    };

    const getBestEngagementRate = (influencer: MatchedInfluencer) => {
        return Math.max(
            influencer.instagram_engagement_rate || 0,
            influencer.youtube_engagement_rate || 0,
            influencer.tiktok_engagement_rate || 0
        );
    };

    return (
        <div className="smart-match-container">
            {/* Header */}
            <div className="smart-match-header">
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
                <h1>🤖 AI Smart Match</h1>
                <p className="subtitle">
                    Tell us about your business and campaign - our AI will find the perfect influencers for you
                </p>
            </div>

            {/* AI Search Form */}
            <div className="smart-form-card">
                <form onSubmit={handleSearch}>
                    <div className="form-section">
                        <h3>📋 About Your Business</h3>

                        <div className="form-group">
                            <label className="form-label">
                                Your Industry <span className="required">*</span>
                            </label>
                            <select
                                className="form-select"
                                value={industry}
                                onChange={(e) => setIndustry(e.target.value)}
                                required
                            >
                                <option value="">Select your industry...</option>
                                {options?.industries.map((opt) => (
                                    <option key={opt.value} value={opt.value}>
                                        {opt.label}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="form-group">
                            <label className="form-label">
                                Describe Your Campaign <span className="required">*</span>
                            </label>
                            <textarea
                                className="form-textarea"
                                placeholder="Tell us about your product/service and what you want to achieve. For example: 'We are launching a new fitness app targeting young professionals. We need influencers who can create engaging workout content and promote healthy lifestyle apps.'"
                                value={description}
                                onChange={(e) => setDescription(e.target.value)}
                                rows={4}
                                required
                            />
                            <span className="form-hint">
                                💡 The more details you provide, the better our AI can match you with the right influencers
                            </span>
                        </div>
                    </div>

                    <div className="form-section">
                        <h3>🎯 Preferences (Optional)</h3>

                        <div className="form-grid">
                            <div className="form-group">
                                <label className="form-label">Budget Range</label>
                                <select
                                    className="form-select"
                                    value={budgetRange}
                                    onChange={(e) => setBudgetRange(e.target.value)}
                                >
                                    <option value="">Any budget</option>
                                    {options?.budget_options.map((opt) => (
                                        <option key={opt.value} value={opt.value}>
                                            {opt.label}
                                        </option>
                                    ))}
                                </select>
                            </div>

                            <div className="form-group">
                                <label className="form-label">Influencer Size</label>
                                <select
                                    className="form-select"
                                    value={audienceSize}
                                    onChange={(e) => setAudienceSize(e.target.value)}
                                >
                                    <option value="">Any size</option>
                                    {options?.audience_options.map((opt) => (
                                        <option key={opt.value} value={opt.value}>
                                            {opt.label}
                                        </option>
                                    ))}
                                </select>
                            </div>

                            <div className="form-group">
                                <label className="form-label">📍 Preferred City</label>
                                <input
                                    type="text"
                                    className="form-input"
                                    placeholder="e.g., Chennai, Coimbatore"
                                    value={preferredCity}
                                    onChange={(e) => setPreferredCity(e.target.value)}
                                />
                            </div>
                        </div>
                    </div>

                    <button type="submit" className="btn btn-primary btn-lg btn-submit" disabled={loading}>
                        {loading ? (
                            <>
                                <div className="spinner"></div>
                                AI is finding matches...
                            </>
                        ) : (
                            <>🔮 Find My Perfect Influencers</>
                        )}
                    </button>
                </form>
            </div>

            {/* Results Section */}
            {hasSearched && (
                <div className="results-section">
                    <div className="results-header">
                        <div className="results-title-row">
                            <h2>
                                🎯 AI Recommendations
                                {results.length > 0 && (
                                    <span className="results-count">({results.length} of {totalAnalyzed} analyzed)</span>
                                )}
                            </h2>

                            {/* View Toggle */}
                            <div className="view-toggle">
                                <button
                                    className={`toggle-btn ${viewMode === 'grid' ? 'active' : ''}`}
                                    onClick={() => setViewMode('grid')}
                                    title="Grid View"
                                >
                                    ⊞ Grid
                                </button>
                                <button
                                    className={`toggle-btn ${viewMode === 'list' ? 'active' : ''}`}
                                    onClick={() => setViewMode('list')}
                                    title="List View"
                                >
                                    ☰ List
                                </button>
                            </div>
                        </div>

                        {selectedInfluencers.size > 0 && (
                            <button className="btn btn-success btn-proceed" onClick={handleProceed}>
                                ✓ Proceed with {selectedInfluencers.size} selected
                            </button>
                        )}
                    </div>

                    {loading ? (
                        <div className="loading-state">
                            <div className="ai-loading">
                                <div className="spinner large"></div>
                                <p>🤖 Analyzing {totalAnalyzed || 'all'} influencers...</p>
                                <p className="loading-hint">Matching your requirements with our database</p>
                            </div>
                        </div>
                    ) : results.length === 0 ? (
                        <div className="empty-state">
                            <div className="empty-icon">🔍</div>
                            <p>No matching influencers found</p>
                            <p className="empty-hint">Try adjusting your industry or description</p>
                        </div>
                    ) : viewMode === 'list' ? (
                        /* LIST VIEW */
                        <div className="results-list">
                            <table className="results-table">
                                <thead>
                                    <tr>
                                        <th style={{ width: '50px' }}>✓</th>
                                        <th style={{ width: '50px' }}>Rank</th>
                                        <th>Influencer</th>
                                        <th>Match Score</th>
                                        <th>Social Reach</th>
                                        <th>Engagement</th>
                                        <th>Price From</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {results.map((influencer, index) => (
                                        <tr
                                            key={influencer.id}
                                            className={selectedInfluencers.has(influencer.user_id) ? 'selected' : ''}
                                        >
                                            <td>
                                                <input
                                                    type="checkbox"
                                                    checked={selectedInfluencers.has(influencer.user_id)}
                                                    onChange={() => toggleSelection(influencer.user_id)}
                                                    className="row-checkbox"
                                                />
                                            </td>
                                            <td>
                                                <span className="rank-badge-small">#{index + 1}</span>
                                            </td>
                                            <td>
                                                <div className="table-influencer-info">
                                                    <div className="table-avatar">
                                                        {influencer.specialization?.charAt(0) || '?'}
                                                    </div>
                                                    <div>
                                                        <div className="table-name">
                                                            {influencer.specialization || 'Creator'}
                                                            {influencer.has_verification_badge && <span className="verified">✓</span>}
                                                        </div>
                                                        <div className="table-location">📍 {influencer.city || 'India'}</div>
                                                    </div>
                                                </div>
                                            </td>
                                            <td>
                                                <span className={`match-badge ${getMatchScoreColor(influencer.match_score)}`}>
                                                    {Math.round(influencer.match_score)}%
                                                </span>
                                            </td>
                                            <td>
                                                <div className="table-social">
                                                    {influencer.instagram_followers > 0 && <div>📸 {formatNumber(influencer.instagram_followers)}</div>}
                                                    {influencer.youtube_subscribers > 0 && <div>🎬 {formatNumber(influencer.youtube_subscribers)}</div>}
                                                    {influencer.tiktok_followers > 0 && <div>🎵 {formatNumber(influencer.tiktok_followers)}</div>}
                                                </div>
                                            </td>
                                            <td>
                                                <span className="engagement-badge">
                                                    {getBestEngagementRate(influencer).toFixed(1)}%
                                                </span>
                                            </td>
                                            <td>
                                                <span className="price-badge">
                                                    {formatPrice(Math.min(
                                                        influencer.price_per_post_instagram || Infinity,
                                                        influencer.price_per_video_youtube || Infinity,
                                                        influencer.price_per_video_tiktok || Infinity
                                                    ) === Infinity ? 0 : Math.min(
                                                        influencer.price_per_post_instagram || Infinity,
                                                        influencer.price_per_video_youtube || Infinity,
                                                        influencer.price_per_video_tiktok || Infinity
                                                    ))}
                                                </span>
                                            </td>
                                            <td>
                                                <button
                                                    className="btn btn-primary btn-sm"
                                                    onClick={() => navigate(`/influencer/${influencer.user_id}`)}
                                                >
                                                    View →
                                                </button>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    ) : (
                        /* GRID VIEW */
                        <div className="results-grid">
                            {results.map((influencer, index) => (
                                <div
                                    key={influencer.id}
                                    className={`result-card ${selectedInfluencers.has(influencer.user_id) ? 'selected' : ''}`}
                                    onClick={() => toggleSelection(influencer.user_id)}
                                >
                                    {/* Rank Badge */}
                                    <div className="rank-badge">#{index + 1}</div>

                                    {/* Selection Checkbox */}
                                    <div className="selection-check">
                                        {selectedInfluencers.has(influencer.user_id) ? '✓' : ''}
                                    </div>

                                    {/* Match Score */}
                                    <div className={`match-score ${getMatchScoreColor(influencer.match_score)}`}>
                                        <span className="score-value">{Math.round(influencer.match_score)}%</span>
                                        <span className="score-label">Match</span>
                                    </div>

                                    {/* Influencer Info */}
                                    <div className="influencer-main">
                                        <div className="influencer-avatar">
                                            {influencer.specialization?.charAt(0) || '?'}
                                        </div>
                                        <div className="influencer-details">
                                            <h4>
                                                {influencer.specialization || 'Creator'}
                                                {influencer.has_verification_badge && <span className="verified">✓</span>}
                                            </h4>
                                            <span className="location">
                                                📍 {influencer.city || 'Tamil Nadu'}, {influencer.state || 'India'}
                                            </span>
                                        </div>
                                    </div>

                                    {/* Match Reasons */}
                                    <div className="match-reasons">
                                        {influencer.match_reasons.map((reason, idx) => (
                                            <span key={idx} className="reason-tag">✨ {reason}</span>
                                        ))}
                                    </div>

                                    {/* Social Stats */}
                                    <div className="social-stats">
                                        {influencer.instagram_followers > 0 && (
                                            <div className="stat instagram">
                                                <span className="icon">📸</span>
                                                <span className="value">{formatNumber(influencer.instagram_followers)}</span>
                                                {influencer.instagram_engagement_rate > 0 && (
                                                    <span className="eng-rate">{influencer.instagram_engagement_rate.toFixed(1)}%</span>
                                                )}
                                            </div>
                                        )}
                                        {influencer.youtube_subscribers > 0 && (
                                            <div className="stat youtube">
                                                <span className="icon">🎬</span>
                                                <span className="value">{formatNumber(influencer.youtube_subscribers)}</span>
                                                {influencer.youtube_engagement_rate > 0 && (
                                                    <span className="eng-rate">{influencer.youtube_engagement_rate.toFixed(1)}%</span>
                                                )}
                                            </div>
                                        )}
                                        {influencer.tiktok_followers > 0 && (
                                            <div className="stat tiktok">
                                                <span className="icon">🎵</span>
                                                <span className="value">{formatNumber(influencer.tiktok_followers)}</span>
                                                {influencer.tiktok_engagement_rate > 0 && (
                                                    <span className="eng-rate">{influencer.tiktok_engagement_rate.toFixed(1)}%</span>
                                                )}
                                            </div>
                                        )}
                                    </div>

                                    {/* Engagement Highlight */}
                                    <div className="engagement-highlight">
                                        <div className="eng-icon">📈</div>
                                        <div className="eng-info">
                                            <span className="eng-label">Best Engagement</span>
                                            <span className="eng-value">{getBestEngagementRate(influencer).toFixed(1)}%</span>
                                        </div>
                                    </div>

                                    {/* Audience Demographics */}
                                    {influencer.audience_gender && (
                                        <div className="audience-demo">
                                            <div className="demo-row">
                                                <span className="demo-title">👥 Audience</span>
                                                <div className="gender-pills">
                                                    <span className="gender-pill male">♂ {influencer.audience_gender.male?.toFixed(0)}%</span>
                                                    <span className="gender-pill female">♀ {influencer.audience_gender.female?.toFixed(0)}%</span>
                                                </div>
                                            </div>
                                            {influencer.audience_age && Object.keys(influencer.audience_age).length > 0 && (
                                                <div className="age-chips">
                                                    {Object.entries(influencer.audience_age)
                                                        .sort(([a], [b]) => a.localeCompare(b))
                                                        .slice(0, 3)
                                                        .map(([ageGroup, percent]) => (
                                                            <span key={ageGroup} className="age-chip">{ageGroup}: {(percent as number).toFixed(0)}%</span>
                                                        ))}
                                                </div>
                                            )}
                                        </div>
                                    )}

                                    {/* Pricing */}
                                    <div className="pricing-info">
                                        <span className="price-label">Starting at</span>
                                        <span className="price-value">
                                            {formatPrice(Math.min(
                                                influencer.price_per_post_instagram || Infinity,
                                                influencer.price_per_video_youtube || Infinity,
                                                influencer.price_per_video_tiktok || Infinity
                                            ) === Infinity ? 0 : Math.min(
                                                influencer.price_per_post_instagram || Infinity,
                                                influencer.price_per_video_youtube || Infinity,
                                                influencer.price_per_video_tiktok || Infinity
                                            ))}
                                        </span>
                                    </div>

                                    {/* Actions */}
                                    <div className="card-actions">
                                        <button
                                            className="btn btn-outline btn-sm"
                                            onClick={(e) => {
                                                e.stopPropagation();
                                                navigate(`/influencer/${influencer.user_id}`);
                                            }}
                                        >
                                            View Profile
                                        </button>
                                    </div>
                                </div>
                            ))}
                        </div>
                    )
                    }
                </div >
            )}
        </div >
    );
};

export default SmartMatch;
