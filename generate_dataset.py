import json

qa_data = []

def add_qa(q, a):
    qa_data.append({"question": q, "answer": a})

# 1. Software Testing Basics (30 questions)
basics = [
    ("What is Software Testing?", "Software testing is the process of evaluating and verifying that a software product or application does what it is supposed to do. The benefits include preventing bugs, reducing development costs, and improving performance."),
    ("Why is testing necessary?", "Testing is necessary to identify defects, ensure software quality, reduce maintenance costs, and provide a reliable, secure product that meets user expectations."),
    ("What is Quality Assurance (QA)?", "QA is a proactive process focused on preventing defects by improving development and testing processes."),
    ("What is Quality Control (QC)?", "QC is a reactive process focused on identifying defects in the finished product through testing and inspection."),
    ("What is the difference between QA and QC?", "QA focuses on the process of preventing defects, while QC focuses on identifying defects in the actual product."),
    ("What is Verification in software testing?", "Verification ensures the product is being built right. It involves checking documents, design, and code without executing the software (e.g., reviews, walkthroughs)."),
    ("What is Validation in software testing?", "Validation ensures the right product is built. It involves executing the software to check if it meets customer needs and expectations."),
    ("What is a Defect?", "A defect is a flaw or discrepancy in the software that causes it to behave unexpectedly. It is found by the testing team."),
    ("What is a Bug?", "A bug is an informal term for a defect. It is a flaw in the system that causes a failure."),
    ("What is an Error?", "An error is a human mistake made by a developer during coding or design, which leads to a defect."),
    ("What is a Failure?", "A failure occurs when a defect is executed, causing the software to produce an incorrect result or crash."),
    ("What is Manual Testing?", "Manual testing is the process of testing software manually without using any automated tools, directly imitating the end-user."),
    ("What is Automation Testing?", "Automation testing uses specialized software tools to execute pre-scripted tests on an application, improving speed and reliability."),
    ("What are the 7 principles of software testing?", "1) Testing shows presence of defects. 2) Exhaustive testing is impossible. 3) Early testing. 4) Defect clustering. 5) Pesticide paradox. 6) Testing is context-dependent. 7) Absence-of-errors fallacy."),
    ("What is the Pesticide Paradox?", "If the same tests are repeated constantly, eventually they will find no new bugs. Test cases must be regularly reviewed and updated."),
    ("What is Defect Clustering?", "A small number of modules usually contain the majority of the defects discovered. This follows the Pareto principle (80/20 rule)."),
    ("What is Exhaustive Testing?", "Testing everything—all combinations of inputs and preconditions. It is practically impossible due to time and resource constraints."),
    ("Why is early testing important?", "Finding and fixing defects early in the software development lifecycle is much cheaper and easier than fixing them later."),
    ("What is the absence-of-errors fallacy?", "Finding and fixing defects does not help if the system built is unusable and does not fulfill the users' needs and expectations."),
    ("What is Static Testing?", "Testing that involves examining code, requirements, and design documents without executing the code. Examples include reviews and static analysis."),
    ("What is Dynamic Testing?", "Testing that involves executing the software code to check for expected behavior, memory usage, CPU usage, and overall performance."),
    ("What is an audit in testing?", "An audit is a formal examination to verify compliance with standards, processes, and procedures."),
    ("What is a walkthrough?", "A step-by-step presentation by the author of a document to gather feedback and establish a common understanding."),
    ("What is inspection in testing?", "A formal review process to find defects in a document or code, typically led by a trained moderator."),
    ("What is the cost of quality?", "It represents the total cost incurred to prevent, detect, and fix defects, plus the cost of failures."),
    ("What is exploratory testing?", "A hands-on approach where testers simultaneously learn about the system, design tests, and execute them without predefined test cases."),
    ("What is ad-hoc testing?", "Testing performed without any formal test plan, documentation, or test cases, usually to break the system."),
    ("What is the difference between exploratory and ad-hoc testing?", "Exploratory testing is structured and involves learning and test design on the fly. Ad-hoc testing is completely informal and relies on the tester's intuition."),
    ("What is a test policy?", "A high-level document describing the principles, approach, and major objectives of the organization regarding testing."),
    ("What is a test strategy?", "A document that describes the testing approach for a specific project, outlining test levels, environments, and entry/exit criteria.")
]
for q, a in basics: add_qa(q, a)

