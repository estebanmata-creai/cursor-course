import { useState } from 'react';

export const useLogin = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const login = async (_credentials: any) => {
    setLoading(true);
    setError(null);
    // TODO: Implement login logic
    setLoading(false);
  };

  return { login, loading, error };
};

export default useLogin;
