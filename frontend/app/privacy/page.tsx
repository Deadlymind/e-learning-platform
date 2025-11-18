export default function PrivacyPage() {
  return (
    <div className="container mx-auto px-4 py-16">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-4xl font-bold mb-6">Privacy Policy</h1>

        <div className="prose max-w-none space-y-6">
          <p className="text-sm text-gray-600">Last updated: {new Date().toLocaleDateString()}</p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Introduction</h2>
          <p>
            At NovaLearn, we take your privacy seriously. This Privacy Policy explains how we
            collect, use, and protect your personal information.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Information We Collect</h2>
          <ul className="list-disc pl-6 space-y-2">
            <li>Account information (name, email, username)</li>
            <li>Course enrollment and progress data</li>
            <li>Quiz and assessment results</li>
            <li>Usage data and analytics</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">How We Use Your Information</h2>
          <p>We use your information to:</p>
          <ul className="list-disc pl-6 space-y-2">
            <li>Provide and improve our services</li>
            <li>Track your learning progress</li>
            <li>Send course updates and notifications</li>
            <li>Ensure platform security</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Data Protection</h2>
          <p>
            We implement appropriate security measures to protect your personal information
            from unauthorized access, alteration, or disclosure.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Your Rights</h2>
          <p>You have the right to:</p>
          <ul className="list-disc pl-6 space-y-2">
            <li>Access your personal data</li>
            <li>Request data correction or deletion</li>
            <li>Opt-out of marketing communications</li>
            <li>Export your data</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Contact Us</h2>
          <p>
            If you have questions about this Privacy Policy, please contact us at
            privacy@novalearn.com
          </p>
        </div>
      </div>
    </div>
  );
}
