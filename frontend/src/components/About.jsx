import React, { useState, useEffect } from 'react';
import { ArrowRight, CheckCircle } from 'lucide-react';
import { Button } from './ui/button';
import { aboutSections } from '../data/mockData';

const AboutSection = ({ section, index, isVisible }) => {
  const [imageLoaded, setImageLoaded] = useState(false);
  const isEven = index % 2 === 0;

  const features = [
    "Modern and clean design",
    "Fully responsive layout",
    "Easy to customize",
    "Great performance"
  ];

  return (
    <div className={`py-20 ${index > 0 ? 'border-t border-gray-200 dark:border-gray-700' : ''}`}>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className={`grid lg:grid-cols-2 gap-12 items-center ${isEven ? '' : 'lg:flex-row-reverse'}`}>
          {/* Content */}
          <div className={`${isEven ? 'lg:order-1' : 'lg:order-2'} transform transition-all duration-1000 ${
            isVisible ? 'translate-x-0 opacity-100' : `${isEven ? '-translate-x-10' : 'translate-x-10'} opacity-0`
          }`} style={{ transitionDelay: `${index * 200}ms` }}>
            <div className="space-y-6">
              <div>
                <div className="inline-block px-4 py-2 bg-blue-100 dark:bg-blue-900/30 text-blue-600 dark:text-blue-400 rounded-full text-sm font-semibold mb-4">
                  About Us
                </div>
                <h2 className="text-3xl sm:text-4xl font-bold text-gray-900 dark:text-white mb-6 leading-tight">
                  {section.title}
                </h2>
                <p className="text-lg text-gray-600 dark:text-gray-300 leading-relaxed mb-8">
                  {section.description}
                </p>
              </div>

              {/* Features List */}
              <div className="space-y-3 mb-8">
                {features.map((feature, idx) => (
                  <div 
                    key={idx}
                    className={`flex items-center space-x-3 transform transition-all duration-500 ${
                      isVisible ? 'translate-x-0 opacity-100' : 'translate-x-5 opacity-0'
                    }`}
                    style={{ transitionDelay: `${(index * 200) + (idx * 100)}ms` }}
                  >
                    <CheckCircle className="w-5 h-5 text-green-500 flex-shrink-0" />
                    <span className="text-gray-700 dark:text-gray-300">{feature}</span>
                  </div>
                ))}
              </div>

              <Button
                className="group bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-full transition-all duration-300 hover:shadow-lg hover:shadow-blue-500/25"
              >
                {section.buttonText}
                <ArrowRight className="ml-2 h-4 w-4 group-hover:translate-x-1 transition-transform" />
              </Button>
            </div>
          </div>

          {/* Image */}
          <div className={`${isEven ? 'lg:order-2' : 'lg:order-1'} relative transform transition-all duration-1000 ${
            isVisible ? 'translate-x-0 opacity-100' : `${isEven ? 'translate-x-10' : '-translate-x-10'} opacity-0`
          }`} style={{ transitionDelay: `${(index * 200) + 300}ms` }}>
            <div className="relative group">
              <img
                src={section.image}
                alt={section.title}
                className={`w-full h-auto rounded-2xl shadow-2xl transition-all duration-500 ${
                  imageLoaded ? 'opacity-100 scale-100' : 'opacity-0 scale-95'
                } group-hover:shadow-3xl group-hover:scale-[1.02]`}
                onLoad={() => setImageLoaded(true)}
              />
              
              {/* Decorative Elements */}
              <div className="absolute -top-6 -right-6 w-24 h-24 bg-gradient-to-br from-blue-500/20 to-purple-500/20 rounded-full blur-xl"></div>
              <div className="absolute -bottom-6 -left-6 w-32 h-32 bg-gradient-to-br from-purple-500/20 to-pink-500/20 rounded-full blur-xl"></div>
              
              {/* Overlay on hover */}
              <div className="absolute inset-0 bg-gradient-to-br from-blue-600/20 to-purple-600/20 opacity-0 group-hover:opacity-100 transition-opacity duration-300 rounded-2xl"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

const About = () => {
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      { threshold: 0.1 }
    );

    const section = document.querySelector('#about');
    if (section) {
      observer.observe(section);
    }

    return () => {
      if (section) {
        observer.unobserve(section);
      }
    };
  }, []);

  return (
    <section id="about" className="py-10 bg-white dark:bg-gray-800">
      {aboutSections.map((section, index) => (
        <AboutSection
          key={section.id}
          section={section}
          index={index}
          isVisible={isVisible}
        />
      ))}
    </section>
  );
};

export default About;