import { useState } from 'react';

export const useAuth = () => {
  const [isAuthenticated] = useState(false);
  const [user] = useState(null);
  const [loading] = useState(false);

  return {
    isAuthenticated,
    user,
    loading,
    login: () => {},
    logout: () => {},
    register: () => {}
  };
};

export default useAuth;
