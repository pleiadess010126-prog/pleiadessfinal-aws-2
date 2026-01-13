import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { toast } from 'react-hot-toast';
import {
    socialAccountService,
    SocialPlatform,
    getSocialPlatformIcon,
    getSocialPlatformColor,
    formatFollowerCount,
    formatEngagementRate,
} from '../services/kycService';
import type { SocialAccount } from '../services/kycService';
import './SocialAccounts.css';

const SocialAccounts = () => {
    const { t } = useTranslation();
    const navigate = useNavigate();
    const [accounts, setAccounts] = useState<SocialAccount[]>([]);
    const [loading, setLoading] = useState(true);
    const [showAddForm, setShowAddForm] = useState(false);
    const [submitting, setSubmitting] = useState(false);

    // Form state
    const [platform, setPlatform] = useState<SocialPlatform>(SocialPlatform.INSTAGRAM);
    const [handle, setHandle] = useState('');
    const [profileUrl, setProfileUrl] = useState('');
    const [followers, setFollowers] = useState('');
    const [engagementRate, setEngagementRate] = useState('');

    useEffect(() => {
        loadAccounts();
    }, []);

    const loadAccounts = async () => {
        try {
            setLoading(true);
            const data = await socialAccountService.getMyAccounts();
            // Ensure accounts is always an array, even if API returns null/undefined
            setAccounts(Array.isArray(data) ? data : []);
        } catch (error: any) {
            // Don't show error on initial load - just show empty state
            console.log('Could not load accounts:', error);
            setAccounts([]);
        } finally {
            setLoading(false);
        }
    };

    const handleAddAccount = async (e: React.FormEvent) => {
        e.preventDefault();

        if (!handle.trim()) {
            toast.error(t('pleaseEnterHandle') || 'Please enter account handle');
            return;
        }

        try {
            setSubmitting(true);
            await socialAccountService.linkAccount({
                platform,
                handle: handle.trim(),
                profile_url: profileUrl.trim() || undefined,
                followers: followers ? parseInt(followers) : 0,
                engagement_rate: engagementRate ? parseFloat(engagementRate) : 0,
            });

            toast.success(t('accountLinked') || 'Account linked successfully! 🎉');

            // Reset form
            setHandle('');
            setProfileUrl('');
            setFollowers('');
            setEngagementRate('');
            setShowAddForm(false);

            // Reload accounts
            await loadAccounts();
        } catch (error: any) {
            toast.error(error.response?.data?.detail || t('failedToLinkAccount') || 'Failed to link account');
        } finally {
            setSubmitting(false);
        }
    };

    const handleUnlink = async (accountId: number) => {
        if (!confirm(t('confirmUnlink') || 'Are you sure you want to unlink this account?')) {
            return;
        }

        try {
            await socialAccountService.unlinkAccount(accountId);
            toast.success(t('accountUnlinked') || 'Account unlinked');
            await loadAccounts();
        } catch (error: any) {
            toast.error(error.response?.data?.detail || t('failedToUnlink') || 'Failed to unlink account');
        }
    };

    if (loading) {
        return (
            <div className="social-container">
                <div className="social-loading">
                    <div className="spinner"></div>
                    <p>{t('loadingAccounts') || 'Loading accounts...'}</p>
                </div>
            </div>
        );
    }

    return (
        <div className="social-container">
            <div className="social-header">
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
                        ← {t('back') || 'Back'}
                    </button>
                </div>
                <h1>📱 {t('socialMediaAccounts') || 'Social Media Accounts'}</h1>
                <p className="social-subtitle">
                    {t('socialSubtitle') || 'Link your social media accounts to showcase your reach'}
                </p>
            </div>

            {/* Add Account Button */}
            {!showAddForm && (
                <button
                    className="btn btn-primary btn-lg add-account-btn"
                    onClick={() => setShowAddForm(true)}
                >
                    ➕ {t('linkNewAccount') || 'Link New Account'}
                </button>
            )}

            {/* Add Account Form */}
            {showAddForm && (
                <div className="add-account-card">
                    <div className="card-header-flex">
                        <h2>{t('linkSocialAccount') || 'Link Social Account'}</h2>
                        <button
                            className="btn-close"
                            onClick={() => setShowAddForm(false)}
                            disabled={submitting}
                        >
                            ✕
                        </button>
                    </div>

                    <form onSubmit={handleAddAccount}>
                        <div className="form-group">
                            <label className="input-label">{t('platform') || 'Platform'}</label>
                            <select
                                className="select platform-select"
                                value={platform}
                                onChange={(e) => setPlatform(e.target.value as SocialPlatform)}
                                disabled={submitting}
                            >
                                {Object.values(SocialPlatform).map((p) => (
                                    <option key={p} value={p}>
                                        {getSocialPlatformIcon(p)} {p.charAt(0).toUpperCase() + p.slice(1)}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="form-group">
                            <label className="input-label">{t('accountHandle') || 'Account Handle'} *</label>
                            <input
                                type="text"
                                className="input"
                                placeholder="@username"
                                value={handle}
                                onChange={(e) => setHandle(e.target.value)}
                                disabled={submitting}
                                required
                            />
                        </div>

                        <div className="form-group">
                            <label className="input-label">
                                {t('profileUrl') || 'Profile URL'} <span className="optional">({t('optional') || 'Optional'})</span>
                            </label>
                            <input
                                type="url"
                                className="input"
                                placeholder="https://..."
                                value={profileUrl}
                                onChange={(e) => setProfileUrl(e.target.value)}
                                disabled={submitting}
                            />
                        </div>

                        <div className="form-row">
                            <div className="form-group">
                                <label className="input-label">
                                    {t('followers') || 'Followers'} <span className="optional">({t('optional') || 'Optional'})</span>
                                </label>
                                <input
                                    type="number"
                                    className="input"
                                    placeholder="0"
                                    value={followers}
                                    onChange={(e) => setFollowers(e.target.value)}
                                    disabled={submitting}
                                    min="0"
                                />
                            </div>

                            <div className="form-group">
                                <label className="input-label">
                                    {t('engagementRate') || 'Engagement Rate'} (%) <span className="optional">({t('optional') || 'Optional'})</span>
                                </label>
                                <input
                                    type="number"
                                    className="input"
                                    placeholder="0.0"
                                    value={engagementRate}
                                    onChange={(e) => setEngagementRate(e.target.value)}
                                    disabled={submitting}
                                    min="0"
                                    max="100"
                                    step="0.1"
                                />
                            </div>
                        </div>

                        <div className="form-actions">
                            <button
                                type="button"
                                className="btn btn-secondary"
                                onClick={() => setShowAddForm(false)}
                                disabled={submitting}
                            >
                                {t('cancel') || 'Cancel'}
                            </button>
                            <button
                                type="submit"
                                className="btn btn-primary"
                                disabled={submitting}
                            >
                                {submitting ? (
                                    <>
                                        <div className="spinner" style={{ width: '16px', height: '16px', borderWidth: '2px' }}></div>
                                        {t('linking') || 'Linking...'}
                                    </>
                                ) : (
                                    <>🔗 {t('linkAccount') || 'Link Account'}</>
                                )}
                            </button>
                        </div>
                    </form>
                </div>
            )}

            {/* Accounts List */}
            <div className="accounts-section">
                <h2>{t('linkedAccounts') || 'Linked Accounts'} ({accounts.length})</h2>

                {accounts.length === 0 ? (
                    <div className="empty-state">
                        <div className="empty-icon">📱</div>
                        <p>{t('noAccounts') || 'No accounts linked yet'}</p>
                        <p className="empty-hint">{t('linkFirstAccount') || 'Link your first social media account above'}</p>
                    </div>
                ) : (
                    <div className="accounts-grid">
                        {accounts.map((account) => (
                            <div
                                key={account.id}
                                className="account-card"
                                style={{ borderColor: getSocialPlatformColor(account.platform) }}
                            >
                                <div className="account-header">
                                    <div
                                        className="account-icon"
                                        style={{ background: getSocialPlatformColor(account.platform) }}
                                    >
                                        {getSocialPlatformIcon(account.platform)}
                                    </div>
                                    <div className="account-info">
                                        <h3>{account.platform.charAt(0).toUpperCase() + account.platform.slice(1)}</h3>
                                        <p className="account-handle">{account.handle}</p>
                                    </div>
                                    {account.is_verified && (
                                        <span className="verified-badge" title="Platform verified">
                                            ✓
                                        </span>
                                    )}
                                </div>

                                <div className="account-stats">
                                    <div className="stat">
                                        <div className="stat-value">{formatFollowerCount(account.followers)}</div>
                                        <div className="stat-label">{t('followers') || 'Followers'}</div>
                                    </div>
                                    <div className="stat">
                                        <div className="stat-value">{formatEngagementRate(account.engagement_rate)}</div>
                                        <div className="stat-label">{t('engagement') || 'Engagement'}</div>
                                    </div>
                                </div>

                                {account.profile_url && (
                                    <a
                                        href={account.profile_url}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="account-link"
                                    >
                                        🔗 {t('viewProfile') || 'View Profile'}
                                    </a>
                                )}

                                <div className="account-footer">
                                    <span className="account-date">
                                        {t('linked') || 'Linked'}: {new Date(account.created_at).toLocaleDateString()}
                                    </span>
                                    <button
                                        className="btn-unlink"
                                        onClick={() => handleUnlink(account.id)}
                                    >
                                        🔓 {t('unlink') || 'Unlink'}
                                    </button>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default SocialAccounts;
