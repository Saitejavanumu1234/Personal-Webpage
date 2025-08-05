// API service functions
const API_BASE_URL = process.env.REACT_APP_BACKEND_URL + '/api';

// Helper function for making API requests
async function apiRequest(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;
  const config = {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  };

  try {
    const response = await fetch(url, config);
    const data = await response.json();
    
    if (!response.ok) {
      throw new Error(data.message || `HTTP error! status: ${response.status}`);
    }
    
    return data;
  } catch (error) {
    console.error('API request failed:', error);
    throw error;
  }
}

// Newsletter API
export const newsletterApi = {
  subscribe: async (email) => {
    return apiRequest('/newsletter/subscribe', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  },
  
  getSubscriberCount: async () => {
    return apiRequest('/newsletter/subscribers/count');
  },
};

// Contact API  
export const contactApi = {
  submit: async (contactData) => {
    return apiRequest('/contact', {
      method: 'POST',
      body: JSON.stringify(contactData),
    });
  },
};

// Blog API
export const blogApi = {
  getPosts: async (params = {}) => {
    const queryParams = new URLSearchParams(params).toString();
    const endpoint = queryParams ? `/blog/posts?${queryParams}` : '/blog/posts';
    return apiRequest(endpoint);
  },
  
  getPostBySlug: async (slug) => {
    return apiRequest(`/blog/posts/${slug}`);
  },
  
  getCategories: async () => {
    return apiRequest('/blog/categories');
  },
  
  getTags: async () => {
    return apiRequest('/blog/tags');
  },
};

// Testimonials API
export const testimonialsApi = {
  getTestimonials: async (params = {}) => {
    const queryParams = new URLSearchParams(params).toString();
    const endpoint = queryParams ? `/testimonials?${queryParams}` : '/testimonials';
    return apiRequest(endpoint);
  },
  
  submitTestimonial: async (testimonialData) => {
    return apiRequest('/testimonials', {
      method: 'POST',
      body: JSON.stringify(testimonialData),
    });
  },
  
  getStats: async () => {
    return apiRequest('/testimonials/stats');
  },
};

// Clients API
export const clientsApi = {
  getClients: async (activeOnly = true) => {
    const params = activeOnly ? { active_only: true } : {};
    const queryParams = new URLSearchParams(params).toString();
    const endpoint = queryParams ? `/clients?${queryParams}` : '/clients';
    return apiRequest(endpoint);
  },
};

// Stats API
export const statsApi = {
  getSiteStats: async () => {
    return apiRequest('/stats');
  },
  
  getDashboardStats: async () => {
    return apiRequest('/stats/dashboard');
  },
};