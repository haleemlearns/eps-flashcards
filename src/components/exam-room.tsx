"use client";

import { useState } from "react";
import { ArrowRight, BadgeCheck, ClipboardList, RotateCcw, Sparkles } from "lucide-react";
import { KoreanText } from "@/components/korean-text";
import { useLearningProgress } from "@/components/progress-provider";
import { ClayCard } from "@/components/ui-kit";
import type { ExamText, SupplementaryExamPack } from "@/types/vocabulary";

function SupplementaryText({ text, id }: { text: ExamText; id: string }) {
  return <div className="exam-text">
    {text.korean && <KoreanText text={text.korean} id={id} label={`Supplementary exam Korean: ${text.korean}`} className="exam-text-korean" />}
    {text.learnerEnglish && <p><span>Supplementary English</span>{text.learnerEnglish}</p>}
    {text.learnerTamil && <p className="exam-text-tamil" lang="ta"><span>தமிழ் ஆதரவு · supplementary</span>{text.learnerTamil}</p>}
  </div>;
}

export function ExamRoom({ packs }: { packs: SupplementaryExamPack[] }) {
  const progress = useLearningProgress();
  const [chapter, setChapter] = useState(packs[0]?.chapter.toString() ?? "");
  const [started, setStarted] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const pack = packs.find((item) => item.chapter.toString() === chapter) ?? packs[0];
  const score = pack?.questions.filter((question) => answers[question.id] === question.correctOptionId).length ?? 0;

  const begin = () => {
    setAnswers({});
    setSubmitted(false);
    setStarted(true);
  };

  const finish = () => {
    if (!pack) return;
    const correct = pack.questions.filter((question) => answers[question.id] === question.correctOptionId).length;
    progress.recordExamAttempt({
      id: `exam-${pack.chapter}-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
      chapter: pack.chapter,
      score: correct,
      total: pack.questions.length,
      completedAt: new Date().toISOString(),
      source: "supplementary",
    });
    setSubmitted(true);
  };

  if (!packs.length) {
    return <section className="empty-state"><div className="empty-state-icon"><ClipboardList size={22} /></div><h3>No supplementary exams are available yet.</h3><p>Exam sets are added separately from source questions so textbook activities never receive invented answer keys.</p></section>;
  }

  return (
    <div className="exam-page page-stack">
      <section className="page-heading-row">
        <div><div className="eyebrow"><Sparkles size={14} /> CHECK YOUR RECALL</div><h1>Exam mode</h1><p>Short, scored sets for the reviewed vocabulary and patterns.</p></div>
        <div className="exam-attempt-total clay-card"><strong>{progress.examAttempts.length}</strong><span>local attempts</span></div>
      </section>

      <div className="exam-source-disclaimer"><BadgeCheck size={17} /><div><strong>Supplementary practice · not textbook questions</strong><p>These questions and their answer explanations were written for this app from reviewed Chapter 1 topics. They are not an official EPS-TOPIK exam. Original textbook exercises remain unscored because their answer key was not supplied.</p></div></div>

      <section className="exam-setup clay-card">
        <div className="exam-setup-copy"><span className="eyebrow">CHOOSE A SET</span><h2>{pack?.title ?? "Supplementary set"}</h2><p>{pack?.note}</p></div>
        <label className="select-filter"><span>Chapter</span><select value={chapter} onChange={(event) => { setChapter(event.target.value); setStarted(false); setSubmitted(false); }} aria-label="Choose supplementary exam chapter">{packs.map((item) => <option value={item.chapter} key={item.chapter}>Chapter {String(item.chapter).padStart(2, "0")}</option>)}</select></label>
        {!started && <button type="button" className="clay-button clay-button-primary" onClick={begin}><ClipboardList size={16} /> Begin set <ArrowRight size={16} /></button>}
      </section>

      {started && pack && <section className="exam-question-list" aria-label="Supplementary exam questions">
        {submitted && <div className="exam-result clay-card" role="status"><div className="exam-result-icon"><BadgeCheck size={22} /></div><div><span className="eyebrow">SUPPLEMENTARY SET COMPLETE</span><h2>{score} / {pack.questions.length}</h2><p>Your score is saved locally. Explanations below refer only to this app’s supplementary questions.</p></div></div>}
        {pack.questions.map((question, index) => {
          const selected = answers[question.id];
          const isCorrect = submitted && selected === question.correctOptionId;
          return (
            <ClayCard className="exam-question-card" key={question.id}>
              <div className="exam-question-number">{String(index + 1).padStart(2, "0")}</div>
              <div className="exam-question-content">
                <SupplementaryText text={question.prompt} id={`exam:${pack.chapter}:${question.id}:prompt`} />
                <div className="exam-options">
                  {question.options.map((option) => {
                    const chosen = selected === option.id;
                    const correctOption = submitted && option.id === question.correctOptionId;
                    const wrongChoice = submitted && chosen && !correctOption;
                    return <label className={`exam-option ${chosen ? "is-selected" : ""} ${correctOption ? "is-correct" : ""} ${wrongChoice ? "is-wrong" : ""}`} key={option.id}>
                      <input type="radio" name={question.id} value={option.id} checked={chosen} disabled={submitted} onChange={() => setAnswers((current) => ({ ...current, [question.id]: option.id }))} />
                      <SupplementaryText text={option.text} id={`exam:${pack.chapter}:${question.id}:option:${option.id}`} />
                    </label>;
                  })}
                </div>
                {submitted && <div className="exam-explanation"><strong>{isCorrect ? "Correct" : `Correct answer: ${question.options.find((option) => option.id === question.correctOptionId)?.text.korean ?? question.options.find((option) => option.id === question.correctOptionId)?.text.learnerEnglish}`}</strong><SupplementaryText text={question.explanation} id={`exam:${pack.chapter}:${question.id}:explanation`} /></div>}
              </div>
            </ClayCard>
          );
        })}
        <div className="exam-actions">
          {!submitted ? <button type="button" className="clay-button clay-button-primary" onClick={finish}>Finish and see score <ArrowRight size={16} /></button> : <button type="button" className="clay-button clay-button-soft" onClick={begin}><RotateCcw size={15} /> Try again</button>}
        </div>
      </section>}
    </div>
  );
}
