// Auth Permissions Utils
// Permission checking functions

export const hasRole = (userRole: string, requiredRole: string): boolean => {
  const roleHierarchy = {
    customer: 1,
    moderator: 2,
    vendor: 3,
    support: 4,
    admin: 5
  };
  
  return roleHierarchy[userRole as keyof typeof roleHierarchy] >= 
         roleHierarchy[requiredRole as keyof typeof roleHierarchy];
};

export const canAccess = (_userRole: string, _resource: string): boolean => {
  // TODO: Implement resource-based permissions
  return true;
};
