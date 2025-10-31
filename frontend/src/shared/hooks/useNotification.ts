// Notification Hook
// Custom hook for managing notifications

import { useState, useCallback } from 'react'
import { notification } from 'antd'
import { Notification } from '../types/common.types'

export const useNotification = () => {
  const [notifications, setNotifications] = useState<Notification[]>([])

  const showNotification = useCallback((notificationData: Omit<Notification, 'id' | 'timestamp'>) => {
    const id = Math.random().toString(36).substr(2, 9)
    const newNotification: Notification = {
      ...notificationData,
      id,
      timestamp: new Date().toISOString()
    }

    // Add to local state
    setNotifications(prev => [...prev, newNotification])

    // Show Ant Design notification
    notification[notificationData.type]({
      message: notificationData.title,
      description: notificationData.message,
      duration: notificationData.duration || 4.5,
      placement: 'topRight'
    })

    return id
  }, [])

  const hideNotification = useCallback((id: string) => {
    setNotifications(prev => prev.filter(n => n.id !== id))
  }, [])

  const clearNotifications = useCallback(() => {
    setNotifications([])
  }, [])

  return {
    notifications,
    showNotification,
    hideNotification,
    clearNotifications
  }
}
