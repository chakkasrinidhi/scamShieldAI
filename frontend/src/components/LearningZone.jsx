import { memo, useState } from "react";
import { getLearningContent } from "../data/learningContent";
import { getTranslations } from "../data/translations";

function LearningZone({ language = "en", onTryExample }) {
  const { lessons, questions } = getLearningContent(language);
  const t = getTranslations(language).learn;

  const [section, setSection] = useState("lessons");
  const [activeLessonId, setActiveLessonId] = useState(lessons[0].id);
  const [completedLessons, setCompletedLessons] = useState([]);

  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [quizFinished, setQuizFinished] = useState(false);

  const activeLessonIndex = Math.max(
    0,
    lessons.findIndex((lesson) => lesson.id === activeLessonId)
  );
  const activeLesson = lessons[activeLessonIndex] || lessons[0];

  const markLessonCompleted = (lessonId) => {
    setCompletedLessons((prev) =>
      prev.includes(lessonId) ? prev : [...prev, lessonId]
    );
  };

  const selectLesson = (lessonId) => {
    setActiveLessonId(lessonId);
  };

  const goToLessonOffset = (offset) => {
    const nextIndex = activeLessonIndex + offset;
    if (nextIndex >= 0 && nextIndex < lessons.length) {
      setActiveLessonId(lessons[nextIndex].id);
    }
  };

  const currentQuestion = questions[currentQuestionIndex];
  const selectedOption = selectedAnswers[currentQuestion.id];
  const hasAnsweredCurrent = selectedOption !== undefined;
  const isCurrentCorrect = selectedOption === currentQuestion.correctIndex;

  const totalScore = questions.reduce((sum, question) => {
    return selectedAnswers[question.id] === question.correctIndex
      ? sum + 1
      : sum;
  }, 0);

  const answeredCount = Object.keys(selectedAnswers).length;

  const handleAnswerSelect = (optionIndex) => {
    if (hasAnsweredCurrent) return;
    setSelectedAnswers((prev) => ({
      ...prev,
      [currentQuestion.id]: optionIndex
    }));
  };

  const handleNextQuestion = () => {
    if (currentQuestionIndex < questions.length - 1) {
      setCurrentQuestionIndex((prev) => prev + 1);
    } else {
      setQuizFinished(true);
    }
  };

  const handleRestartQuiz = () => {
    setSelectedAnswers({});
    setCurrentQuestionIndex(0);
    setQuizFinished(false);
  };

  const getScoreFeedback = () => {
    const percentage = Math.round((totalScore / questions.length) * 100);
    if (percentage >= 80) {
      return {
        statusClass: "low",
        headline: t.feedbackGreatHeadline,
        message: t.feedbackGreatMessage
      };
    }
    if (percentage >= 50) {
      return {
        statusClass: "medium",
        headline: t.feedbackGoodHeadline,
        message: t.feedbackGoodMessage
      };
    }
    return {
      statusClass: "high",
      headline: t.feedbackPracticeHeadline,
      message: t.feedbackPracticeMessage
    };
  };

  return (
    <section className="learning-zone">
      <div className="learn-subnav">
        <button
          type="button"
          className={section === "lessons" ? "active" : ""}
          onClick={() => setSection("lessons")}
        >
          {t.lessonsTab} ({completedLessons.length}/{lessons.length})
        </button>
        <button
          type="button"
          className={section === "quiz" ? "active" : ""}
          onClick={() => setSection("quiz")}
        >
          {t.quizTab} ({answeredCount}/{questions.length})
        </button>
      </div>

      {section === "lessons" && (
        <div className="lessons-container">
          <div className="lesson-tabs" aria-label={t.lessonsTab}>
            {lessons.map((lesson) => {
              const isCompleted = completedLessons.includes(lesson.id);
              const isActive = lesson.id === activeLesson.id;
              return (
                <button
                  key={lesson.id}
                  type="button"
                  className={`lesson-tab ${isActive ? "active" : ""} ${
                    isCompleted ? "completed" : ""
                  }`}
                  onClick={() => selectLesson(lesson.id)}
                >
                  {isCompleted ? "✓ " : ""}
                  {lesson.title}
                </button>
              );
            })}
          </div>

          <article className="result-card lesson-card">
            <div className="lesson-header">
              <span className="lesson-badge">{activeLesson.category}</span>
              <span className="lesson-progress">
                {t.lessonWord} {activeLessonIndex + 1} {t.ofWord}{" "}
                {lessons.length}
              </span>
            </div>

            <h2>{activeLesson.title}</h2>
            <p className="lesson-summary">{activeLesson.summary}</p>

            <div className="result-section">
              <h3>{t.redFlagsHeading}</h3>
              <ul>
                {activeLesson.redFlags.map((flag, index) => (
                  <li key={index}>{flag}</li>
                ))}
              </ul>
            </div>

            <div className="result-section">
              <h3>{t.exampleHeading}</h3>
              <div className="example-box">
                <p className="example-message">
                  “{activeLesson.exampleMessage}”
                </p>
                <p className="example-explanation">
                  <strong>{t.whySuspiciousPrefix}</strong>{" "}
                  {activeLesson.exampleExplanation}
                </p>

                {onTryExample && (
                  <button
                    type="button"
                    className="secondary-btn example-try-btn"
                    onClick={() =>
                      onTryExample(
                        activeLesson.exampleType,
                        activeLesson.exampleMessage
                      )
                    }
                  >
                    {activeLesson.exampleType === "url"
                      ? t.testInUrlAnalyzer
                      : t.testInMessageAnalyzer}
                  </button>
                )}
              </div>
            </div>

            <div className="result-section">
              <h3>{t.howToStaySafeHeading}</h3>
              <ul>
                {activeLesson.safetyTips.map((tip, index) => (
                  <li key={index}>{tip}</li>
                ))}
              </ul>
            </div>

            <div className="lesson-footer-actions">
              <button
                type="button"
                className="secondary-btn"
                disabled={activeLessonIndex === 0}
                onClick={() => goToLessonOffset(-1)}
              >
                {t.previous}
              </button>

              <button
                type="button"
                className="primary-btn"
                onClick={() => markLessonCompleted(activeLesson.id)}
              >
                {completedLessons.includes(activeLesson.id)
                  ? t.lessonCompleted
                  : t.markAsRead}
              </button>

              {activeLessonIndex < lessons.length - 1 ? (
                <button
                  type="button"
                  className="secondary-btn"
                  onClick={() => goToLessonOffset(1)}
                >
                  {t.nextLesson}
                </button>
              ) : (
                <button
                  type="button"
                  className="primary-btn"
                  onClick={() => setSection("quiz")}
                >
                  {t.takeQuiz}
                </button>
              )}
            </div>
          </article>
        </div>
      )}

      {section === "quiz" && (
        <div className="quiz-container">
          {!quizFinished ? (
            <article className="result-card quiz-card">
              <div className="lesson-header">
                <span className="lesson-badge">{currentQuestion.topic}</span>
                <span className="lesson-progress">
                  {t.questionWord} {currentQuestionIndex + 1} {t.ofWord}{" "}
                  {questions.length} • {t.scoreWord}: {totalScore}
                </span>
              </div>

              <h3 className="quiz-question">{currentQuestion.question}</h3>

              {currentQuestion.sampleMessage && (
                <div className="example-box quiz-sample">
                  <p className="example-message">
                    “{currentQuestion.sampleMessage}”
                  </p>
                </div>
              )}

              <div className="quiz-options">
                {currentQuestion.options.map((option, index) => {
                  const isSelected = selectedOption === index;
                  const isCorrectOption = index === currentQuestion.correctIndex;
                  let optionClass = "quiz-option";

                  if (hasAnsweredCurrent) {
                    if (isCorrectOption) {
                      optionClass += " correct";
                    } else if (isSelected) {
                      optionClass += " incorrect";
                    }
                  }

                  return (
                    <button
                      key={index}
                      type="button"
                      className={optionClass}
                      disabled={hasAnsweredCurrent}
                      onClick={() => handleAnswerSelect(index)}
                    >
                      <span className="option-letter">
                        {String.fromCharCode(65 + index)}.
                      </span>
                      <span>{option}</span>
                    </button>
                  );
                })}
              </div>

              {hasAnsweredCurrent && (
                <div
                  className={`quiz-feedback ${
                    isCurrentCorrect ? "correct" : "incorrect"
                  }`}
                >
                  <strong>
                    {isCurrentCorrect ? t.correctLabel : t.incorrectLabel}
                  </strong>
                  <p>{currentQuestion.explanation}</p>
                </div>
              )}

              <div className="lesson-footer-actions">
                <button
                  type="button"
                  className="secondary-btn"
                  onClick={handleRestartQuiz}
                >
                  {t.resetQuiz}
                </button>

                <button
                  type="button"
                  className="primary-btn"
                  disabled={!hasAnsweredCurrent}
                  onClick={handleNextQuestion}
                >
                  {currentQuestionIndex < questions.length - 1
                    ? t.nextQuestion
                    : t.finishViewScore}
                </button>
              </div>
            </article>
          ) : (
            <article className="result-card quiz-summary">
              <h2>{t.quizComplete}</h2>

              {(() => {
                const feedback = getScoreFeedback();
                const percentage = Math.round(
                  (totalScore / questions.length) * 100
                );
                return (
                  <>
                    <div className={`risk-status ${feedback.statusClass}`}>
                      {t.scoreWord}: {totalScore} / {questions.length} (
                      {percentage}%)
                    </div>

                    <div className="result-section">
                      <h3>{feedback.headline}</h3>
                      <p>{feedback.message}</p>
                    </div>
                  </>
                );
              })()}

              <div className="result-section">
                <h3>{t.questionReviewHeading}</h3>
                <ul className="quiz-review-list">
                  {questions.map((question, idx) => {
                    const userChoice = selectedAnswers[question.id];
                    const correct = userChoice === question.correctIndex;
                    return (
                      <li key={question.id}>
                        <strong>
                          Q{idx + 1} ({question.topic}):
                        </strong>{" "}
                        {correct ? t.correctShort : t.incorrectShort} —{" "}
                        {question.options[question.correctIndex]}
                      </li>
                    );
                  })}
                </ul>
              </div>

              <div className="lesson-footer-actions">
                <button
                  type="button"
                  className="secondary-btn"
                  onClick={() => setSection("lessons")}
                >
                  {t.reviewLessons}
                </button>
                <button
                  type="button"
                  className="primary-btn"
                  onClick={handleRestartQuiz}
                >
                  {t.retakeQuiz}
                </button>
              </div>
            </article>
          )}
        </div>
      )}
    </section>
  );
}

export default memo(LearningZone);
