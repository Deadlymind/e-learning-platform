export default function ContactPage() {
  return (
    <div className="container mx-auto px-4 py-16">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-4xl font-bold mb-6">Contact Us</h1>

        <div className="space-y-6">
          <p className="text-lg text-gray-600">
            Have questions or feedback? We'd love to hear from you!
          </p>

          <div className="bg-gray-50 p-6 rounded-lg">
            <h2 className="text-xl font-semibold mb-4">Get in Touch</h2>
            <div className="space-y-3">
              <p>
                <strong>Email:</strong> support@novalearn.com
              </p>
              <p>
                <strong>Support Hours:</strong> Monday - Friday, 9AM - 5PM EST
              </p>
            </div>
          </div>

          <div className="bg-blue-50 p-6 rounded-lg">
            <h2 className="text-xl font-semibold mb-4">Frequently Asked Questions</h2>
            <div className="space-y-4">
              <div>
                <h3 className="font-medium mb-2">How do I enroll in a course?</h3>
                <p className="text-gray-700">
                  Browse our course catalog, select a course, and click the "Enroll Now" button.
                </p>
              </div>
              <div>
                <h3 className="font-medium mb-2">Are the courses free?</h3>
                <p className="text-gray-700">
                  Yes, all courses on NovaLearn are currently free to enroll.
                </p>
              </div>
              <div>
                <h3 className="font-medium mb-2">Can I become an instructor?</h3>
                <p className="text-gray-700">
                  Yes! Contact us at instructor@novalearn.com to learn more about becoming an instructor.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