# 2. SDLC (25 questions)
sdlc = [
    ("What is SDLC?", "Software Development Life Cycle (SDLC) is a framework defining tasks performed at each step in the software development process."),
    ("What are the phases of SDLC?", "Requirement analysis, Design, Implementation/Coding, Testing, Deployment, and Maintenance."),
    ("What is the Waterfall model?", "A linear-sequential SDLC model where each phase must be completed before the next begins, with no overlapping."),
    ("What is the V-Model?", "An extension of the waterfall model that emphasizes verification and validation. Testing is planned in parallel with a corresponding development phase."),
    ("What is the Agile model?", "An iterative and incremental approach to software development emphasizing flexibility, customer collaboration, and rapid delivery."),
    ("What is the Spiral model?", "A risk-driven SDLC model that combines iterative development with the systematic aspects of the waterfall model."),
    ("What is an Iterative model?", "A model where development begins with a small subset of requirements and iteratively enhances the evolving versions until the full system is complete."),
    ("What is the Big Bang model?", "A model with little planning where a large amount of time and money is spent on coding, usually suitable only for small projects."),
    ("In which SDLC phase are requirements gathered?", "Requirement Analysis phase, typically involving Business Analysts and clients."),
    ("What is an SRS document?", "Software Requirements Specification (SRS) is a document that completely describes what the proposed software should do."),
    ("In which SDLC phase is the architecture defined?", "The Design phase, where High-Level Design (HLD) and Low-Level Design (LLD) are created."),
    ("What happens in the Coding phase of SDLC?", "Developers translate the design documents into executable source code using programming languages."),
    ("What happens in the Testing phase of SDLC?", "The software is validated against the requirements by executing test cases to identify and fix defects."),
    ("What happens in the Deployment phase of SDLC?", "The tested software is released to the production environment for end-users to access."),
    ("What happens in the Maintenance phase of SDLC?", "The software is updated to fix bugs, improve performance, or adapt to a changing environment after release."),
    ("What are the main drawbacks of the Waterfall model?", "Inflexibility to requirement changes, late testing phase, and high risk for complex projects."),
    ("Why is the V-Model preferred over Waterfall for testing?", "Because test planning and test design happen early, parallel to the corresponding development phase."),
    ("What is the role of a QA in the Requirement Analysis phase?", "To review requirements for testability, clarity, and completeness, preventing defects early."),
    ("What is a Prototype model?", "A model where a working prototype is built and tested to gather user feedback before developing the final product."),
    ("What is a feasibility study in SDLC?", "An assessment of the practicality of a proposed project, considering technical, economic, legal, and schedule factors."),
    ("What is High-Level Design (HLD)?", "The overall system architecture, database design, and module structure."),
    ("What is Low-Level Design (LLD)?", "Detailed design of individual components, modules, and algorithms."),
    ("What is a software baseline?", "A formally approved version of a configuration item, regardless of media, formally designated and fixed at a specific time."),
    ("Who are the primary stakeholders in SDLC?", "Customers, end-users, business analysts, developers, testers, and project managers."),
    ("How does testing differ in Agile vs Waterfall?", "In Agile, testing is continuous and done in small iterations. In Waterfall, testing is a distinct phase at the end of development.")
]
for q, a in sdlc: add_qa(q, a)

# 3. STLC (25 questions)
stlc = [
    ("What is STLC?", "Software Testing Life Cycle (STLC) is a sequence of specific activities conducted during the testing process to ensure software quality."),
    ("What are the phases of STLC?", "Requirement Analysis, Test Planning, Test Design, Test Environment Setup, Test Execution, and Test Closure."),
    ("What is the Entry Criteria in STLC?", "The prerequisite conditions that must be met before testing can begin (e.g., test environment ready, requirements approved)."),
    ("What is the Exit Criteria in STLC?", "The conditions that must be met to stop testing (e.g., all critical bugs fixed, test coverage achieved)."),
    ("What happens in the Requirement Analysis phase of STLC?", "QA teams study the requirements from a testing perspective and identify testable requirements."),
    ("What is a Requirement Traceability Matrix (RTM)?", "A document that maps and traces user requirements with test cases to ensure full coverage."),
    ("What happens in the Test Planning phase?", "The test manager defines the test strategy, estimates effort, allocates resources, and plans the schedule."),
    ("What is a Test Plan?", "A comprehensive document detailing the scope, approach, resources, and schedule of intended test activities."),
    ("What happens in the Test Design phase?", "Testers create, verify, and rework test cases, test scripts, and test data based on requirements."),
    ("What happens in the Test Environment Setup phase?", "Hardware and software conditions under which the work product will be tested are prepared."),
    ("What happens in the Test Execution phase?", "Testers execute test cases, compare actual results with expected results, and log defects."),
    ("What happens in the Test Closure phase?", "Testing is evaluated, test metrics are collected, and a test closure report is generated summarizing the testing process."),
    ("What is a Test Summary Report?", "A document summarizing testing activities and final test results against the test plan, sent to stakeholders."),
    ("Who prepares the Test Plan?", "Usually, the Test Manager or Test Lead prepares the Test Plan."),
    ("Who executes the Test Cases?", "Software Testers or QA Engineers execute the test cases."),
    ("What are Test Scenarios?", "High-level descriptions of what needs to be tested, covering end-to-end functionality (e.g., 'Verify Login functionality')."),
    ("What is the difference between a Test Scenario and a Test Case?", "A scenario is 'what' to test; a test case provides 'how' to test it with specific steps, inputs, and expected results."),
    ("What is Test Data?", "Data that is used to execute a test case, such as usernames, passwords, or file uploads."),
    ("Why is Test Environment Setup critical?", "It ensures the application behaves as it would in production, providing accurate and reliable test results."),
    ("What is an STLC deliverable for Requirement Analysis?", "RTM and Automation Feasibility report."),
    ("What is an STLC deliverable for Test Planning?", "Test Plan document and Effort Estimation document."),
    ("What is an STLC deliverable for Test Design?", "Test Cases, Test Scripts, and Test Data."),
    ("What is an STLC deliverable for Test Execution?", "Executed Test Cases, Defect Reports, and updated RTM."),
    ("What is an STLC deliverable for Test Closure?", "Test Closure Report and Test Metrics."),
    ("Can STLC phases overlap?", "Yes, in Agile environments, phases like Test Design and Execution often overlap iteratively.")
]
for q, a in stlc: add_qa(q, a)

