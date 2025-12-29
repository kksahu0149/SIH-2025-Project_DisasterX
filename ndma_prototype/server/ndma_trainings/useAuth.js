import { useState, useEffect } from 'react';
import { getCurrentUser } from '../services/api';

export default function useAuth() {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const token = localStorage.getItem('access_token');
        if (token) {
            getCurrentUser()
                .then(response => {
                    setUser(response.data);
                    setLoading(false);
                })
                .catch(() => {
                    localStorage.removeItem('access_token');
                    setLoading(false);
                });
        } else {
            setLoading(false);
        }
    }, []);

    return { user, loading };
}