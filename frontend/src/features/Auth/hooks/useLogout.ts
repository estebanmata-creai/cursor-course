import { useState } from 'react';

export const useLogout = () => {
  const [loading, setLoading] = useState(false);

  const logout = async () => {
    setLoading(true);
    // TODO: Implement logout logic
    setLoading(false);
  };

  return { logout, loading };
};

export default useLogout;
