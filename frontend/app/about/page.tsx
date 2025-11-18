export default function AboutPage() {
  return (
    <div className="container mx-auto px-4 py-16">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-4xl font-bold mb-6">About NovaLearn</h1>

        <div className="prose max-w-none space-y-6">
          <p className="text-lg text-gray-600">
            NovaLearn is a comprehensive online learning platform dedicated to making quality
            education accessible to everyone, everywhere.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Our Mission</h2>
          <p>
            Our mission is to empower learners worldwide with the skills and knowledge they need
            to succeed in their personal and professional lives. We believe that education should
            be accessible, affordable, and engaging for everyone.
          </p>

          <h2 className="text-2xl font-semibold mt-8 mb-4">What We Offer</h2>
          <ul className="list-disc pl-6 space-y-2">
            <li>High-quality courses created by expert instructors</li>
            <li>Flexible learning at your own pace</li>
            <li>Progress tracking and assessments</li>
            <li>Interactive quizzes and assignments</li>
            <li>Community support and collaboration</li>
          </ul>

          <h2 className="text-2xl font-semibold mt-8 mb-4">Our Values</h2>
          <ul className="list-disc pl-6 space-y-2">
            <li><strong>Accessibility:</strong> Education for all, regardless of background</li>
            <li><strong>Quality:</strong> Maintaining high standards in course content</li>
            <li><strong>Innovation:</strong> Continuously improving the learning experience</li>
            <li><strong>Community:</strong> Building connections between learners and instructors</li>
          </ul>
        </div>
      </div>
    </div>
  );
}
