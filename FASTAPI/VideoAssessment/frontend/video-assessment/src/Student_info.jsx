
import React, { useState } from "react";
import "./Student_info.css";

const assessmentCriteria = [
  {
    title: "Depth of understanding",
    detail: "Explains the concept in their own words and why it works."
  },
  {
    title: "Practical demonstration",
    detail: "Runs working Python code and explains important lines and output."
  },
  {
    title: "Problem-solving ability",
    detail: "Covers a real use case, edge cases, errors or limitations."
  },
  {
    title: "Content composition",
    detail: "Uses a logical structure: introduction, explanation, demo and conclusion."
  },
  {
    title: "Storytelling ability",
    detail: "Uses a relatable scenario, analogy or example to teach the concept."
  },
  {
    title: "Communication skills",
    detail: "Speaks clearly and uses technical vocabulary appropriately."
  },
  {
    title: "Presentation and confidence",
    detail: "Appears prepared, composed and comfortable explaining the topic."
  },
  {
    title: "Visual and video quality",
    detail: "Audio, code, slides, diagrams and screen recording are clear and useful."
  },
  {
    title: "AI literacy and independent thinking",
    detail: "Validates AI-assisted content and can explain and modify their solution."
  },
  {
    title: "Professionalism and audience engagement",
    detail: "Respects the time limit, acknowledges sources and ends professionally."
  }
];

function getReadiness(total) {
  if (total >= 90) {
    return { title: "Mentor-ready",description:"Strong independent explanation, demonstration and communication." };}

  if (total >= 75) {
    return {title: "Workplace-ready potential", description: "Good foundation with a few areas to strengthen." };}

  if (total >= 60) {
    return { title: "Developing", description:"More practice needed in applying and explaining concepts."}; }

  if (total >= 40) {
    return {title: "Needs guided practice",description:
        "Targeted support needed in understanding or communication." };}

  return { title: "Rebuild fundamentals", description: "Revisit the concept and submit a fresh demonstration." };}