# 4. Black Box Testing (20 questions)
bbt = [
    ("What is Black Box Testing?", "A software testing method in which the internal structure, design, or implementation of the item being tested is not known to the tester."),
    ("What are other names for Black Box Testing?", "Behavioral Testing, Opaque-Box Testing, Closed-Box Testing, and Functional Testing."),
    ("What is Equivalence Partitioning?", "A black-box technique that divides input data into valid and invalid partitions. Test cases are designed to test one value from each partition."),
    ("What is Boundary Value Analysis (BVA)?", "A black-box technique that tests the boundaries between partitions, as errors are most likely to occur at the edges of input domains."),
    ("What is Decision Table Testing?", "A black-box technique used to test complex logic by modeling different combinations of inputs and their corresponding outputs in a table."),
    ("What is State Transition Testing?", "A black-box technique used when a system's output depends on its previous state or a sequence of events."),
    ("What is Error Guessing?", "A black-box technique where experienced testers anticipate errors based on past experience and intuition."),
    ("What is Use Case Testing?", "A technique that helps identify test cases that cover the interactions between users (actors) and the system."),
    ("Who performs Black Box Testing?", "Usually performed by Software Testers or QA teams, and sometimes end-users."),
    ("Does Black Box Testing require programming knowledge?", "No, it focuses on inputs and outputs based on software requirements."),
    ("What are the advantages of Black Box Testing?", "It mimics user perspective, does not require coding skills, and helps identify missing functionalities."),
    ("What are the disadvantages of Black Box Testing?", "It can miss hidden code errors, exhaustive testing is impossible, and it relies heavily on clear specifications."),
    ("What is Functional Testing?", "A type of black-box testing that validates the software system against the functional requirements/specifications."),
    ("What is Non-Functional Testing?", "Testing aspects like performance, usability, and reliability that are not related to specific behaviors or functions."),
    ("Give an example of Equivalence Partitioning.", "If a field accepts age 18 to 60. Valid partition: 18-60. Invalid partitions: <18 and >60."),
    ("Give an example of Boundary Value Analysis.", "For age 18 to 60, test values would be 17, 18, 19, 59, 60, 61."),
    ("When is State Transition Testing used?", "For ATM systems, login attempts (e.g., locking an account after 3 failed attempts), or e-commerce carts."),
    ("Is Regression Testing a Black Box technique?", "Regression testing can be done using black-box techniques, but it is a testing phase rather than a design technique."),
    ("How does Black Box testing differ from White Box testing?", "Black box focuses on functionality without seeing code. White box focuses on internal logic and requires code access."),
    ("What is GUI Testing?", "Testing the Graphical User Interface to ensure it meets design specifications and is user-friendly. It is a form of black-box testing.")
]
for q, a in bbt: add_qa(q, a)

# 5. White Box Testing (20 questions)
wbt = [
    ("What is White Box Testing?", "A software testing method in which the internal structure, design, and coding of the software are tested to verify flow of input-output and improve design."),
    ("What are other names for White Box Testing?", "Clear Box, Open Box, Glass Box, Transparent Box, Code-Based, or Structural Testing."),
    ("Who performs White Box Testing?", "Usually performed by Software Developers or Specialized Testers with programming skills."),
    ("What is Statement Coverage?", "A white-box testing technique that ensures every line of code (statement) is executed at least once during testing."),
    ("What is Branch Coverage?", "A technique ensuring every branch (true/false) of a decision or control structure is executed at least once."),
    ("What is Path Coverage?", "A technique ensuring every possible path through a given part of the code is executed."),
    ("What is Condition Coverage?", "A technique ensuring every boolean sub-expression is evaluated to both true and false."),
    ("What are the advantages of White Box Testing?", "Reveals hidden code errors, optimizes code, removes dead code, and can be started early in SDLC."),
    ("What are the disadvantages of White Box Testing?", "Requires high programming skills, can be very time-consuming, and does not test for missing requirements."),
    ("What is Unit Testing?", "Testing individual components or modules of a software application. It is the most common form of white-box testing."),
    ("What is Static Code Analysis?", "Analyzing source code without executing it to find vulnerabilities, bugs, and coding standard violations."),
    ("What is Mutation Testing?", "A technique where small changes (mutations) are introduced to the code to check if the existing test cases catch the errors."),
    ("What is Cyclomatic Complexity?", "A software metric used to measure the complexity of a program. It indicates the number of independent paths through the code."),
    ("How do you calculate Cyclomatic Complexity?", "V(G) = E - N + 2, where E is the number of edges and N is the number of nodes in the control flow graph."),
    ("What is Code Coverage?", "A measure of the percentage of code executed by automated tests. Includes statement, branch, and path coverage."),
    ("What tools are used for White Box Testing?", "JUnit, NUnit, PyTest, SonarQube, JaCoCo, and other code analysis tools."),
    ("What is Data Flow Testing?", "A white box technique that focuses on the points at which variables receive values and the points at which these values are used."),
    ("What is Control Flow Testing?", "A technique that executes the specific paths in the control flow graph of a program."),
    ("What is Memory Leak Testing?", "Checking if the application fails to release memory it no longer needs, leading to performance degradation or crashes."),
    ("Is White Box Testing sufficient on its own?", "No, because it does not verify if the code meets the actual user requirements, which requires black box testing.")
]
for q, a in wbt: add_qa(q, a)

