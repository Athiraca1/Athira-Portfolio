from flask import Flask, render_template

app = Flask(__name__)

PROFILE = {
    "name": "Athira Arumughan",
    "role": "Systems Analyst · Application Support · Technology",
    "location": "Calgary, Alberta, Canada",
    "email": "athiraca1@gmail.com",
    "linkedin": "https://www.linkedin.com/in/athiraca/",
    "github": "https://github.com/Athiraca1",
    "summary": (
        " IT professional with 7+ years of experience across enterprise application support, "
        " business analysis, systems analysis, quality assurance, and technology operations. "
        "Experienced in gathering and analyzing business requirements, understanding business processes, "
         "identifying operational gaps, performing root cause analysis, and translating business needs into "
           "effective technical solutions. My background spans application support, software development, "
           "system integration, process improvement, and data reporting. I enjoy collaborating with business stakeholders"
            " and cross-functional teams to analyze challenges, improve workflows, and deliver solutions that align technology"
              " with business objectives. I bring a combination of technical expertise, analytical thinking, problem-solving, "
              "and stakeholder communication to drive business and technology improvements."        
              
              
       
    ),
}

EXPERIENCE = [
    {
        "role": "Service Desk Analyst / QA Analyst",
        "company": "Compugen Inc. · Supporting Cenovus Energy",
        "period": "May 2022 – Present",
        "location": "Calgary, Alberta",
        "bullets": [
            "Provide enterprise technical support and investigate user-reported incidents across business systems and end-user technology.",
            "Review ticket, survey, and service data to identify recurring issues and support operational reporting.",
            "Contribute to QA activities, documentation, knowledge sharing, and service improvement initiatives.",
            "Use Power Automate to support workflow automation and reduce repetitive manual steps.",
            "Collaborate with users, delivery teams, and technical stakeholders to coordinate issue resolution."
        ],
    },
    {
        "role": "Service Desk Analyst Intern",
        "company": "FCC",
        "period": "April 2021 – May 2021",
        "location": "Regina, Saskatchewan",
        "bullets": [
            "Supported service desk operations and developed practical experience in user support, issue triage, and IT service processes."
        ],
    },
    {
        "role": "Mainframe Application Support Analyst",
        "company": "DXC Technology",
        "period": "November 2016 – February 2020",
        "location": "Chennai, India",
        "bullets": [
            "Supported business-critical enterprise applications and resolved complex production issues.",

            "Analyzed business and technical requirements for application enhancements and defect resolution.",

            "Implemented application fixes and performed functional, integration, regression, and UAT testing.",

            "Collaborated with development, QA, and business teams throughout the SDLC.",

            "Supported release management, change coordination, disaster recovery testing, and application improvements."
            
        ],
    },
]

PROJECTS = [
        {
        "category": "Personal Projects",
        "title": "3D Print Store",
        "type": "Academic project",
        "description": "A full-featured Django application built to power a customizable 3D printing storefront. This platform enables seamless product management, dynamic order processing, and real-time customization for both customers and administrators. With a modern and responsive frontend styled using Tailwind CSS, and a robust backend architecture, this application delivers a smooth and intuitive user experience.",
        "tags": ["Python", "Django", "MySQL", "Tailwind CSS", "Selenium"],
        "note": "Academic work from full-stack development studies.",
        "github": "https://github.com/Athiraca1/3D-Printing-Project"
    },
    
]

SKILLS = {
    "Application & Service support": ["Application Support",
            "Incident Management",
            "Problem Management",
            "Root-Cause Analysis",
            "ITIL Practices",
            "ServiceNow",
            "BMC Remedy",
            "Maximo",
            "Change Management",
            "Knowledge Management",
            "QA & Testing",
            "Service Delivery"],
    "Business Analysis & Process Improvement": ["Requirements Gathering",
            "Stakeholder Engagement",
            "Business Process Analysis",
            "Process Mapping",
            "Microsoft Visio",
            "Gap Analysis",
            "Workflow Improvement",
            "Current-State & Future-State Analysis",
            "Functional Requirements",
            "Business Documentation",
            "UAT Coordination"],
    "Development & Integration": ["Python",
            "SQL",
            "HTML",
            "CSS",
            "JavaScript",
            "C#",
            "Django",
            "ASP.NET",
            "React",
            "REST APIs",
            "PowerShell",
            "Git & GitHub"],
    "Data & Automation": [ "Power BI",
        "Excel",
        "SQL Server",
        "Power Automate",
        "Excel VBA",
        "Reporting",
        "KPI reporting",
        "Data analysis",
        "Data validation",
        "AI-assisted development"],
    "Platforms & Tools": [
        "Microsoft 365",
        "SharePoint Online",
        "Microsoft Teams",
        "Active Directory",
        "Entra ID",
        "Microsoft Intune",
        "SCCM",
        "Exchange Online",
        "Azure",
        "AWS",
        "Azure DevOps",
        "VMware",
        "Citrix",
        "Windows",
        "Windows Server",
        "Linux",
        "macOS",
        "Unix",
        "Docker",
        "Postman",
        "Selenium",
        "Visual Studio",
        "Figma"
    ]
}

EDUCATION = [
    {"qualification": "Full Stack Web Development", "institution": "University of Alberta", "period": "2024 – 2026"},
    {"qualification": "Technology Support Professional", "institution": "British Columbia Institute of Technology (BCIT)", "period": "2020 – 2021"},
    {"qualification": "Bachelor of Engineering · Electronics & Communication", "institution": "Anna University, India", "period": "2012 – 2016"},
]   

@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=PROFILE,
        experience=EXPERIENCE,
        projects=PROJECTS,
        skills=SKILLS,
        education=EDUCATION,
    )

if __name__ == "__main__":
    app.run(debug=True)
