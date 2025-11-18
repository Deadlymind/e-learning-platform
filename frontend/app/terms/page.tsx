export default function TermsPage() {
  return (
    <div className="container mx-auto px-4 py-16">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-4xl font-bold mb-6">Terms of Service</h1>

        <div className="prose max-w-none space-y-6">
          <p className="text-sm text-gray-600">Last updated: {new Date().toLocaleDateString()}</p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Acceptance of Terms</h2>
          <p>
            By accessing and using NovaLearn, you accept and agree to be bound by the terms
            and provisions of this agreement.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">User Accounts</h2>
          <ul className="list-disc pl-6 space-y-2">
            <li>You must provide accurate and complete information when creating an account</li>
            <li>You are responsible for maintaining the security of your account</li>
            <li>You must be at least 13 years old to use our services</li>
            <li>One person or entity may not maintain more than one account</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Course Enrollment and Access</h2>
          <ul className="list-disc pl-6 space-y-2">
            <li>Course enrollment gives you access to course materials</li>
            <li>You may not share your account or course access with others</li>
            <li>We reserve the right to modify or discontinue courses</li>
            <li>Course content is for personal, non-commercial use only</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">User Conduct</h2>
          <p>You agree not to:</p>
          <ul className="list-disc pl-6 space-y-2">
            <li>Use the platform for any illegal purposes</li>
            <li>Share or distribute course content without permission</li>
            <li>Attempt to gain unauthorized access to any part of the platform</li>
            <li>Harass, abuse, or harm other users</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Intellectual Property</h2>
          <p>
            All course content, materials, and platform features are the property of NovaLearn
            or its content creators and are protected by copyright and other intellectual
            property laws.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Disclaimer</h2>
          <p>
            The platform and courses are provided "as is" without warranties of any kind.
            We do not guarantee specific learning outcomes.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Changes to Terms</h2>
          <p>
            We reserve the right to modify these terms at any time. Continued use of the
            platform after changes constitutes acceptance of the modified terms.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Contact</h2>
          <p>
            For questions about these Terms of Service, contact us at legal@novalearn.com
          </p>
        </div>
      </div>
    </div>
  );
}