# 6. Regression Testing (20 questions)
reg = [
    ("What is Regression Testing?", "Testing done to verify that a recent code change has not adversely affected existing features."),
    ("Why is Regression Testing important?", "It ensures new code does not break old code, maintaining the stability of the software across releases."),
    ("When should Regression Testing be performed?", "After bug fixes, enhancements, configuration changes, or adding new features."),
    ("What is Retesting?", "Testing a specific defect again after it has been fixed to ensure the fix works. It is not the same as regression testing."),
    ("What is the difference between Retesting and Regression Testing?", "Retesting checks the specific fixed bug. Regression testing checks the rest of the application to ensure the fix didn't break anything else."),
    ("What is 'Test All' in Regression Testing?", "Executing all existing test cases. It is thorough but highly time-consuming and expensive."),
    ("What is Regression Test Selection?", "Selecting a subset of existing test cases that cover the areas most likely affected by recent code changes."),
    ("What is Test Case Prioritization in Regression Testing?", "Ordering test cases so those with the highest priority (e.g., critical features, high failure rate) run first."),
    ("Why is Automation heavily used in Regression Testing?", "Because regression tests are repetitive. Automating them saves time, reduces human error, and allows for frequent execution."),
    ("What are Regression Test Suites?", "A collection of test cases specifically designed to be run during regression testing."),
    ("How do you select test cases for a Regression Suite?", "Include tests for core features, frequently failing tests, recent defect fixes, and complex functionalities."),
    ("What is Sanity Testing?", "A subset of regression testing. It is a quick, unscripted check to verify that a specific change or bug fix works as expected without deeper regression."),
    ("What is the difference between Smoke and Sanity Testing?", "Smoke testing verifies critical functionalities of a new build (shallow/wide). Sanity testing verifies a specific component after a code change (narrow/deep)."),
    ("Can Regression Testing be done manually?", "Yes, but it is tedious and error-prone. Automation is highly recommended."),
    ("What happens if a Regression Test fails?", "A new defect is logged, indicating that a recent change caused a side effect in existing functionality."),
    ("What is partial regression testing?", "Testing only the modified module and the modules directly interacting with it."),
    ("What is full regression testing?", "Testing the entire application, usually done before a major release."),
    ("What tools are commonly used for automated Regression Testing?", "Selenium, QTP/UFT, TestComplete, Cypress, and Playwright."),
    ("How does Continuous Integration (CI) relate to Regression Testing?", "CI automatically triggers regression test suites whenever developers commit new code, ensuring immediate feedback."),
    ("What is the biggest challenge in Regression Testing?", "Maintaining the regression test suite as the application grows, which can lead to long execution times and flaky tests.")
]
for q, a in reg: add_qa(q, a)

# 7. Integration Testing (20 questions)
intg = [
    ("What is Integration Testing?", "A level of software testing where individual units are combined and tested as a group to expose faults in their interactions."),
    ("When is Integration Testing performed?", "It is performed after Unit Testing and before System Testing."),
    ("Who performs Integration Testing?", "Usually performed by developers or specialized integration testers."),
    ("What is the Big Bang Integration approach?", "All modules are integrated simultaneously and tested as a whole. Disadvantage: Hard to isolate bugs."),
    ("What is the Top-Down Integration approach?", "High-level modules are tested first, gradually integrating lower-level modules. Uses Stubs to simulate lower modules."),
    ("What is the Bottom-Up Integration approach?", "Low-level modules are tested first, gradually integrating higher-level modules. Uses Drivers to simulate higher modules."),
    ("What is the Sandwich/Hybrid Integration approach?", "A combination of top-down and bottom-up approaches, testing from both ends toward the middle."),
    ("What is a Stub?", "A dummy program used in top-down integration testing to simulate the behavior of a lower-level module that is not yet developed."),
    ("What is a Driver?", "A dummy program used in bottom-up integration testing to simulate the behavior of a higher-level module that calls the module being tested."),
    ("What is API Testing?", "A form of integration testing that validates Application Programming Interfaces to ensure they meet expectations for functionality, reliability, and security."),
    ("What is the difference between Unit and Integration Testing?", "Unit tests a single component in isolation. Integration tests the data flow and communication between two or more components."),
    ("What are common defects found during Integration Testing?", "Data formatting issues, missing parameters, mismatched interfaces, and incorrect API calls."),
    ("What is Continuous Integration (CI)?", "A development practice where developers frequently merge code changes into a central repository, followed by automated builds and tests."),
    ("What is System Integration Testing (SIT)?", "Testing the complete system's integration with other external systems, hardware, or third-party applications."),
    ("Why is Integration Testing difficult?", "Because it requires managing complex environments, databases, networks, and interdependent modules."),
    ("What is interface testing?", "Testing the connection points between two systems or components to verify data transfer and control flow."),
    ("What tools are used for Integration/API Testing?", "Postman, SoapUI, RestAssured, and JMeter."),
    ("What is a mock object?", "A simulated object that mimics the behavior of real objects in controlled ways, often used instead of databases or APIs during integration tests."),
    ("What is the main goal of Integration Testing?", "To verify that different modules work together correctly and pass data seamlessly."),
    ("Is Integration Testing Black Box or White Box?", "It can be both. It usually involves Grey Box testing—knowledge of interfaces but testing functional output.")
]
for q, a in intg: add_qa(q, a)

