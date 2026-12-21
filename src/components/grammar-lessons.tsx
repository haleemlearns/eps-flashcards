"use client";

import { BookOpenCheck, Lightbulb } from "lucide-react";
import { useId } from "react";
import type { GrammarLesson } from "@/types/vocabulary";

export function GrammarLessons({ lessons }: { lessons: GrammarLesson[] }) {
  const headingId = useId();
  if (!lessons.length) return null;

  return (
    <section className="grammar-lessons-section" aria-labelledby={headingId}>
      <div className="section-heading-row chapter-section-heading grammar-lessons-heading">
        <div>
          <span className="eyebrow"><BookOpenCheck size={14} /> தொடக்கநிலை · தமிழ் இலக்கணம்</span>
          <h2 id={headingId}>தமிழில் இலக்கணப் பாடங்கள்</h2>
          <p>எளிய விதியைப் படித்து, புத்தக உதாரணங்களுடன் பயிற்சி செய்யுங்கள்.</p>
        </div>
        <span className="grammar-support-badge">தமிழ் விளக்கம் · கூடுதல் கற்றல் உதவி</span>
      </div>

      <div className="grammar-lesson-grid">
        {lessons.map((lesson, lessonIndex) => (
          <article className="grammar-lesson-card clay-card" key={lesson.id}>
            <header className="grammar-lesson-card-header">
              <div className="grammar-lesson-card-meta">
                <span className="grammar-lesson-number">பாடம் {String(lessonIndex + 1).padStart(2, "0")}</span>
                <span className="grammar-lesson-pages">புத்தகப் பக்கம் {lesson.sourcePages.join(", ")}</span>
              </div>
              <h3 className="grammar-lesson-pattern" lang="ko">{lesson.koreanPattern}</h3>
              <h4 className="grammar-lesson-title" lang="ta">{lesson.tamilTitle}</h4>
            </header>

            <div className="grammar-lesson-summary" lang="ta">
              <strong>சுருக்கமாக</strong>
              <p>{lesson.beginnerSummaryTamil}</p>
            </div>

            <div className="grammar-rule-list">
              {lesson.rules.map((rule, ruleIndex) => (
                <section className="grammar-rule-card" key={`${lesson.id}-${ruleIndex}`}>
                  <div className="grammar-rule-heading">
                    <span>விதி {ruleIndex + 1}</span>
                    <strong lang="ta">{rule.titleTamil}</strong>
                  </div>
                  <p className="grammar-rule-formula">{rule.formula}</p>
                  <p className="grammar-rule-explanation" lang="ta">{rule.explanationTamil}</p>
                </section>
              ))}
            </div>

            <div className="grammar-example-list">
              <h5>உதாரணங்கள்</h5>
              {lesson.examples.map((example, exampleIndex) => (
                <article className="grammar-example" key={`${lesson.id}-example-${exampleIndex}`}>
                  <div className="grammar-example-topline">
                    <span className="grammar-example-korean" lang="ko">{example.korean}</span>
                    <span className={`grammar-example-source ${example.source === "textbook" ? "is-textbook" : "is-practice"}`}>
                      {example.source === "textbook" ? `புத்தக எடுத்துக்காட்டு · ப. ${example.sourcePage}` : "கூடுதல் எடுத்துக்காட்டு · பயிற்சி"}
                    </span>
                  </div>
                  <p className="grammar-example-romanization" lang="ko-Latn">{example.romanization}</p>
                  <p className="grammar-example-tamil" lang="ta">{example.tamilMeaning}</p>
                </article>
              ))}
            </div>

            {lesson.tipTamil && (
              <aside className="grammar-lesson-tip" lang="ta">
                <Lightbulb size={16} />
                <div><strong>நினைவில் கொள்ளுங்கள்</strong><p>{lesson.tipTamil}</p></div>
              </aside>
            )}
          </article>
        ))}
      </div>

      <p className="grammar-learning-note" lang="ta">
        இங்குள்ள விளக்கங்கள் தொடக்கநிலைக் கற்றலுக்காக எளிமைப்படுத்திய தமிழ் உதவி. எடுத்துக்காட்டுகள் புத்தகத்திலிருந்து வந்தவை என்றால் அவற்றின் அச்சுப் பக்கம் குறிப்பிடப்பட்டுள்ளது; கூடுதல் பயிற்சி அதுபோலத் தனியாகக் குறிக்கப்பட்டுள்ளது.
      </p>
    </section>
  );
}
