import { useState } from 'react';

export const useCart = () => {
  const [items] = useState([]);
  return { items };
};