# 8. System Testing (15 questions)
sys_t = [
    ("What is System Testing?", "Testing a complete and integrated software application to evaluate its compliance with specified requirements."),
    ("When is System Testing performed?", "After Integration Testing and before Acceptance Testing."),
    ("Who performs System Testing?", "Independent QA teams or testers."),
    ("Is System Testing Black Box or White Box?", "System testing is strictly Black Box testing, focusing on end-to-end functionality from the user's perspective."),
    ("What is End-to-End (E2E) Testing?", "Testing an application workflow from start to finish to ensure the system behaves as expected in real-world scenarios."),
    ("What is Performance Testing?", "Testing software to determine its speed, responsiveness, and stability under a specific workload."),
    ("What is Load Testing?", "Testing the system's behavior under expected peak load conditions to ensure it does not degrade."),
    ("What is Stress Testing?", "Testing the system beyond its normal operational capacity to find its breaking point and observe how it recovers."),
    ("What is Usability Testing?", "Evaluating the software by testing it with real users to ensure it is intuitive, easy to use, and user-friendly."),
    ("What is Security Testing?", "Testing to identify vulnerabilities, threats, and risks to ensure the system protects data and maintains functionality."),
    ("What is Recovery Testing?", "Testing how well a system recovers from crashes, hardware failures, or network outages."),
    ("What is Compatibility Testing?", "Testing if the software runs properly across different browsers, operating systems, hardware, and mobile devices."),
    ("What is Installation Testing?", "Testing to ensure the software installs, uninstalls, and updates correctly on the target environment."),
    ("What is Volume Testing?", "Testing the software with a large volume of data to monitor database performance and response times."),
    ("What is Configuration Testing?", "Testing the software against different hardware and software configurations to ensure compatibility.")
]
for q, a in sys_t: add_qa(q, a)

# 9. Acceptance Testing (15 questions)
acc_t = [
    ("What is Acceptance Testing?", "The final level of testing performed to determine whether the system satisfies the user needs and business requirements."),
    ("Who performs Acceptance Testing?", "Clients, end-users, or business stakeholders."),
    ("What is User Acceptance Testing (UAT)?", "Testing performed by actual users to validate that the software meets their business requirements before going live."),
    ("What is Alpha Testing?", "Acceptance testing performed by internal staff or testers at the developer's site in a controlled environment before releasing to external customers."),
    ("What is Beta Testing?", "Acceptance testing performed by actual customers/users at their own locations in a real-world environment before a final release."),
    ("What is the difference between Alpha and Beta Testing?", "Alpha is done internally at the developer site. Beta is done externally by real users in their own environment."),
    ("What is Operational Acceptance Testing (OAT)?", "Testing done by system administrators to ensure operational readiness, including backup/restore, maintenance, and performance monitoring."),
    ("What is Contract Acceptance Testing?", "Testing against criteria established in a custom-developed software contract before the software is accepted and paid for."),
    ("What is Regulatory Acceptance Testing?", "Testing to ensure the software complies with legal, safety, and government regulations (e.g., HIPAA, GDPR)."),
    ("What are Acceptance Criteria?", "Predefined requirements that a product must meet to be accepted by a user, customer, or other stakeholder."),
    ("Why is UAT important?", "It is the last chance to catch business-logic errors before release. It ensures the software actually solves the user's problem."),
    ("What happens after UAT is signed off?", "The software is approved for deployment to the production environment."),
    ("Can Acceptance Testing be automated?", "Functional aspects can be automated (e.g., BDD tools like Cucumber), but subjective aspects like usability require manual testing."),
    ("What is Business Acceptance Testing (BAT)?", "Testing to assess whether the system meets the business goals and delivers the expected ROI."),
    ("How does UAT differ from System Testing?", "System testing checks if the software meets technical specifications. UAT checks if the software meets business needs in real-world scenarios.")
]
for q, a in acc_t: add_qa(q, a)

