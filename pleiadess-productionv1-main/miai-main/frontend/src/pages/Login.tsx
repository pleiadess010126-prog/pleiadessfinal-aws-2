import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useAuthStore } from '../store/authStore';
import './Login.css';

const Login: React.FC = () => {
    const { t } = useTranslation();
    const navigate = useNavigate();
    const { login, isLoading } = useAuthStore();

    useEffect(() => {
        document.title = 'Login | Pleiadess - Creator Connect';
        const meta = document.querySelector('meta[name="description"]');
        if (meta) meta.setAttribute('content', 'Sign in to your Pleiadess account to manage your campaigns or creator profile.');
    }, []);

    const [formData, setFormData] = useState({
        email: '',
        password: '',
    });

    const [errors, setErrors] = useState<any>({});

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData({ ...formData, [name]: value });
        if (errors[name]) {
            setErrors({ ...errors, [name]: '' });
        }
    };

    const validate = () => {
        const newErrors: any = {};
        if (!formData.email) {
            newErrors.email = t('emailRequired');
        } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
            newErrors.email = t('invalidEmail');
        }
        if (!formData.password) {
            newErrors.password = t('passwordRequired');
        }
        return newErrors;
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        const newErrors = validate();
        if (Object.keys(newErrors).length > 0) {
            setErrors(newErrors);
            return;
        }

        try {
            await login(formData);
            navigate('/dashboard');
        } catch (error) {
            console.error('Login error:', error);
        }
    };

    return (
        <div className="login-v2-page">
            <div className="login-v2-bg">
                <div className="v2-blob v2-blob-1"></div>
                <div className="v2-blob v2-blob-2"></div>
            </div>

            <div className="login-v2-container">
                <header className="login-v2-header">
                    <Link to="/" className="v2-brand">
                        <img src="/logo.png" alt="Pleiadess" style={{ height: '64px', width: 'auto', marginRight: '8px' }} />
                        <span className="v2-brand-text">Pleiadess</span>
                    </Link>
                </header>

                <main className="login-v2-main animate-fade-in">
                    <div className="login-v2-card glass">
                        <div className="v2-card-head">
                            <h2>Welcome <span className="v2-highlight">Back!</span></h2>
                            <p>Enter your details to stay connected.</p>
                        </div>

                        <form onSubmit={handleSubmit} className="v2-form">
                            <div className="v2-input-group">
                                <label htmlFor="email">{t('email')}</label>
                                <div className="v2-input-wrapper">
                                    <input
                                        type="email"
                                        id="email"
                                        name="email"
                                        value={formData.email}
                                        onChange={handleChange}
                                        className={errors.email ? 'v2-error' : ''}
                                        placeholder="name@example.com"
                                        disabled={isLoading}
                                    />
                                    <span className="v2-input-focus"></span>
                                </div>
                                {errors.email && <span className="v2-error-msg">{errors.email}</span>}
                            </div>

                            <div className="v2-input-group">
                                <div className="v2-label-row">
                                    <label htmlFor="password">{t('password')}</label>
                                    <Link to="/forgot-password">{t('forgotPassword')}</Link>
                                </div>
                                <div className="v2-input-wrapper">
                                    <input
                                        type="password"
                                        id="password"
                                        name="password"
                                        value={formData.password}
                                        onChange={handleChange}
                                        className={errors.password ? 'v2-error' : ''}
                                        placeholder="••••••••"
                                        disabled={isLoading}
                                    />
                                    <span className="v2-input-focus"></span>
                                </div>
                                {errors.password && <span className="v2-error-msg">{errors.password}</span>}
                            </div>

                            <button type="submit" className="v2-btn-primary" disabled={isLoading}>
                                {isLoading ? <div className="v2-spinner"></div> : t('login')}
                            </button>
                        </form>

                        <div className="v2-card-footer">
                            <p>
                                {t('dontHaveAccount')}{' '}
                                <Link to="/register">{t('signUp')}</Link>
                            </p>
                        </div>
                    </div>
                </main>

                <footer className="login-v2-footer">
                    <p>© 2025 Pleiadess. Empowering Creators.</p>
                </footer>
            </div>
        </div>
    );
};

export default Login;
