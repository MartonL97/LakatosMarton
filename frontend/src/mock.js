// Mock data for .NET Developer Portfolio

export const profileData = {
  name: "Marton Lakatos",
  title: ".NET Software Developer",
  description: "Passionate software developer with extensive experience across frontend, backend, DevOps, testing, and team leadership. Specialized in building robust, scalable applications using modern technologies and best practices.",
  photo: "https://customer-assets.emergentagent.com/job_b62aaac1-cb6b-49d3-b543-a4af71945363/artifacts/qdirpxgi_Wedding%20-%20Marton%20%26%20Krisztina-43.jpg",
  phone: "+40765664644",
  email: "m.marci56@yahoo.com",
  cvUrl: "https://customer-assets.emergentagent.com/job_b62aaac1-cb6b-49d3-b543-a4af71945363/artifacts/mz61u2gu_Marton%20Lakatos_CV.pdf",
  socialLinks: {
    github: "https://github.com/MartonL97",
    linkedin: "https://www.linkedin.com/in/lakatos-marton-674981162/"
  }
};

export const skillsData = [
  {
    id: 1,
    category: "Frontend Development",
    skills: ["Blazor", "WPF", "Angular", "MVVM", "MVC", "DevExpress", "UI Flow Diagrams"]
  },
  {
    id: 2,
    category: "Backend Development",
    skills: [".NET 6.0", "REST APIs (CRUD)", "SQL", "Entity Framework", "Unit Testing", "Agile Methodology"]
  },
  {
    id: 3,
    category: "DevOps",
    skills: ["Git", "Docker", "Jenkins", "Azure", "SonarQube"]
  },
  {
    id: 4,
    category: "Testing",
    skills: ["Selenium", "TestStack.White"]
  },
  {
    id: 5,
    category: "Management Skills",
    skills: ["Team Communication", "Monitoring Team Performance", "Organizing Work", "Overseeing Daily Operations"]
  }
];

export const projectsData = {
  description: "Explore my real-world projects and contributions on GitHub. From enterprise applications to open-source contributions, each repository showcases my commitment to clean code and best practices."
};

// Mock function for contact form submission
export const submitContactForm = async (formData) => {
  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 1000));
  
  console.log("Mock form submission:", formData);
  
  return {
    success: true,
    message: "Thank you! Your message has been sent successfully."
  };
};