# 10. Defect Life Cycle (20 questions)
dlc = [
    ("What is the Defect Life Cycle?", "The journey or sequence of states a defect goes through from the time it is discovered until it is closed."),
    ("What does the 'New' status mean for a defect?", "A defect has been logged by a tester for the first time and is awaiting review."),
    ("What does the 'Assigned' status mean?", "The defect has been reviewed, deemed valid, and assigned to a developer to fix."),
    ("What does the 'Open' status mean?", "The developer has started analyzing and working on fixing the assigned defect."),
    ("What does the 'Fixed' status mean?", "The developer has made the necessary code changes, resolved the defect, and moved it to the testing queue."),
    ("What does the 'Pending Retest' status mean?", "The code has been fixed and deployed to the test environment, waiting for the tester to retest."),
    ("What does the 'Retest' status mean?", "The tester is actively retesting the defect to verify if the developer's fix works."),
    ("What does the 'Closed' status mean?", "The tester has verified the fix. The bug no longer exists and the issue is officially closed."),
    ("What does the 'Reopened' status mean?", "The tester found that the bug still exists during retesting, sending it back to the developer."),
    ("What does the 'Duplicate' status mean?", "The defect has already been logged previously by someone else."),
    ("What does the 'Rejected' status mean?", "The developer or manager determines the defect is not a genuine bug (e.g., misunderstanding of requirements)."),
    ("What does the 'Deferred' status mean?", "The defect is valid but will be fixed in a future release, usually because it is low priority or lacks time in the current sprint."),
    ("What is Defect Severity?", "The impact a defect has on the application's functionality. (e.g., Critical, Major, Minor, Low)."),
    ("What is Defect Priority?", "The urgency with which a defect needs to be fixed based on business impact. (e.g., High, Medium, Low)."),
    ("Give an example of High Severity and High Priority.", "The application crashes on the login screen, preventing all users from accessing the system."),
    ("Give an example of High Severity and Low Priority.", "A crash occurs on an obscure feature page that is rarely used by customers."),
    ("Give an example of Low Severity and High Priority.", "The company logo on the homepage is misspelled (does not affect functionality, but highly impacts brand image)."),
    ("Give an example of Low Severity and Low Priority.", "A minor typo in the privacy policy page text."),
    ("What information should be included in a Defect Report?", "Defect ID, Title, Description, Steps to Reproduce, Expected Result, Actual Result, Severity, Priority, Environment, Screenshots/Logs."),
    ("What are common tools used for Defect Tracking?", "Jira, Bugzilla, Mantis, Trello, and Azure DevOps.")
]
for q, a in dlc: add_qa(q, a)

# 11. Test Cases (20 questions)
tcs = [
    ("What is a Test Case?", "A set of conditions or variables under which a tester will determine whether an application satisfies requirements or works correctly."),
    ("What are the key components of a Test Case?", "Test Case ID, Description, Preconditions, Steps to Execute, Test Data, Expected Result, Actual Result, Status (Pass/Fail)."),
    ("What is a Precondition in a test case?", "The state the system must be in before the test steps can be executed (e.g., 'User is logged in')."),
    ("What is a Postcondition in a test case?", "The state the system should be in after the test case is executed (e.g., 'Database is updated')."),
    ("What is a Positive Test Case?", "A test case executed with valid data to verify that the application does what it is supposed to do."),
    ("What is a Negative Test Case?", "A test case executed with invalid data to verify that the application handles errors properly and does not crash."),
    ("Why is Negative Testing important?", "It ensures the system is robust, secure, and provides proper error messages when users make mistakes."),
    ("What is an Edge Case?", "A problem or situation that occurs only at extreme (maximum or minimum) operating parameters."),
    ("What is Test Coverage?", "A metric that measures the amount of testing performed by a set of tests, usually expressed as a percentage of requirements or code covered."),
    ("How do you ensure 100% test coverage?", "By using a Requirement Traceability Matrix (RTM) to map every requirement to at least one positive and one negative test case."),
    ("What makes a 'Good' Test Case?", "It should be simple, clear, independent, reusable, traceable, and have a high probability of finding a defect."),
    ("What is a Test Suite?", "A collection of test cases grouped together for execution purposes (e.g., Regression Suite, Smoke Suite)."),
    ("What is a Test Script?", "A set of instructions written in a programming language (or automation tool) to automatically execute a test case."),
    ("What is the difference between Test Case and Test Script?", "A test case is a documented manual process. A test script is the automated code equivalent of a test case."),
    ("What is an RTM?", "Requirement Traceability Matrix. It maps requirements to test cases to ensure all requirements are tested."),
    ("How do you write test cases without requirements?", "By using Exploratory testing, referring to legacy systems, interviewing stakeholders, or using general software standards."),
    ("What is Test Data Generation?", "The process of creating realistic valid and invalid data sets needed to execute test cases."),
    ("Why should test cases be independent?", "So they can be executed in any order, and the failure of one does not block the execution of others."),
    ("What is a use case?", "A description of how a system interacts with its environment (users or other systems) to achieve a specific goal."),
    ("How does a use case help in writing test cases?", "Use cases provide the scenarios and alternate flows from the user's perspective, which form the basis for functional test cases.")
]
for q, a in tcs: add_qa(q, a)

