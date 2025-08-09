import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';
import toast from 'react-hot-toast';

const Login = () => {
  console.log('Login component rendered');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const authContext = useAuth();
  console.log('Auth context:', authContext);
  console.log('Login function type:', typeof authContext.login);

  // Test the login function directly
  useEffect(() => {
    console.log('Testing login function availability...');
    if (authContext.login) {
      console.log('✅ Login function is available');
      
      // Test login API call directly after 3 seconds
      setTimeout(async () => {
        console.log('🔐 Testing direct login API call...');
        try {
          const result = await authContext.login('admin@growe.com', 'admin123');
          console.log('🎉 Direct login test result:', result);
        } catch (error) {
          console.error('❌ Direct login test failed:', error);
        }
      }, 3000);
    } else {
      console.log('❌ Login function is NOT available');
    }
  }, [authContext.login]);

  const handleSubmit = async (e) => {
    console.log('handleSubmit called!');
    e.preventDefault();
    console.log('Form submitted with:', { email, password });
    setLoading(true);

    try {
      const result = await authContext.login(email, password);
      console.log('Login result:', result);
      
      if (result.success) {
        console.log('Login successful!');
        toast.success('Login successful!');
      } else {
        console.log('Login failed:', result.error);
        toast.error(result.error);
      }
    } catch (error) {
      console.error('Login error in component:', error);
      toast.error('Login failed');
    }
    
    setLoading(false);
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <div>
          <div className="text-center">
            <h1 className="text-4xl font-bold text-blue-600 mb-2">GROWE</h1>
            <h2 className="text-xl font-semibold text-gray-900">Logistics Platform</h2>
            <p className="mt-2 text-sm text-gray-600">
              Sign in to access your dashboard
            </p>
          </div>
        </div>
        
        <form className="mt-8 space-y-6" onSubmit={handleSubmit}>
          <div className="rounded-md shadow-sm -space-y-px">
            <div>
              <label htmlFor="email" className="sr-only">
                Email address
              </label>
              <input
                id="email"
                name="email"
                type="email"
                autoComplete="email"
                required
                className="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-t-md focus:outline-none focus:ring-blue-500 focus:border-blue-500 focus:z-10 sm:text-sm"
                placeholder="Email address"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
              />
            </div>
            <div>
              <label htmlFor="password" className="sr-only">
                Password
              </label>
              <input
                id="password"
                name="password"
                type="password"
                autoComplete="current-password"
                required
                className="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-b-md focus:outline-none focus:ring-blue-500 focus:border-blue-500 focus:z-10 sm:text-sm"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
            </div>
          </div>

          <div>
            <button
              type="submit"
              onClick={(e) => {
                console.log('Button clicked directly!');
                handleSubmit(e);
              }}
              disabled={loading}
              className="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Signing in...' : 'Sign in'}
            </button>
          </div>

          <div className="mt-6 p-4 bg-blue-50 rounded-lg">
            <h3 className="text-sm font-medium text-blue-900 mb-2">Demo Accounts:</h3>
            <div className="text-xs text-blue-700 space-y-1">
              <div><strong>Admin:</strong> admin@growe.com / admin123</div>
              <div><strong>3PL Partner:</strong> partner@logistics.com / partner123</div>
              <div><strong>Shipper:</strong> shipper@techstart.com / shipper123</div>
            </div>
          </div>
        </form>
      </div>
    </div>
  );
};

export default Login;