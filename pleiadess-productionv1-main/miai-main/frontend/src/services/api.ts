import axios, { AxiosError } from 'axios';
import type { AxiosInstance, InternalAxiosRequestConfig } from 'axios';
import type { AuthResponse, LoginCredentials, RegisterData, User, UserUpdate } from '../types';

const API_URL = import.meta.env.VITE_API_URL || '/api/v1';

class ApiClient {
    private client: AxiosInstance;

    constructor() {
        this.client = axios.create({
            baseURL: API_URL,
            headers: {
                'Content-Type': 'application/json',
            },
        });

        // Request interceptor to add auth token
        this.client.interceptors.request.use(
            (config: InternalAxiosRequestConfig) => {
                const token = localStorage.getItem('access_token');
                if (token && config.headers) {
                    config.headers.Authorization = `Bearer ${token}`;
                }
                return config;
            },
            (error) => Promise.reject(error)
        );

        // Response interceptor for error handling
        this.client.interceptors.response.use(
            (response) => response,
            (error: AxiosError) => {
                // Log the error for debugging but don't auto-redirect
                // Let each page/component handle 401 errors themselves
                // This prevents unexpected redirects when APIs fail

                // Only log, don't redirect automatically
                if (error.response?.status === 401) {
                    console.log('API 401 Unauthorized for:', error.config?.url);
                }

                return Promise.reject(error);
            }
        );
    }

    // Authentication endpoints
    async register(data: RegisterData): Promise<AuthResponse> {
        const response = await this.client.post<AuthResponse>('/auth/register', data);
        return response.data;
    }

    async login(credentials: LoginCredentials): Promise<AuthResponse> {
        const response = await this.client.post<AuthResponse>('/auth/login/json', credentials);
        return response.data;
    }

    async getCurrentUser(): Promise<User> {
        const response = await this.client.get<User>('/auth/me');
        return response.data;
    }

    async updateUser(data: UserUpdate): Promise<User> {
        const response = await this.client.put<User>('/users/me', data);
        return response.data;
    }

    async updateLanguage(language: string): Promise<void> {
        await this.client.post('/users/me/language', { language });
    }

    // 2FA endpoints
    async setup2FA(): Promise<{ secret: string; qr_code_url: string }> {
        const response = await this.client.post('/auth/2fa/setup');
        return response.data;
    }

    async enable2FA(code: string): Promise<void> {
        await this.client.post('/auth/2fa/enable', { code });
    }

    async verify2FA(code: string): Promise<void> {
        await this.client.post('/auth/2fa/verify', { code });
    }

    async disable2FA(code: string): Promise<void> {
        await this.client.post('/auth/2fa/disable', { code });
    }

    // Influencer endpoints
    async getInfluencerProfile(userId?: number): Promise<any> {
        const url = userId ? `/influencers/${userId}` : '/influencers/profile/me';
        const response = await this.client.get(url);
        return response.data;
    }

    async createInfluencerProfile(data: any): Promise<any> {
        const response = await this.client.post('/influencers/profile', data);
        return response.data;
    }

    async searchInfluencers(params: {
        specialization?: string;
        min_followers?: number;
        max_price?: number;
        verified_only?: boolean;
        skip?: number;
        limit?: number;
    }): Promise<any[]> {
        const response = await this.client.get('/influencers/search', { params });
        return response.data;
    }

    // Advertiser endpoints
    async getAdvertiserProfile(userId?: number): Promise<any> {
        const url = userId ? `/advertisers/${userId}` : '/advertisers/profile/me';
        const response = await this.client.get(url);
        return response.data;
    }

    async createAdvertiserProfile(data: any): Promise<any> {
        const response = await this.client.post('/advertisers/profile', data);
        return response.data;
    }

    // Generic GET request
    async get<T = any>(url: string, config?: any): Promise<T> {
        const response = await this.client.get<T>(url, config);
        return response.data;
    }

    // Generic POST request
    async post<T = any>(url: string, data?: any, config?: any): Promise<T> {
        const response = await this.client.post<T>(url, data, config);
        return response.data;
    }

    // Generic PUT request
    async put<T = any>(url: string, data?: any, config?: any): Promise<T> {
        const response = await this.client.put<T>(url, data, config);
        return response.data;
    }

    // Generic DELETE request
    async delete<T = any>(url: string, config?: any): Promise<T> {
        const response = await this.client.delete<T>(url, config);
        return response.data;
    }
}

export const apiClient = new ApiClient();
export default apiClient;
