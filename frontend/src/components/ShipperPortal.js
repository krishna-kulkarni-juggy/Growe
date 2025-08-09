import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../contexts/AuthContext';
import toast from 'react-hot-toast';
import {
  Building,
  MapPin,
  Package,
  Truck,
  Calendar,
  DollarSign,
  MessageSquare,
  Edit,
  Save,
  X,
  Star,
  CheckCircle,
  Clock,
  Users,
  Mail,
  Phone
} from 'lucide-react';

const ShipperPortal = () => {
  const { user } = useAuth();
  const [loading, setLoading] = useState(true);
  const [requirements, setRequirements] = useState(null);
  const [interestedPartners, setInterestedPartners] = useState([]);
  const [potentialPartners, setPotentialPartners] = useState([]);
  const [description, setDescription] = useState('');
  const [isEditingDescription, setIsEditingDescription] = useState(false);
  const [tempDescription, setTempDescription] = useState('');
  const [showMessageModal, setShowMessageModal] = useState(false);
  const [selectedPartner, setSelectedPartner] = useState(null);
  const [messageSubject, setMessageSubject] = useState('');
  const [messageContent, setMessageContent] = useState('');

  useEffect(() => {
    // Demo data for shipper portal
    const demoRequirements = {
      id: "req-001",
      company_name: "TechStart Electronics",
      contact_name: "Alex Johnson",
      email: "alex@techstart.com",
      phone: "(555) 111-2222",
      product_type: "Consumer Electronics",
      regions_needed: ["California", "Texas", "New York"],
      monthly_shipments: 500,
      urgency: "High",
      created_at: new Date(Date.now() - 7 * 24 * 60 * 60 * 1000),
      budget_range: "$15,000 - $25,000/month",
      special_requirements: [
        "Temperature controlled storage not required",
        "Standard packaging and labeling",
        "Next-day delivery capability needed",
        "Returns processing required"
      ],
      shipment_details: {
        average_weight: "2-5 lbs per package",
        dimensions: "12\"x8\"x4\" average",
        value_per_shipment: "$50-200"
      }
    };

    const demoInterestedPartners = [
      {
        id: "3pl-001",
        company_name: "Summit Logistics",
        contact_name: "John Smith",
        email: "john@summitlogistics.com",
        phone: "(555) 123-4567",
        rating: 4.8,
        experience_years: 12,
        services: ["Warehousing", "Fulfillment", "Transportation", "Returns Processing"],
        coverage_areas: ["California", "Nevada", "Arizona"],
        capacity: "High",
        proposed_rate: "$18,000/month",
        response_time: "2 hours",
        interest_level: "Very High",
        interested_date: new Date(Date.now() - 2 * 24 * 60 * 60 * 1000),
        message: "We have excellent coverage in your target regions and can handle your volume requirements with our state-of-the-art fulfillment centers.",
        certifications: ["ISO 9001", "SOC 2", "FDA Registered"],
        warehouse_locations: [
          { city: "Los Angeles", state: "CA", size: "150,000 sq ft" },
          { city: "Las Vegas", state: "NV", size: "100,000 sq ft" }
        ]
      },
      {
        id: "3pl-002",
        company_name: "Rapid Fulfillment Co",
        contact_name: "Sarah Davis",
        email: "sarah@rapidfulfillment.com",
        phone: "(555) 234-5678",
        rating: 4.6,
        experience_years: 8,
        services: ["Fulfillment", "Same-day Delivery", "Returns Processing"],
        coverage_areas: ["California", "Texas"],
        capacity: "Medium",
        proposed_rate: "$16,500/month",
        response_time: "4 hours",
        interest_level: "High",
        interested_date: new Date(Date.now() - 1 * 24 * 60 * 60 * 1000),
        message: "We specialize in electronics fulfillment and can provide same-day delivery in major markets. Our pricing is very competitive for your volume.",
        certifications: ["ISO 9001", "CTPAT"],
        warehouse_locations: [
          { city: "San Francisco", state: "CA", size: "75,000 sq ft" },
          { city: "Dallas", state: "TX", size: "120,000 sq ft" }
        ]
      }
    ];

    const demoPotentialPartners = [
      {
        id: "3pl-003",
        company_name: "Atlantic Supply Chain",
        contact_name: "Mike Wilson",
        email: "mike@atlanticsupply.com",
        phone: "(555) 345-6789",
        rating: 4.7,
        experience_years: 15,
        services: ["Warehousing", "Fulfillment", "Cross-docking", "Transportation"],
        coverage_areas: ["New York", "New Jersey", "Pennsylvania"],
        capacity: "High",
        estimated_rate: "$20,000/month",
        match_score: 92,
        specialties: ["Electronics", "High-value items", "B2B fulfillment"],
        certifications: ["ISO 9001", "SOC 2", "CTPAT"],
        warehouse_locations: [
          { city: "Newark", state: "NJ", size: "200,000 sq ft" },
          { city: "Philadelphia", state: "PA", size: "180,000 sq ft" }
        ],
        key_strengths: [
          "Excellent East Coast coverage",
          "15+ years in electronics fulfillment",
          "Advanced inventory management system",
          "24/7 customer support"
        ]
      },
      {
        id: "3pl-004",
        company_name: "Midwest Distribution Hub",
        contact_name: "Lisa Chen",
        email: "lisa@midwestdist.com",
        phone: "(555) 456-7890",
        rating: 4.5,
        experience_years: 10,
        services: ["Warehousing", "Fulfillment", "Kitting", "Returns"],
        coverage_areas: ["Texas", "Oklahoma", "Kansas", "Colorado"],
        capacity: "Medium",
        estimated_rate: "$17,500/month",
        match_score: 88,
        specialties: ["Consumer goods", "Multi-channel fulfillment", "Seasonal scaling"],
        certifications: ["ISO 9001", "OSHA Compliant"],
        warehouse_locations: [
          { city: "Dallas", state: "TX", size: "125,000 sq ft" },
          { city: "Denver", state: "CO", size: "90,000 sq ft" }
        ],
        key_strengths: [
          "Strategic central location",
          "Flexible capacity scaling",
          "Competitive pricing",
          "Strong technology integration"
        ]
      },
      {
        id: "3pl-005",
        company_name: "West Coast Logistics Pro",
        contact_name: "David Park",
        email: "david@wclogistics.com",
        phone: "(555) 567-8901",
        rating: 4.9,
        experience_years: 18,
        services: ["Warehousing", "Fulfillment", "Last-mile Delivery", "White Glove"],
        coverage_areas: ["California", "Oregon", "Washington"],
        capacity: "High",
        estimated_rate: "$22,000/month",
        match_score: 95,
        specialties: ["Premium electronics", "White glove delivery", "Tech industry focus"],
        certifications: ["ISO 9001", "SOC 2", "FDA", "CTPAT"],
        warehouse_locations: [
          { city: "Los Angeles", state: "CA", size: "300,000 sq ft" },
          { city: "Seattle", state: "WA", size: "150,000 sq ft" },
          { city: "Portland", state: "OR", size: "100,000 sq ft" }
        ],
        key_strengths: [
          "Premium service quality",
          "Extensive West Coast network",
          "Technology industry expertise",
          "Advanced tracking systems"
        ]
      }
    ];

    const demoDescription = "TechStart Electronics is a fast-growing consumer electronics company specializing in smart home devices and mobile accessories. We're looking for reliable 3PL partners who can handle our rapid growth and provide exceptional service to our customers across major US markets.";

    setRequirements(demoRequirements);
    setInterestedPartners(demoInterestedPartners);
    setPotentialPartners(demoPotentialPartners);
    setDescription(demoDescription);
    setLoading(false);
  }, []);

  const handleEditDescription = () => {
    setTempDescription(description);
    setIsEditingDescription(true);
  };

  const handleSaveDescription = () => {
    setDescription(tempDescription);
    setIsEditingDescription(false);
    toast.success('Company description updated successfully!');
  };

  const handleCancelEdit = () => {
    setTempDescription('');
    setIsEditingDescription(false);
  };

  const openMessageModal = (partner) => {
    setSelectedPartner(partner);
    setMessageSubject(`Interest in Partnership - ${requirements?.company_name}`);
    setMessageContent(`Hi ${partner.contact_name},\n\nWe reviewed your logistics services and are interested in discussing a potential partnership for our fulfillment needs.\n\nBest regards,\n${requirements?.contact_name}`);
    setShowMessageModal(true);
  };

  const handleSendMessage = () => {
    // Simulate sending message
    toast.success(`Message sent to ${selectedPartner.company_name}!`);
    setShowMessageModal(false);
    setSelectedPartner(null);
    setMessageSubject('');
    setMessageContent('');
  };

  const getMatchScoreColor = (score) => {
    if (score >= 90) return 'text-green-600 bg-green-100';
    if (score >= 80) return 'text-blue-600 bg-blue-100';
    if (score >= 70) return 'text-yellow-600 bg-yellow-100';
    return 'text-gray-600 bg-gray-100';
  };

  const getInterestLevelColor = (level) => {
    if (level === 'Very High') return 'text-green-600 bg-green-100';
    if (level === 'High') return 'text-blue-600 bg-blue-100';
    if (level === 'Medium') return 'text-yellow-600 bg-yellow-100';
    return 'text-gray-600 bg-gray-100';
  };

  if (loading) {
    return (
      <div className="p-6">
        <div className="animate-pulse">
          <div className="bg-gray-200 h-8 w-64 rounded mb-4"></div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
            {[1, 2, 3].map(i => (
              <div key={i} className="bg-gray-200 h-32 rounded-lg"></div>
            ))}
          </div>
          <div className="bg-gray-200 h-96 rounded-lg"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="p-6 max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Shipper Portal</h1>
        <p className="text-gray-600 mt-2">
          Manage your logistics requirements and connect with qualified 3PL partners.
        </p>
      </div>

      {/* Company Description Section */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-8">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-xl font-semibold text-gray-900">Company Description</h2>
          {!isEditingDescription && (
            <button
              onClick={handleEditDescription}
              className="flex items-center px-3 py-2 text-sm bg-blue-600 text-white rounded-md hover:bg-blue-700 transition-colors"
            >
              <Edit className="h-4 w-4 mr-2" />
              Edit
            </button>
          )}
        </div>
        
        {isEditingDescription ? (
          <div className="space-y-4">
            <textarea
              value={tempDescription}
              onChange={(e) => setTempDescription(e.target.value)}
              className="w-full p-3 border border-gray-300 rounded-md resize-none"
              rows="4"
              placeholder="Enter your company description..."
            />
            <div className="flex space-x-3">
              <button
                onClick={handleSaveDescription}
                className="flex items-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700 transition-colors"
              >
                <Save className="h-4 w-4 mr-2" />
                Save
              </button>
              <button
                onClick={handleCancelEdit}
                className="flex items-center px-4 py-2 bg-gray-600 text-white rounded-md hover:bg-gray-700 transition-colors"
              >
                <X className="h-4 w-4 mr-2" />
                Cancel
              </button>
            </div>
          </div>
        ) : (
          <p className="text-gray-700 leading-relaxed">{description}</p>
        )}
      </div>

      {/* Requirements Summary */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-8">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Your Requirements</h2>
        
        {requirements && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="space-y-4">
              <div>
                <h3 className="font-medium text-gray-900 mb-2">Basic Information</h3>
                <div className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span className="text-gray-600">Product Type:</span>
                    <span className="font-medium">{requirements.product_type}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Monthly Shipments:</span>
                    <span className="font-medium">{requirements.monthly_shipments?.toLocaleString()}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Budget Range:</span>
                    <span className="font-medium">{requirements.budget_range}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Urgency:</span>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                      requirements.urgency === 'High' ? 'bg-red-100 text-red-800' :
                      requirements.urgency === 'Medium' ? 'bg-yellow-100 text-yellow-800' :
                      'bg-green-100 text-green-800'
                    }`}>
                      {requirements.urgency}
                    </span>
                  </div>
                </div>
              </div>

              <div>
                <h3 className="font-medium text-gray-900 mb-2">Coverage Areas</h3>
                <div className="flex flex-wrap gap-2">
                  {requirements.regions_needed?.map((region, index) => (
                    <span
                      key={index}
                      className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full"
                    >
                      {region}
                    </span>
                  ))}
                </div>
              </div>
            </div>

            <div className="space-y-4">
              <div>
                <h3 className="font-medium text-gray-900 mb-2">Special Requirements</h3>
                <ul className="text-sm text-gray-600 space-y-1">
                  {requirements.special_requirements?.map((req, index) => (
                    <li key={index} className="flex items-start">
                      <CheckCircle className="h-4 w-4 text-green-500 mr-2 mt-0.5 flex-shrink-0" />
                      {req}
                    </li>
                  ))}
                </ul>
              </div>

              <div>
                <h3 className="font-medium text-gray-900 mb-2">Shipment Details</h3>
                <div className="text-sm space-y-1">
                  <p><span className="text-gray-600">Average Weight:</span> {requirements.shipment_details?.average_weight}</p>
                  <p><span className="text-gray-600">Dimensions:</span> {requirements.shipment_details?.dimensions}</p>
                  <p><span className="text-gray-600">Value per Shipment:</span> {requirements.shipment_details?.value_per_shipment}</p>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Interested 3PL Partners */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-8">
        <div className="flex items-center mb-6">
          <Users className="h-6 w-6 text-green-600 mr-2" />
          <h2 className="text-xl font-semibold text-gray-900">3PL Partners Interested in Your Requirements</h2>
          <span className="ml-3 px-2 py-1 bg-green-100 text-green-800 text-sm rounded-full">
            {interestedPartners.length} Partners
          </span>
        </div>

        <div className="space-y-6">
          {interestedPartners.map((partner) => (
            <div key={partner.id} className="border border-green-200 rounded-lg p-6 bg-green-50">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">{partner.company_name}</h3>
                  <p className="text-sm text-gray-600">{partner.contact_name} • {partner.email}</p>
                  <div className="flex items-center mt-2">
                    <div className="flex items-center">
                      {[...Array(5)].map((_, i) => (
                        <Star
                          key={i}
                          className={`h-4 w-4 ${
                            i < Math.floor(partner.rating) ? 'text-yellow-400 fill-current' : 'text-gray-300'
                          }`}
                        />
                      ))}
                      <span className="ml-2 text-sm text-gray-600">{partner.rating} ({partner.experience_years} years)</span>
                    </div>
                  </div>
                </div>
                <div className="text-right">
                  <span className={`px-3 py-1 rounded-full text-sm font-medium ${getInterestLevelColor(partner.interest_level)}`}>
                    {partner.interest_level} Interest
                  </span>
                  <p className="text-sm text-gray-600 mt-1">Responded in {partner.response_time}</p>
                </div>
              </div>

              <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 mb-4">
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Services</h4>
                  <div className="flex flex-wrap gap-1">
                    {partner.services.map((service, index) => (
                      <span key={index} className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded">
                        {service}
                      </span>
                    ))}
                  </div>
                </div>
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Coverage</h4>
                  <div className="text-sm text-gray-600">
                    {partner.coverage_areas.join(', ')}
                  </div>
                </div>
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Proposed Rate</h4>
                  <div className="text-lg font-bold text-green-600">{partner.proposed_rate}</div>
                </div>
              </div>

              <div className="bg-white rounded-md p-4 mb-4">
                <h4 className="font-medium text-gray-900 mb-2">Message from {partner.contact_name}:</h4>
                <p className="text-sm text-gray-700 italic">"{partner.message}"</p>
              </div>

              <div className="flex justify-between items-center">
                <div className="text-sm text-gray-600">
                  <Clock className="h-4 w-4 inline mr-1" />
                  Interested {Math.ceil((Date.now() - partner.interested_date.getTime()) / (1000 * 60 * 60 * 24))} days ago
                </div>
                <button
                  onClick={() => openMessageModal(partner)}
                  className="flex items-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700 transition-colors"
                >
                  <MessageSquare className="h-4 w-4 mr-2" />
                  Send Message
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Potential 3PL Partners */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="flex items-center mb-6">
          <Building className="h-6 w-6 text-blue-600 mr-2" />
          <h2 className="text-xl font-semibold text-gray-900">Potential 3PL Partners</h2>
          <span className="ml-3 px-2 py-1 bg-blue-100 text-blue-800 text-sm rounded-full">
            {potentialPartners.length} Matches Found
          </span>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {potentialPartners.map((partner) => (
            <div key={partner.id} className="border border-gray-200 rounded-lg p-6 hover:shadow-lg transition-shadow">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">{partner.company_name}</h3>
                  <p className="text-sm text-gray-600">{partner.contact_name}</p>
                  <div className="flex items-center mt-2">
                    <div className="flex items-center">
                      {[...Array(5)].map((_, i) => (
                        <Star
                          key={i}
                          className={`h-4 w-4 ${
                            i < Math.floor(partner.rating) ? 'text-yellow-400 fill-current' : 'text-gray-300'
                          }`}
                        />
                      ))}
                      <span className="ml-2 text-sm text-gray-600">{partner.rating}</span>
                    </div>
                  </div>
                </div>
                <div className="text-right">
                  <span className={`px-3 py-1 rounded-full text-sm font-medium ${getMatchScoreColor(partner.match_score)}`}>
                    {partner.match_score}% Match
                  </span>
                  <p className="text-lg font-bold text-blue-600 mt-1">{partner.estimated_rate}</p>
                </div>
              </div>

              <div className="space-y-3 mb-4">
                <div>
                  <h4 className="font-medium text-gray-900 mb-1">Specialties</h4>
                  <div className="flex flex-wrap gap-1">
                    {partner.specialties.map((specialty, index) => (
                      <span key={index} className="px-2 py-1 bg-purple-100 text-purple-800 text-xs rounded">
                        {specialty}
                      </span>
                    ))}
                  </div>
                </div>

                <div>
                  <h4 className="font-medium text-gray-900 mb-1">Coverage Areas</h4>
                  <p className="text-sm text-gray-600">{partner.coverage_areas.join(', ')}</p>
                </div>

                <div>
                  <h4 className="font-medium text-gray-900 mb-1">Key Strengths</h4>
                  <ul className="text-sm text-gray-600">
                    {partner.key_strengths.slice(0, 2).map((strength, index) => (
                      <li key={index} className="flex items-start">
                        <CheckCircle className="h-3 w-3 text-green-500 mr-1 mt-1 flex-shrink-0" />
                        {strength}
                      </li>
                    ))}
                  </ul>
                </div>
              </div>

              <div className="flex justify-between items-center pt-4 border-t border-gray-200">
                <div className="text-sm text-gray-600">
                  <span className="font-medium">{partner.experience_years} years experience</span>
                </div>
                <button
                  onClick={() => openMessageModal(partner)}
                  className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 transition-colors"
                >
                  <MessageSquare className="h-4 w-4 mr-2" />
                  Contact Partner
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Message Modal */}
      {showMessageModal && selectedPartner && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-lg shadow-xl max-w-2xl w-full max-h-full overflow-y-auto">
            <div className="p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">
                  Send Message to {selectedPartner.company_name}
                </h3>
                <button
                  onClick={() => setShowMessageModal(false)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  <X className="h-6 w-6" />
                </button>
              </div>

              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    To: {selectedPartner.contact_name} ({selectedPartner.email})
                  </label>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Subject</label>
                  <input
                    type="text"
                    value={messageSubject}
                    onChange={(e) => setMessageSubject(e.target.value)}
                    className="w-full p-3 border border-gray-300 rounded-md"
                    placeholder="Message subject"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Message</label>
                  <textarea
                    value={messageContent}
                    onChange={(e) => setMessageContent(e.target.value)}
                    className="w-full p-3 border border-gray-300 rounded-md resize-none"
                    rows="6"
                    placeholder="Type your message here..."
                  />
                </div>
              </div>

              <div className="flex justify-end space-x-3 mt-6 pt-6 border-t border-gray-200">
                <button
                  onClick={() => setShowMessageModal(false)}
                  className="px-4 py-2 text-gray-700 bg-gray-200 rounded-md hover:bg-gray-300 transition-colors"
                >
                  Cancel
                </button>
                <button
                  onClick={handleSendMessage}
                  className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 transition-colors"
                >
                  <Mail className="h-4 w-4 mr-2" />
                  Send Message
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default ShipperPortal;