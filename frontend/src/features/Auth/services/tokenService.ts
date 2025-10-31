// Token Service
// Handles JWT token management

const tokenService = {
  getToken: () => {
    return localStorage.getItem('auth_token');
  },
  
  setToken: (_token: string) => {
    localStorage.setItem('auth_token', _token);
  },
  
  removeToken: () => {
    localStorage.removeItem('auth_token');
  },
  
  isTokenValid: (_token: string) => {
    // TODO: Implement token validation
    return true;
  }
};

export default tokenService;
