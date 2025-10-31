// API Interceptors
// Request and response interceptors for API calls

export const requestInterceptor = (config: any) => {
  // Add auth token to requests
  const token = localStorage.getItem('auth_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
};

export const responseInterceptor = (response: any) => {
  return response;
};

export const errorInterceptor = (error: any) => {
  return Promise.reject(error);
};

export const setupInterceptors = () => {
  // Setup interceptors
};