function Student_info() {
  const [studentName, setStudentName] = useState("");
  const [topic, setTopic] = useState("");
  const [mentor, setMentor] = useState("");
  const [assessmentDate, setAssessmentDate] = useState("");
  const [feedback, setFeedback] = useState("");

  const [scores, setScores] = useState( assessmentCriteria.map(() => 0) );

  const [message, setMessage] = useState("");

  const total = scores.reduce((sum, score) => sum + score, 0);

  const readiness = getReadiness(total);

  // Update individual score
  const handleScoreChange = (index, value) => { const updatedScores = [...scores]; updatedScores[index] = Number(value);setScores(updatedScores); };

  // Generate assessment report
  const buildReport = () => {
    return [
      "TRANSFLOWER LEARNING — PYTHON MENTOR CHALLENGE",
      "VIDEO-BASED EMPLOYABILITY ASSESSMENT",
      "",
      `Student: ${studentName.trim() || "Not entered"}`,
      `Python topic: ${topic.trim() || "Not entered"}`,
      `Evaluating mentor: ${mentor.trim() || "Not entered"}`,
      `Assessment date: ${assessmentDate.trim() || "Not entered"}`,
      "",
      ...assessmentCriteria.map( (criterion, index) =>`${index + 1}. ${criterion.title}: ${scores[index]}/10`),
      "",
      `TOTAL: ${total}/100`,
      `READINESS LEVEL: ${readiness.title}`,
      `Interpretation: ${readiness.description}`,
      "",
      "MENTOR FEEDBACK:",
      feedback.trim() || "Not entered",
      "",
      "Note: This is one source of employability evidence, not a standalone hiring decision."
    ].join("\n");
  };

  // Copy report
  const copyReport = async () => {
    try
     {await navigator.clipboard.writeText(buildReport());
      setMessage("Assessment report copied. Paste it into your document or spreadsheet."); }
    catch
     {setMessage("Copy was blocked by the browser. Use Print / Save as PDF instead." ); }
  };

  // Print report
  const printReport = () => { setMessage(""); window.print(); };

  // Reset form
  const resetForm = () => {
    const confirmed = window.confirm("Clear all student details, scores and feedback?");

    if (!confirmed) return;

    setStudentName("");
    setTopic("");
    setMentor("");
    setAssessmentDate("");
    setFeedback("");

    setScores(assessmentCriteria.map(() => 0));

    setMessage("");
  };

  
// Send assessment data to FastAPI Backend
const handleSubmit = async () => {
  try {
    const studentId = Number(studentName);

    if (
      !studentName.trim() ||
      !Number.isInteger(studentId) ||
      studentId <= 0
    ) {
      setMessage("Please enter a valid numeric Student ID.");
      return;
    }

    const assessmentData = {
      student_id: studentId,
      score: total,
      max_marks: 100,

      depth_of_understanding: scores[0],
      practical_demonstration: scores[1],
      problem_solving_ability: scores[2],
      content_composition: scores[3],
      storytelling_ability: scores[4],
      communication_skills: scores[5],
      presentation_and_confidence: scores[6],
      visual_and_video_quality: scores[7],
      ai_literacy_and_independent_thinking: scores[8],
      professionalism_and_audience_engagement: scores[9]
    };

    console.log("Sending Assessment Data:", assessmentData);

    const response = await fetch(
      "http://127.0.0.1:8000/api/student-assessment-scores/",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(assessmentData)
      }
    );

    console.log("Response Status:", response.status);

    const result = await response.json();

    console.log("Backend Response:", result);

    if (!response.ok) {
      throw new Error(
        result.detail
          ? JSON.stringify(result.detail)
          : "Failed to save assessment"
      );
    }

    setMessage("Assessment successfully saved to database!");

  } catch (error) {
    console.error("Backend Error:", error);
    setMessage("Error: " + error.message);
  }
  console.log("Student ID Sent:", studentId);
};

  return (
    <div className="assessment-container">

      {/* Header */}

      <header>
        <p className="brand">Transflower Learning</p>
        <h1>Python Mentor Challenge</h1>
        <p> Video-Based Employability Assessment · 20-Minute Presentation </p>
      </header>

      <main>

        {/* Student Information */}

        <section className="card">
          <h2>Student Information</h2>
          <p className="intro"> Record the student details before evaluating the video.</p>

          <div className="fields">
            <div>
              <label htmlFor="studentName"> Student name / ID </label>
              <input id="studentName"type="text" placeholder="Enter student name or ID" value={studentName} onChange={(e) => setStudentName(e.target.value)} />
            </div>

            <div>
              <label htmlFor="topic">Python topic</label>
              <input id="topic" type="text" placeholder="e.g. Decorators, Generators, Exceptions" value={topic} onChange={(e) => setTopic(e.target.value)} />
            </div>

            <div>
              <label htmlFor="mentor">Evaluating mentor</label>
              <input id="mentor" type="text" placeholder="Mentor name" value={mentor} onChange={(e) => setMentor(e.target.value)} />
            </div>

            <div>
              <label htmlFor="assessmentDate">Assessment date</label>
              <input id="assessmentDate" type="text" placeholder="DD-MM-YYYY" value={assessmentDate} onChange={(e) => setAssessmentDate(e.target.value)} />
            </div>
          </div>
        </section>

        {/* Assessment Rubric */}

        <section className="card">
          <h2>Assessment Rubric — 100 Marks</h2>

          <p className="intro">
            Choose a score from 0 to 10 for each parameter.
            Evaluate observable evidence, not just video polish.
          </p>

          <div id="criteria">
            {assessmentCriteria.map((criterion, index) => (
              <article className="criterion" key={index}>
                <div className="criterion-top">

                  <div>
                    <h3> {index + 1}. {criterion.title}</h3>
                    <p>{criterion.detail}</p>
                  </div>

                  <div className="score">{scores[index]} / 10</div>

                </div>

                <input type="range" min="0" max="10" step="1"
                  value={scores[index]}
                  aria-label={`${criterion.title}, score out of 10`}
                  onChange={(e) => handleScoreChange(index, e.target.value)
                  }
                />

                <div className="range-labels">
                  <span>0 — Insufficient</span>
                  <span>5 — Developing</span>
                  <span>10 — Excellent</span>
                </div>

              </article>

            ))}
          </div>
        </section>

        {/* Overall Result */}

        <section className="card">

          <h2>Overall Result</h2>

          <div className="summary" aria-live="polite">

            <div>
              <small>TOTAL SCORE</small>

              <div className="total">
                <span>{total}</span>

                <span className="total-max"> / 100</span>
              </div>
            </div>

            <div>
              <div className="level">
                {readiness.title}
              </div>

              <div className="level-description">
                {total === 0
                  ? "Score the criteria to see the suggested readiness level."
                  : readiness.description}
              </div>
            </div>

          </div>

          <div className="feedback-section">

            <label htmlFor="feedback">Mentor feedback — evidence, strengths and next steps </label>

            <textarea
              id="feedback"
              rows="5"
              placeholder="Example: Explains loops clearly. Next step: demonstrate a boundary case and explain why it occurs."
              value={feedback}
              onChange={(e) => setFeedback(e.target.value)}
            />

          </div>

          {/* Action Buttons */}

          <div className="actions">
            <button className="primary" type="button"onClick={handleSubmit}>Submit Assessment</button>

            <button className="primary" type="button" onClick={copyReport} > Copy Assessment Report </button>

            <button className="secondary" type="button" onClick={printReport}> Print / Save as PDF</button>

            <button className="neutral" type="button" onClick={resetForm}> Reset Form </button>

          </div>

          <div className="message" role="status">
            {message}
          </div>

        </section>

        {/* Scoring Guide */}

        <section className="card">

          <h2>Scoring Guide</h2>

          <div className="rubric">

            <div>
              <strong>9–10 · Excellent</strong>
              Independent explanation, strong demonstration and real-world connection.
            </div>

            <div>
              <strong>7–8 · Good</strong>
              Correct and clear, with minor gaps or occasional reliance on notes.
            </div>

            <div>
              <strong>5–6 · Developing</strong>
              Understands basics but needs more depth, clarity or troubleshooting.
            </div>

            <div>
              <strong>3–4 · Weak</strong>
              Mostly memorized; limited understanding or incomplete demonstration.
            </div>

            <div>
              <strong>0–2 · Insufficient evidence</strong>
              Cannot explain the core idea or provide meaningful evidence.
            </div>

          </div>

          <p className="intro scoring-note">
            Suggested readiness bands: 90–100 Mentor-ready ·
            75–89 Workplace-ready potential · 60–74 Developing ·
            40–59 Needs guided practice · 0–39 Rebuild fundamentals.
            These are internal guidance bands, not universal hiring standards.
          </p>

        </section>

      </main>

      {/* Footer */}

      <footer>
        Transflower Learning · Learn deeply. Demonstrate clearly. Mentor responsibly.
      </footer>

    </div>
  );
}

export default Student_info;
