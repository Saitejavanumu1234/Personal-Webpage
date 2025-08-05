import React, { useState, useEffect } from 'react';
import { clientsApi } from '../services/api';
import { Loader } from 'lucide-react';

const ClientLogo = ({ client, index }) => {
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const timer = setTimeout(() => {
      setIsVisible(true);
    }, index * 150);

    return () => clearTimeout(timer);
  }, [index]);

  return (
    <div className={`group transform transition-all duration-500 ${
      isVisible ? 'translate-y-0 opacity-100' : 'translate-y-4 opacity-0'
    }`}>
      <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-lg hover:shadow-xl transition-all duration-300 border border-gray-100 dark:border-gray-700 group-hover:border-blue-300 dark:group-hover:border-blue-600 group-hover:scale-105">
        <img
          src={client.logo}
          alt={client.name}
          className="w-full h-12 object-contain filter grayscale group-hover:grayscale-0 transition-all duration-300"
        />
      </div>
    </div>
  );
};

const Clients = () => {
  const [isVisible, setIsVisible] = useState(false);
  const [clients, setClients] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      { threshold: 0.1 }
    );

    const section = document.querySelector('#clients');
    if (section) {
      observer.observe(section);
    }

    return () => {
      if (section) {
        observer.unobserve(section);
      }
    };
  }, []);

  useEffect(() => {
    fetchClients();
  }, []);

  const fetchClients = async () => {
    try {
      setLoading(true);
      const response = await clientsApi.getClients();
      setClients(response.clients);
      setError(null);
    } catch (err) {
      console.error('Failed to fetch clients:', err);
      setError('Failed to load clients');
      // Use fallback data
      setClients([
        { id: '1', name: "TechCorp", logo: "https://via.placeholder.com/120x60/4F46E5/ffffff?text=TechCorp" },
        { id: '2', name: "Digital Innovations", logo: "https://via.placeholder.com/120x60/06B6D4/ffffff?text=Digital+Innovations" },
        { id: '3', name: "Growth Partners", logo: "https://via.placeholder.com/120x60/10B981/ffffff?text=Growth+Partners" },
        { id: '4', name: "Creative Studios", logo: "https://via.placeholder.com/120x60/F59E0B/ffffff?text=Creative+Studios" },
        { id: '5', name: "Future Ventures", logo: "https://via.placeholder.com/120x60/EF4444/ffffff?text=Future+Ventures" },
        { id: '6', name: "Innovation Labs", logo: "https://via.placeholder.com/120x60/8B5CF6/ffffff?text=Innovation+Labs" }
      ]);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <section id="clients" className="py-16 bg-white dark:bg-gray-800 border-t border-gray-100 dark:border-gray-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <Loader className="w-8 h-8 animate-spin mx-auto text-blue-600" />
            <p className="mt-4 text-gray-600 dark:text-gray-400">Loading clients...</p>
          </div>
        </div>
      </section>
    );
  }

  // Duplicate logos for infinite scroll effect
  const duplicatedLogos = [...clients, ...clients];

  return (
    <section id="clients" className="py-16 bg-white dark:bg-gray-800 border-t border-gray-100 dark:border-gray-700">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className={`text-center mb-12 transform transition-all duration-1000 ${
          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
        }`}>
          <h3 className="text-2xl font-bold text-gray-900 dark:text-white mb-4">
            Trusted by leading companies
          </h3>
          <p className="text-gray-600 dark:text-gray-300">
            Join thousands of businesses that trust our solutions
          </p>
        </div>

        {/* Static Grid Layout for better visibility */}
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-6">
          {clients.map((client, index) => (
            <ClientLogo
              key={`${client.id}-${index}`}
              client={client}
              index={index}
            />
          ))}
        </div>

        {/* Animated Infinite Scroll (Alternative display) */}
        <div className="mt-12 overflow-hidden">
          <div className={`transform transition-opacity duration-1000 ${
            isVisible ? 'opacity-100' : 'opacity-0'
          }`}>
            <div className="flex animate-scroll space-x-8">
              {duplicatedLogos.map((client, index) => (
                <div
                  key={`scroll-${client.id}-${index}`}
                  className="flex-shrink-0 w-32 h-16 bg-white dark:bg-gray-800 rounded-xl shadow-md border border-gray-100 dark:border-gray-700 flex items-center justify-center group hover:shadow-lg transition-all duration-300"
                >
                  <img
                    src={client.logo}
                    alt={client.name}
                    className="w-24 h-10 object-contain filter grayscale group-hover:grayscale-0 transition-all duration-300"
                  />
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Trust Indicators */}
        <div className={`mt-12 grid grid-cols-1 md:grid-cols-3 gap-8 transform transition-all duration-1000 delay-500 ${
          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
        }`}>
          <div className="text-center">
            <div className="inline-flex items-center justify-center w-12 h-12 bg-green-100 dark:bg-green-900/30 rounded-xl mb-4">
              <svg className="w-6 h-6 text-green-600 dark:text-green-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <h4 className="font-semibold text-gray-900 dark:text-white mb-2">99% Uptime</h4>
            <p className="text-sm text-gray-600 dark:text-gray-400">Reliable service you can count on</p>
          </div>

          <div className="text-center">
            <div className="inline-flex items-center justify-center w-12 h-12 bg-blue-100 dark:bg-blue-900/30 rounded-xl mb-4">
              <svg className="w-6 h-6 text-blue-600 dark:text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
              </svg>
            </div>
            <h4 className="font-semibold text-gray-900 dark:text-white mb-2">Secure & Safe</h4>
            <p className="text-sm text-gray-600 dark:text-gray-400">Enterprise-grade security</p>
          </div>

          <div className="text-center">
            <div className="inline-flex items-center justify-center w-12 h-12 bg-purple-100 dark:bg-purple-900/30 rounded-xl mb-4">
              <svg className="w-6 h-6 text-purple-600 dark:text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M18.364 5.636l-3.536 3.536m0 5.656l3.536 3.536M9.172 9.172L5.636 5.636m3.536 9.192L5.636 18.364M12 12h.01M12 12h.01M12 12h.01" />
              </svg>
            </div>
            <h4 className="font-semibold text-gray-900 dark:text-white mb-2">24/7 Support</h4>
            <p className="text-sm text-gray-600 dark:text-gray-400">Always here to help you</p>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Clients;