# 12. Agile Testing (20 questions)
agt = [
    ("What is Agile Testing?", "A software testing practice that follows the principles of agile software development, emphasizing continuous testing and team collaboration."),
    ("How is testing different in Agile compared to Waterfall?", "In Agile, testing is continuous, testers are involved from day one, and testing happens in parallel with development in short sprints."),
    ("What is a Sprint?", "A time-boxed iteration (usually 1-4 weeks) in Scrum during which a specific set of work is completed and made ready for review."),
    ("What is the role of a Tester in Agile?", "To collaborate with developers, clarify requirements, write automated/manual tests, and ensure quality is built-in rather than inspected-in."),
    ("What is Behavior-Driven Development (BDD)?", "A software development approach that encourages collaboration between developers, QA, and non-technical stakeholders using plain language (Given-When-Then)."),
    ("What is Test-Driven Development (TDD)?", "A development process where developers write automated unit tests for a feature before writing the actual code to make the test pass."),
    ("What is Shift-Left Testing?", "The practice of moving testing to earlier phases in the software development lifecycle to find and prevent defects early."),
    ("What is a User Story?", "An informal, general explanation of a software feature written from the perspective of the end user (As a [user], I want [action] so that [value])."),
    ("What are Acceptance Criteria in Agile?", "The specific conditions that a software product must satisfy to be accepted by a user, customer, or stakeholder."),
    ("What is the 'Definition of Done' (DoD)?", "A shared agreement of the criteria that a product increment must meet for it to be considered complete and ready for release."),
    ("What is the difference between Acceptance Criteria and Definition of Done?", "Acceptance criteria apply to a specific user story. DoD applies universally to all user stories in a sprint."),
    ("What is Sprint Planning?", "A meeting where the team determines which backlog items they will work on during that sprint and how they will achieve them."),
    ("What is a Daily Stand-up (Scrum)?", "A short daily meeting where team members discuss what they did yesterday, what they will do today, and any blockers."),
    ("What is a Sprint Retrospective?", "A meeting at the end of a sprint where the team discusses what went well, what went wrong, and how to improve in the next sprint."),
    ("What is a Scrum Master?", "A facilitator who ensures the team follows Agile values and practices, and helps remove blockers."),
    ("What is a Product Owner?", "The person responsible for maximizing the value of the product, primarily by managing the Product Backlog."),
    ("What is Continuous Testing in Agile?", "The process of executing automated tests as part of the software delivery pipeline to obtain immediate feedback on business risks."),
    ("What is Pair Testing?", "Two team members (e.g., a tester and a developer) sitting at one machine to test an application together."),
    ("What is an Epic in Agile?", "A large body of work that can be broken down into a number of smaller tasks (called user stories)."),
    ("Why is Automation critical in Agile?", "Because of short sprints, manual regression testing every sprint is impossible. Automation ensures previous functionality remains intact rapidly.")
]
for q, a in agt: add_qa(q, a)

# 13. Selenium Basics (25 questions)
sel = [
    ("What is Selenium?", "An open-source automated testing suite used for testing web applications across different browsers and platforms."),
    ("What are the components of the Selenium Suite?", "Selenium IDE, Selenium RC (deprecated), Selenium WebDriver, and Selenium Grid."),
    ("What is Selenium WebDriver?", "An API that allows programmatic interaction with web browsers to automate web application testing."),
    ("What is Selenium IDE?", "A record-and-playback tool implemented as a browser extension, used for creating quick bug reproduction scripts."),
    ("What is Selenium Grid?", "A tool used for parallel execution of tests across different machines and browsers simultaneously."),
    ("What browsers are supported by Selenium WebDriver?", "Google Chrome, Mozilla Firefox, Microsoft Edge, Safari, and Internet Explorer."),
    ("What programming languages does Selenium support?", "Java, Python, C#, Ruby, JavaScript, and Kotlin."),
    ("What is a Locator in Selenium?", "A command that tells Selenium WebDriver which GUI element it needs to interact with."),
    ("Name the different locators in Selenium.", "ID, Name, ClassName, TagName, LinkText, PartialLinkText, CSS Selector, and XPath."),
    ("Which locator is the fastest in Selenium?", "ID is generally the fastest and most reliable locator."),
    ("What is XPath?", "XML Path Language is a query language used for navigating through elements and attributes in an XML/HTML document."),
    ("What is the difference between Absolute and Relative XPath?", "Absolute XPath starts from the root node (`/html`), which breaks easily. Relative XPath starts from any node (`//div`) and is more robust."),
    ("What is Implicit Wait in Selenium?", "A global wait setting that tells WebDriver to poll the DOM for a certain amount of time when trying to find an element before throwing an exception."),
    ("What is Explicit Wait in Selenium?", "A wait applied to a specific element to wait for a certain condition (e.g., visibility, clickability) before proceeding."),
    ("What is Fluent Wait in Selenium?", "A type of wait where you can define the maximum wait time and the polling frequency (how often to check for the condition)."),
    ("What are the limitations of Selenium?", "It only tests web applications (not desktop/mobile apps natively), lacks built-in reporting, requires coding knowledge, and cannot read captchas."),
    ("How do you input text into a textbox in Selenium?", "Using the `sendKeys()` method (Java) or `send_keys()` (Python)."),
    ("How do you click a button in Selenium?", "Using the `click()` method."),
    ("How do you handle dropdowns in Selenium?", "Using the `Select` class to select by index, value, or visible text."),
    ("How do you handle alerts/pop-ups in Selenium?", "Using `driver.switchTo().alert()` to accept, dismiss, or get text from the alert."),
    ("What is an Exception in Selenium?", "An event that occurs during script execution that disrupts the normal flow, such as `NoSuchElementException` or `TimeoutException`."),
    ("What is a NoSuchElementException?", "An exception thrown when WebDriver cannot find an element in the DOM using the specified locator."),
    ("What is a StaleElementReferenceException?", "Thrown when the element you are interacting with was in the DOM, but the page refreshed or changed, making the reference invalid."),
    ("How do you take a screenshot in Selenium?", "Using the `TakesScreenshot` interface and the `getScreenshotAs` method."),
    ("How do you scroll down a page in Selenium?", "By using the `JavascriptExecutor` to execute a script like `window.scrollBy(0, 500)`.")
]
for q, a in sel: add_qa(q, a)

# 14. QA Concepts (10 questions)
qac = [
    ("What is a QA Metric?", "A quantitative measure used to estimate the progress, quality, and health of a software testing process (e.g., Defect Density, Test Coverage)."),
    ("What is Defect Density?", "The number of confirmed defects identified divided by the size of the software (e.g., defects per 1000 lines of code)."),
    ("What is Defect Leakage?", "The percentage of defects found by users in production compared to the total defects found during testing and production combined."),
    ("What is Root Cause Analysis (RCA)?", "A systematic process for identifying the underlying origin of a defect or problem to prevent it from happening again."),
    ("What is Risk-Based Testing?", "A testing approach that prioritizes testing features and functions based on their risk of failure and the impact of that failure."),
    ("What is a Test Environment?", "A setup of software and hardware on which the testing team executes test cases. It should mimic the production environment."),
    ("What is Test Data Management?", "The process of planning, designing, storing, and managing the data required for software testing, ensuring data privacy and validity."),
    ("What is A/B Testing?", "Comparing two versions of a web page or app against each other to determine which one performs better with users."),
    ("What is Localization Testing?", "Testing a product to ensure it functions correctly and is culturally appropriate for a specific language or region."),
    ("What is Accessibility Testing?", "Testing to ensure the software can be used by people with disabilities (e.g., visual, auditory, motor), often checking against WCAG guidelines.")
]
for q, a in qac: add_qa(q, a)

# Calculate totals
total_questions = len(qa_data)
# Should be: 30+25+25+20+20+20+20+15+15+20+20+20+25+10 = 285 questions. Let's add 15 more to make it exactly 300.

extra = [
    ("What is Crowdsourced Testing?", "Testing performed by a large group of people (a crowd) across different locations, devices, and networks to get diverse user feedback."),
    ("What is Alpha vs Beta Testing?", "Alpha is internal before release; Beta is external by real users before full release."),
    ("What is a Test Harness?", "A collection of software and test data configured to test a program unit by running it under varying conditions and monitoring behavior."),
    ("What is an Emulator?", "A software program that mimics the hardware and operating system of another device for testing purposes."),
    ("What is a Simulator?", "A software that mimics the behavior of a device, but not its hardware, often used for fast, high-level testing."),
    ("What is Continuous Deployment?", "An extension of Continuous Integration where code changes are automatically deployed to production without manual intervention."),
    ("What is Continuous Delivery?", "Code is automatically built, tested, and prepared for a release to production, but requires manual approval to deploy."),
    ("What is an API?", "Application Programming Interface. A set of rules and protocols that allows different software applications to communicate with each other."),
    ("What is JSON?", "JavaScript Object Notation. A lightweight format for storing and transporting data, commonly used in APIs."),
    ("What is a GET request?", "An HTTP method used to retrieve data from a server. It should not change the server state."),
    ("What is a POST request?", "An HTTP method used to send data to a server to create or update a resource."),
    ("What is an HTTP 200 status code?", "It means 'OK', indicating the request was successful."),
    ("What is an HTTP 404 status code?", "It means 'Not Found', indicating the requested resource could not be found on the server."),
    ("What is an HTTP 500 status code?", "It means 'Internal Server Error', indicating something went wrong on the server side."),
    ("What is the difference between Verification and Validation?", "Verification answers 'Are we building the product right?' while Validation answers 'Are we building the right product?'.")
]
for q, a in extra: add_qa(q, a)

# Output JSON
output_path = 'data/dataset.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(qa_data, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {len(qa_data)} questions in {output_path}")
